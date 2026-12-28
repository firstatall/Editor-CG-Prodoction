---
name: sound-vo-production
description: Sound team for this repo's video work — sound effects synced to motion CG, Thai voice-over (TTS) and the final mix. Use when asked for SFX / ซาวด์เอฟเฟกต์ for CG clips, a voice-over or พากย์เสียง from a script, music beds, ducking, loudness for YouTube/Facebook or broadcast, or "make the CG feel finished with sound". Pairs with motion-cg-production: every CG clip can get a matching SFX stem from its cue timings.
---

# Sound & VO production

Reply in Thai. Deliver files the editor drops on the timeline: one SFX stem per CG clip (same length, starts at the clip's frame 0), VO per scene, and an optional full mix.

## Tools (in `tools/sfx/`)

| Tool | What it does |
|---|---|
| `sfxsynth.py cues.json OUT/ [clip...]` | Renders deterministic SFX from a cue sheet: whoosh, riser (`align: end` to land on a hit), impact, thump, shimmer, tick / ticks (counter runs), tapestop (freeze), drone (bed), swell (reverse suck), glass (shatter). 48 kHz / 24-bit stereo, each stem at −20 LUFS, TP −1.5. ~2 s per clip on CPU. |
| `make_cues_clip1.py` | Example cue generator: reads the same timings the CG uses (e.g. when the thread passes each year marker). Copy it per clip. |
| `mix.py mix.json OUT.wav` | VO + music + SFX buses, music sidechain-ducked under VO, SFX lightly ducked, limiter, two-pass loudnorm. `target`: `online` −14 LUFS, `broadcast` −23 LUFS (EBU R128; always confirm the station's own spec). |

No numpy/scipy in a fresh container: `pip install numpy` first.

## Sound design rules

1. **Sync to the picture's hit frames.** Take times from the CG scene code / README (number lands, thread ignites, column rises). A riser ends exactly on the hit (`align: "end"`); the impact starts on it.
2. **One hero hit per beat.** Layer riser → impact → shimmer tail on the key moment; everything else stays small (ticks, soft whooshes at −10 to −14 dB).
3. **Whoosh direction follows motion**: pan from where the object enters to where it goes; shorter and brighter for fast moves.
4. **Leave room for VO**: SFX and drone beds sit under the voice; keep 1-4 kHz clear when VO speaks (the mix tool ducks automatically).
5. **Silence is a sound**: the 2540 freeze is a tapestop into near silence. Do not fill every second.
6. Premium / institutional tone: no cartoon boings, no laser zaps, no stock "swoosh" clichés stacked; soft, low, wide.
7. Deliver stems unmixed (per clip) plus an audition MP3 (all stems in scene order with 1 s gaps) for quick approval.

## Voice-over (พากย์)

Options, in order:

1. **Human VO** for final broadcast. Our job: a clean script per scene with timing (seconds available from the CG/scene table), pronunciation notes for names, and the mix.
2. **AI Thai TTS via the CoDesign plugin** (`asset_generate`, capability `text2speech`): needs an IMG.LY login (`login` tool). In a cloud session the sign-in redirect goes to 127.0.0.1 inside the container and may not complete; then run the login from a local Claude session on the user's computer. Check that the model offers Thai and listen-test before using.
3. **Another TTS API the team already pays for** (OpenAI, ElevenLabs, Google, Botnoi for Thai): request the key with `request_credential` for that host; never ask for a key in chat.

For any TTS: split the VO by scene, render each line separately, keep a cue list (scene, start time, text, file), and fit to the scene length (rate ±10 % max; rewrite the line if it still does not fit and tell the user).

## Checklist before delivery

- [ ] Every CG clip with a visible hit has a stem; hits land within 1 frame (40 ms at 25 fps).
- [ ] Stems: 48 kHz, 24-bit WAV, same length as the clip, start at 0.
- [ ] Loudness: stems −20 LUFS; full mix −14 (online) or the broadcaster's spec; true peak ≤ −1 dBTP.
- [ ] No clipping, no clicks at stem start/end (fades in place).
- [ ] Audition MP3 sent first; WAVs after approval (each file ≤ 30 MiB for chat delivery).
