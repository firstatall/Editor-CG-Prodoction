# Render pipeline

Code lives in `tools/cg-render-3d/` (three.js scenes) and `tools/cg-render/` (2D canvas, alpha clips). Read their READMEs.

## Environment facts (cloud container)

- Chromium: `/opt/pw-browsers/chromium-*/chrome-linux/chrome`, Playwright global (`NODE_PATH=/opt/node22/lib/node_modules`). WebGL needs `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`.
- ES modules need HTTP: `npx http-server -p 8123 -s -c-1 .` (file:// blocks module imports).
- Cloud environment **Editor-CG-Prodoction** (personal) also allows `api.firecrawl.dev`, `api.higgsfield.ai`, `remotion.media`, `storage.googleapis.com`, and its setup script installs numpy, higgsfield-client, firecrawl-cli and the Remotion project. Node CLIs (firecrawl, remotion) need `export NODE_USE_ENV_PROXY=1` or their downloads fail with "fetch failed".
- Firecrawl keyless free tier works for `search` / `scrape` / `interact` (rate-limited); `crawl`, `map`, `download` need `firecrawl login --browser`.
- Network: npm, PyPI, Google Fonts (TTF via `fonts.googleapis.com` with a plain curl UA) and raw.githubusercontent.com work. Stock sites (Pexels, Pixabay, Freepik, Envato, Poly Haven, jsdelivr, unpkg) are blocked; ask the user to allow a host in the environment settings or upload assets.
- Speed: ~2.5-3.5 s per 1080p frame with bloom on 4 CPUs (SwiftShader). Two parallel workers ≈ 1.6× throughput. Budget before promising times.
- The container can be replaced between sessions: anything not pushed is lost. Push code; re-render video when needed.

## Engine rules

- One clock: `build()` returns `update(t)`; `renderFrame(f)` calls it with `t = f / FPS`. No timers, no `Math.random()` at render time (`rng(seed)`, `hash(n)`).
- Load fonts before frame 0 (`document.fonts.load` per weight + TTFLoader for 3D text).
- Linear HDR scene → `UnrealBloomPass` (strength ≈ .55, radius ≈ .4, threshold ≈ .9) → `OutputPass` (ACES) → finish pass (subtle CA, vignette, grain, saturation) → SMAA.
- Emissive values: thread core ≈ 2.4×, halo ≈ .35× at 20 % opacity. Higher values blow the frame out to a grey-green haze (seen in v2 first draft).
- Do not put glossy floors under point lights: they mirror the lights as ugly blobs.

## Motion blur (mandatory)

Accumulate N sub-frames per output frame spread over a 180° shutter (`SHUTTER = 0.5` of a frame): sample times `t + (i/(N-1) - .5) * 0.5 / FPS`. Render the scene into a HalfFloat target per sample, average into an accumulation target, then run bloom/finish once on the average. N = 6-8 for fast moves (4 ghosts), 3-4 for slow drifts. Cost ≈ N × scene pass + 1 × post. Alternative for 2D/HTML: render sub-frames and blend with ffmpeg `tmix`.

## Camera

- Build a Catmull-Rom spline through position keys and one through look-at keys; map time to the spline parameter with one global ease (in at the start, out at the end) so velocity is continuous at every key.
- Interpolate FOV/zoom in log space. Never zoom in then straight out.
- Add a very small low-frequency drift (sum of 2-3 sines, amplitude ≈ 0.3 % of frame) for an operated feel; never shake.

## Counters and text

- Odometer: each digit slot shows the current and next digit sliding vertically by the fractional part, with opacity falloff; motion blur does the rest.
- 3D text: Kanit TTF via TTFLoader → TextGeometry with bevel; chrome/gold `MeshPhysicalMaterial` lit by `RoomEnvironment`. Keep env intensity ≈ 0.9-1.2 so chrome does not read as plastic.

## Output and delivery

| Clip kind | Render | Deliver |
|---|---|---|
| Full-frame shot | JPEG q.97 frames → H.264 CRF 12 master | 2-pass H.264 sized to ≤ 27.5 MiB (`tools/cg-render-3d/deliver.sh`) |
| Light overlay | on pure black, no grain/vignette | `_onBlack.mp4`, editor uses Screen / Linear Dodge |
| Solid overlay (stamp, lower third) | PNG frames, transparent | QuickTime Animation (qtrle, argb) `.mov` |
| Alpha clip too big | — | `_FILL.mp4` + `_MATTE.mp4` (Track Matte Key, Luma) |

Grain makes H.264 big: CRF 12 masters run 130-170 MB for 12-15 s; always run the 2-pass delivery encode. Build a review reel (all clips, file name burned in, 720p CRF 24-26) and send it first.
