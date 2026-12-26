# Guide images → motion CG

For when the user supplies still images (GPT / Midjourney renders, moodboards, frames from a reference video). Structure adapted from `charlie947/motion-graphics-skills` reference-to-motion (MIT).

## 1. Sort each image

- **LOOK reference**: gives palette, light, materials, typography feel. Most AI guide images are this.
- **MOVES reference**: frames from a video; gives pace, transitions, the one idea.
- **ASSET**: an image the user wants to appear in the CG itself (background plate, texture, layered parallax).
Ask which, if the user did not say. Map each image to a script scene by file name (`S1_...png`) or ask.

## 2. Break it down (short, in Thai to the user)

Per image: palette as hex (sample it — `python3 -I` + PIL on a downscaled copy, k-means 5 colours), light direction and quality, materials (chrome, glass, emissive), depth (DOF, haze), typography, and the one idea. Then say how it will move: hero move, supporting motion, transition in/out.

## 3. Build

- **Restyle path (default)**: rebuild the scene in three.js to match the look — palette tokens into `COL`, bloom/grade to match the image's contrast, materials to match. AI images often have impossible lighting; match the feel, not the errors.
- **2.5D path (image used as asset)**: split the image into depth layers (foreground / subject / background). Options: the CoDesign plugin's `layerize` and `asset_generate` (background removal, layer decomposition) if installed; otherwise manual masks. Place layers on planes at different depths, move a camera with a small dolly/parallax (≤ 5 % of frame), add light sweeps, particles and the Green Thread on top. Never stretch an AI image beyond ~1.3× its resolution; upscale first.
- AI images must not carry fake text, logos or watermarks into the CG; paint them out or rebuild the type in code.

## 4. Check against the guide

Render the matching still and place it side by side with the guide image (contact sheet). The user judges "does it look like the guide"; the critic judges motion and finish.
