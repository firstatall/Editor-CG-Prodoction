"""Procedural sound-design kit: deterministic SFX synthesised from a cue sheet.

    python3 sfxsynth.py cues.json OUT_DIR          # one stereo WAV per clip in the cue sheet

Cue sheet: {"clips": [{"name": ..., "dur": seconds, "cues": [{"t": s, "type": ..., ...}]}]}
Cue types: whoosh, riser, impact, shimmer, tick, ticks, tapestop, drone, swell, glass, thump.
Every sound is seeded, so the same cue sheet always renders the same audio.
"""
import json, math, os, subprocess, sys, zlib
import numpy as np

SR = 48000


def secs(n):
    return int(round(n * SR))


def rng(seed):
    return np.random.default_rng(seed)


# ---------- building blocks ----------
def svf(x, cutoff, q=0.7, mode="bp"):
    """Chamberlin state-variable filter with a per-sample cutoff (Hz)."""
    cutoff = np.broadcast_to(np.asarray(cutoff, dtype=np.float64), x.shape)
    f = 2 * np.sin(np.pi * np.clip(cutoff, 20, SR / 6) / SR)
    damp = 1.0 / q
    low = band = 0.0
    out = np.empty_like(x)
    for i in range(len(x)):
        high = x[i] - low - damp * band
        band += f[i] * high
        low += f[i] * band
        out[i] = band if mode == "bp" else (low if mode == "lp" else high)
    return out


def onepole_lp(x, hz):
    a = math.exp(-2 * math.pi * hz / SR)
    y = np.empty_like(x)
    s = 0.0
    for i in range(len(x)):
        s = (1 - a) * x[i] + a * s
        y[i] = s
    return y


def env_adsr(n, a, d, peak_at=None, curve=2.0):
    """Attack-to-peak then decay envelope over n samples (a, d in seconds)."""
    t = np.arange(n) / SR
    e = np.where(t < a, (t / max(a, 1e-4)) ** curve, np.exp(-(t - a) / max(d, 1e-4)))
    return e


def bell(n, peak=0.6, sharp=2.0):
    u = np.linspace(0, 1, n)
    left = (u / peak) ** sharp
    right = ((1 - u) / (1 - peak)) ** (sharp * 0.8)
    return np.where(u < peak, left, right)


def pan(mono, p):
    """p in [-1, 1] (scalar or per-sample), equal-power."""
    p = np.broadcast_to(np.asarray(p, dtype=np.float64), mono.shape)
    ang = (p + 1) * np.pi / 4
    return np.stack([mono * np.cos(ang), mono * np.sin(ang)], axis=1)


def reverb(st, seconds=1.6, mix=0.25, seed=1, damp=4000):
    n = secs(seconds)
    r = rng(seed)
    t = np.arange(n) / SR
    decay = np.exp(-6.9 * t / seconds)
    irs = []
    for ch in range(2):
        ir = r.standard_normal(n) * decay
        ir = onepole_lp(ir, damp)
        ir[: secs(0.012)] *= np.linspace(0, 1, secs(0.012))
        irs.append(ir / np.sqrt(np.sum(ir ** 2)))
    L = len(st) + n
    nfft = 1 << (L - 1).bit_length()
    wet = np.stack([np.fft.irfft(np.fft.rfft(st[:, c], nfft) * np.fft.rfft(irs[c], nfft), nfft)[:L] for c in range(2)], axis=1)
    dry = np.vstack([st, np.zeros((n, 2))])
    return dry * (1 - mix) + wet * mix * 0.6


def norm(st, peak=0.9):
    m = np.max(np.abs(st)) or 1.0
    return st * (peak / m)


# ---------- sound designs ----------
def whoosh(dur=1.0, seed=0, lo=250, hi=3500, peak=0.55, pan_from=-0.7, pan_to=0.7, air=0.35, gain=1.0, **_):
    n = secs(dur)
    r = rng(seed)
    noise = r.standard_normal(n)
    b = bell(n, peak, 2.2)
    cut = lo + (hi - lo) * b
    body = svf(noise, cut, q=1.4, mode="bp")
    hiss = svf(noise, cut * 2.2, q=0.8, mode="hp") * air
    mono = onepole_lp((body + hiss) * b, 11000)
    st = pan(mono, np.linspace(pan_from, pan_to, n))
    return norm(reverb(st, 0.9, 0.18, seed + 7), 0.8 * gain)


