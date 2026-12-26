---
name: motion-cg-production
description: Broadcast-grade motion CG footage for video editors, built in code (three.js / Canvas → headless Chromium → ffmpeg) for this team (First@all, Thai documentary and corporate work). Use when asked to read a video script and make the motion graphics for its scenes, to turn reference or AI-generated guide images (e.g. from GPT) into motion CG, to redo or polish CG that a client called stiff, cheap or unfinished, or to deliver CG clips for an edit (Premiere / After Effects). Covers script parsing (only items marked "(Motiongraphic)"), style frames, the deterministic render engine, motion blur, camera language, an independent-critic QA loop, and delivery under the 30 MB chat limit.
---

# Motion CG production (code-built, broadcast grade)

The user is a Thai editor / producer. Reply in Thai. On-screen text follows the script (Thai unless it says otherwise).
The deliverable is **footage for the editing team**, never a plan document, unless the user asks for a plan.

Read only the reference your step needs:

| Step | Read |
|---|---|
| Storyboarding, choosing moves, transitions | `references/motion-grammar.md` |
| Taste, restraint, what pros do differently | `references/pro-principles.md` |
| Building and rendering (engine, motion blur, camera, codecs, delivery) | `references/render-pipeline.md` |
| Starting from guide images (GPT / moodboard / reference video) | `references/image-guide-to-motion.md` |
| What this client already rejected, and why | `references/client-lessons.md` |

## Non-negotiables

1. **Scope = the script's "(Motiongraphic)" markers.** Build only items the script tags `(Motiongraphic)` (or `(Motiongraphic + ภาพจากลูกค้า)`). Supers, lower thirds and on-screen text columns are the editors' job unless asked. Footage, photos and "ถ่ายใหม่" items are not CG.
2. **No invented facts.** Numbers, names, dates come from the script. Anything illustrative (map dots, placeholder portraits) is labelled DRAFT in the file name and said so in the reply.
3. **Deterministic frames.** Every frame is a pure function of time `t`; seeded randomness only; `window.renderFrame(f)` can be called in any order.
4. **Motion blur on every moving shot.** Accumulate sub-frames over a 180° shutter (see render-pipeline). No blur = the "stiff / amateur" complaint.
5. **Continuous camera.** Camera paths are splines with velocity that never drops to zero mid-shot; no stop-and-go at keyframes; zoom in log space; a slow 3-5 % push on any hold.
6. **No frozen frames** (> ~0.6 s with nothing moving) except the final hold, which still drifts.
7. **No hard pops, no full-screen flat flashes.** Things arrive with ease-out, leave with ease-in; flashes are a short bloom bump, never a solid colour frame.
8. **The builder never grades its own work.** Before delivering, run the critic loop below with a fresh agent.
9. **Deliver files the editors can drop in**, each under 30 MiB for the chat (`SendUserFile` limit). Bigger masters: compress (2-pass H.264) or split into FILL + MATTE.

## Workflow

1. **Read the script** (`pandoc file.docx -t markdown`). List every `(Motiongraphic)` item per scene with its timecode, VO line and what it must show. Note script problems (timing that does not fit, typos) in one short list.
2. **Ask once, only what is missing**: aspect (default 16:9 1920×1080 25 fps), brand colours/logo, whether guide images are coming. Otherwise decide and say what you assumed.
3. **Style frames first.** Render 3 stills (the hero shot, one data shot, the end card), contact-sheet them, look at them yourself, fix, then show the user before the long render. A full render is hours on CPU: never start it on an unapproved look.
4. **Draft render** at 960×540, 1 sample/frame, to judge rhythm. Then the **master**: 1080p, motion blur, grade, grain.
5. **Critic loop** (fresh read-only agent, default reject): give it the contact sheets (one frame every 0.5-1 s), the brief and `references/motion-grammar.md` + the checklist below. Fix the top items, re-render only the changed clips, send to a *new* critic that verifies item by item. Stop when it passes or gains turn cosmetic.
6. **Deliver**: per-clip files + a review reel (all clips back to back, file name burned in) + update `clip-XX/CG_Footage/README.md` (what each file is, which scene, key timings in seconds, blend mode). Commit and push the tool code, not the video binaries.

## Pre-delivery checklist

- [ ] Every clip maps to a `(Motiongraphic)` item; nothing extra, nothing missing.
- [ ] Motion blur on; no strobing on fast moves; no stop-and-go camera.
- [ ] Frame 0 is a finished composition (or a clean start from black when it is a transition).
- [ ] Lead subject fills 60-85 % of the frame in feature beats; no dead empty bands.
- [ ] No text cut off, colliding or blooming into mush; numbers read exactly as the script.
- [ ] Glow/bloom controlled: highlights not clipped to flat white; background not lifted to grey haze.
- [ ] Counters roll (odometer slide + blur), never snap digit to digit.
- [ ] Overlay clips: `_onBlack` for light elements (Screen/Add), alpha `.mov` only for solid graphics.
- [ ] Each file ≤ 30 MiB; names `C{clip}_S{scene}_{What}[_DRAFT|_onBlack].{mp4|mov}`.
- [ ] README updated with timings an editor can cut to.
