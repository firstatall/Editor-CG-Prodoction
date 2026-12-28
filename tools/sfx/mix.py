"""Mix VO + music + SFX stems into one track with ducking and loudness normalisation.

    python3 mix.py mix.json OUT.wav

mix.json:
{
  "target": "online",            # online = -14 LUFS / TP -1  (YouTube, Facebook)
                                 # broadcast = -23 LUFS / TP -1 (EBU R128; confirm the station's spec)
  "duration": 230,               # seconds (optional; else longest stem)
  "vo":    [{"file": "vo/s1.wav", "t": 0.0, "db": 0}],
  "music": [{"file": "music.wav", "t": 0.0, "db": -6}],
  "sfx":   [{"file": "sfx/C1_S1_SFX.wav", "t": 6.0, "db": -3}]
}
Music is ducked under VO (sidechain); SFX are lightly ducked so the voice always wins.
"""
import json, subprocess, sys

TARGETS = {"online": (-14, -1.5), "broadcast": (-23, -1.5)}


def bus(items, label, idx0):
    """Delay, gain and sum a list of stems into one labelled bus."""
    if not items:
        return [], f"anullsrc=r=48000:cl=stereo:d=0.1[{label}]", 0
    chains, names = [], []
    for k, it in enumerate(items):
        i = idx0 + k
        ms = int(round(it.get("t", 0) * 1000))
        chains.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume={it.get('db', 0)}dB[{label}{k}]")
        names.append(f"[{label}{k}]")
    chains.append(f"{''.join(names)}amix=inputs={len(names)}:normalize=0:duration=longest[{label}]")
    return [it["file"] for it in items], ";".join(chains), len(items)


def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    lufs, tp = TARGETS[cfg.get("target", "online")]
    files, graph, n = [], [], 0
    for key in ("vo", "music", "sfx"):
        f, g, c = bus(cfg.get(key, []), key, n)
        files += f; graph.append(g); n += c
    has_vo = bool(cfg.get("vo"))
    if has_vo:
        graph.append("[vo]asplit=3[vo1][vo2][vo3]")
        graph.append("[music][vo2]sidechaincompress=threshold=0.03:ratio=8:attack=40:release=600:makeup=1[mduck]")
        graph.append("[sfx][vo3]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=300:makeup=1[sduck]")
        graph.append("[vo1][mduck][sduck]amix=inputs=3:normalize=0:duration=longest[pre]")
    else:
        graph.append("[music][sfx]amix=inputs=2:normalize=0:duration=longest[pre]")
    dur = cfg.get("duration")
    trim = f",atrim=0:{dur}" if dur else ""
    pre = out + ".pre.wav"
    args = ["ffmpeg", "-loglevel", "error", "-y"]
    for f in files:
        args += ["-i", f]
    subprocess.run(args + ["-filter_complex", ";".join(graph) + f";[pre]alimiter=limit=0.95{trim}[o]", "-map", "[o]", "-c:a", "pcm_s24le", pre], check=True)
    # two-pass loudnorm
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", f"loudnorm=I={lufs}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):])
    af = (f"loudnorm=I={lufs}:TP={tp}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", pre, "-af", af, "-ar", "48000", "-c:a", "pcm_s24le", out], check=True)
    print("wrote", out, f"target {lufs} LUFS")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