def riser(dur=1.5, seed=0, f0=90, f1=900, gain=1.0, **_):
    n = secs(dur)
    r = rng(seed)
    t = np.arange(n) / SR
    u = t / dur
    amp = u ** 2.4
    freq = f0 * (f1 / f0) ** (u ** 1.6)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    tone = (np.sin(phase) + 0.5 * np.sin(phase * 1.503) + 0.25 * np.sin(phase * 2.01)) / 1.75
    noise = svf(r.standard_normal(n), 300 + 7000 * u ** 1.5, q=0.9, mode="hp") * 0.6
    mono = (tone * 0.7 + noise) * amp
    st = pan(mono, 0.25 * np.sin(2 * np.pi * u * 3))
    st = reverb(st, 1.2, 0.2, seed + 3)[:n]
    return norm(st, 0.8 * gain)


def impact(dur=2.5, seed=0, f0=58, f1=34, bright=1.0, gain=1.0, **_):
    n = secs(dur)
    r = rng(seed)
    t = np.arange(n) / SR
    freq = f1 + (f0 - f1) * np.exp(-t / 0.18)
    sub = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t / 0.75)
    click_n = secs(0.03)
    click = np.zeros(n)
    click[:click_n] = onepole_lp(r.standard_normal(click_n), 4500) * np.exp(-np.arange(click_n) / (SR * 0.006))
    body = svf(r.standard_normal(n), 140, q=2.0, mode="bp") * np.exp(-t / 0.22) * 1.6
    crack = svf(r.standard_normal(n), 2500, q=0.7, mode="hp") * np.exp(-t / 0.05) * 0.5 * bright
    mono = sub * 1.0 + click * 2.0 + body + crack
    st = pan(mono, 0.0)
    return norm(reverb(st, 2.4, 0.3, seed + 11, 2500)[: n + secs(1.0)], 0.95 * gain)


def thump(dur=0.9, seed=0, f0=90, gain=1.0, **_):
    return impact(dur=dur, seed=seed, f0=f0, f1=f0 * 0.6, bright=0.4, gain=gain)


def shimmer(dur=2.0, seed=0, density=18, lo=2200, hi=8000, gain=1.0, **_):
    n = secs(dur)
    r = rng(seed)
    out = np.zeros((n + secs(0.5), 2))
    count = int(density * dur)
    for k in range(count):
        st0 = int(r.uniform(0, n))
        f = r.uniform(lo, hi)
        ln = secs(r.uniform(0.08, 0.35))
        tt = np.arange(ln) / SR
        ping = np.sin(2 * np.pi * f * tt) * np.exp(-tt / (ln / SR / 4)) * r.uniform(0.3, 1.0)
        out[st0 : st0 + ln] += pan(ping, r.uniform(-0.9, 0.9))
    fade = np.ones(len(out))
    fade *= np.minimum(1, np.arange(len(out)) / secs(0.3))
    out *= fade[:, None]
    return norm(reverb(out, 2.0, 0.45, seed + 5, 7000), 0.5 * gain)


def tick(seed=0, f=2100, gain=1.0, pan_pos=0.0, **_):
    n = secs(0.05)
    r = rng(seed)
    t = np.arange(n) / SR
    mono = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.008) + svf(r.standard_normal(n), 4000, mode="hp") * np.exp(-t / 0.003) * 0.4
    return norm(pan(mono, pan_pos), 0.5 * gain)


def tapestop(dur=1.4, seed=0, f0=220, gain=1.0, **_):
    n = secs(dur)
    t = np.arange(n) / SR
    u = t / dur
    freq = f0 * (1 - u) ** 2.5 + 18
    ph = 2 * np.pi * np.cumsum(freq) / SR
    tone = np.sign(np.sin(ph)) * 0.35 + np.sin(ph * 2) * 0.4
    mono = onepole_lp(tone, 1200) * (1 - u) ** 1.2
    # stutter: chop the first part
    chop = (np.sin(2 * np.pi * (14 - 10 * u) * t) > -0.2).astype(float)
    chop = np.where(u < 0.35, chop, 1.0)
    st = pan(mono * chop, 0.0)
    return norm(reverb(st, 1.8, 0.35, seed + 2, 1500), 0.75 * gain)


def drone(dur=10.0, seed=0, f=55, gain=1.0, fade=1.5, **_):
    n = secs(dur)
    t = np.arange(n) / SR
    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.08 * t + seed)
    voices = []
    for k, det in enumerate([0, 0.31, -0.27, 12.0]):
        fr = f * (2 ** (det / 12)) if det == 12.0 else f + det
        saw = 2 * ((fr * t + k * 0.17) % 1) - 1
        voices.append(saw * (0.35 if det == 12.0 else 1.0))
    mix = sum(voices) / 3
    cut = 260 + 340 * lfo
    mono = svf(mix, cut, q=0.9, mode="lp")
    env = np.minimum(1, t / fade) * np.minimum(1, (dur - t) / fade)
    st = np.stack([mono * env * (0.9 + 0.1 * lfo), np.roll(mono, secs(0.013)) * env * (1.0 - 0.1 * lfo)], axis=1)
    return norm(st, 0.35 * gain)


def swell(dur=1.2, seed=0, gain=1.0, **_):
    """Reverse-reverb suck into a hit."""
    hit = impact(1.2, seed, 70, 40, 1.4)[:, :]
    rev = reverb(hit, 2.0, 1.0, seed + 9)[::-1]
    n = secs(dur)
    rev = rev[-n:] * np.linspace(0, 1, n)[:, None] ** 2
    return norm(rev, 0.7 * gain)


def glass(dur=1.6, seed=0, gain=1.0, **_):
    """Shatter: dense bright transients + falling grains."""
    n = secs(dur)
    r = rng(seed)
    out = np.zeros((n, 2))
    for k in range(140):
        t0 = int(abs(r.normal(0, 0.12)) * SR + (k / 140) ** 2 * 0.9 * SR)
        if t0 >= n - secs(0.06):
            continue
        ln = secs(r.uniform(0.01, 0.06))
        tt = np.arange(ln) / SR
        f = r.uniform(3000, 11000)
        g = (np.sin(2 * np.pi * f * tt) + 0.3 * r.standard_normal(ln)) * np.exp(-tt / 0.01) * r.uniform(0.2, 1)
        out[t0 : t0 + ln] += pan(g, r.uniform(-1, 1))
    st = out + impact(dur, seed, 80, 50, 1.5)[:n] * 0.5
    return norm(reverb(st, 1.5, 0.3, seed + 4, 8000), 0.8 * gain)


DESIGNS = {"whoosh": whoosh, "riser": riser, "impact": impact, "thump": thump, "shimmer": shimmer, "tick": tick,
           "tapestop": tapestop, "drone": drone, "swell": swell, "glass": glass}


def place(track, snd, t, gain_db=0.0, align="start"):
    """align='end' places the sound so it ends at t (risers, swells into a hit)."""
    start = secs(t) - (len(snd) if align == "end" else 0)
    g = 10 ** (gain_db / 20)
    a, b = max(0, start), min(len(track), start + len(snd))
    if b > a:
        track[a:b] += snd[a - start : b - start] * g


def render_clip(clip):
    total = secs(clip["dur"] + 0.0)
    track = np.zeros((total, 2))
    for i, c in enumerate(clip["cues"]):
        c = dict(c)
        typ, t = c.pop("type"), c.pop("t")
        gain_db = c.pop("db", 0.0)
        align = c.pop("align", "start")
        seed = c.pop("seed", zlib.crc32(f"{clip['name']}:{i}".encode()) % 100000)
        if typ == "ticks":  # a run of ticks, spacing follows an ease (counter)
            n, t1, ease = c.get("n", 20), c["t1"], c.get("ease", "out")
            for k in range(n):
                u = k / max(1, n - 1)
                tt = t + (t1 - t) * (1 - (1 - u) ** 3 if ease == "out" else u)
                place(track, tick(seed=seed + k, f=c.get("f", 2100) * (1 + 0.15 * u), pan_pos=0.0), tt, gain_db)
            continue
        snd = DESIGNS[typ](seed=seed, **c)
        place(track, snd, t, gain_db, align)
    # gentle bus glue: soft clip
    return np.tanh(track * 1.2) / np.tanh(1.2)


def write_wav(path, st, lufs=-20.0):
    raw = path + ".raw.f32"
    st.astype(np.float32).tofile(raw)
    af = f"loudnorm=I={lufs}:TP=-1.5:LRA=11"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw,
                    "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", path], check=True)
    os.remove(raw)


if __name__ == "__main__":
    sheet, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    only = set(sys.argv[3:])
    for clip in json.load(open(sheet))["clips"]:
        if only and clip["name"] not in only:
            continue
        st = render_clip(clip)
        p = os.path.join(out, clip["name"] + "_SFX.wav")
        write_wav(p, st)
        print("wrote", p, f"{clip['dur']}s")
