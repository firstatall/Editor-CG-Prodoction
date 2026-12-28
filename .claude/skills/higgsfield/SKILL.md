---
name: higgsfield
description: Generate AI images and short AI video clips (text-to-image, image-to-video, e.g. Seedream, Seedance, Kling) through Higgsfield Cloud with the official higgsfield-client Python SDK. Use when the user asks for Higgsfield, for AI-generated video footage or b-roll, or to animate a still (style frame, Canva image) into a moving shot. Paid: every call spends Higgsfield credits.
---

# Higgsfield (AI image & video generation)

Official SDK: `higgsfield-client` (Apache-2.0, https://github.com/higgsfield-ai/higgsfield-client). API host: `api.higgsfield.ai`.

## Before any call

1. **Cost.** Every generation spends paid Higgsfield credits. The user said not to spend extra money without asking: confirm before the first paid call in a session, say roughly how many generations you plan.
2. **Access.** The host must be allowed in the environment network settings, and a key must be saved:
   - `request_credential` for host `api.higgsfield.ai`, header `Authorization`, prefix `Key`, value `API_KEY:API_SECRET` (from https://cloud.higgsfield.ai). Never ask for the key in chat.
   - Then set a dummy env so the SDK starts: `export HF_KEY="dummy:dummy"` (the proxy replaces the header with the real key).
3. `pip install higgsfield-client` if missing.

## Use

```python
import higgsfield_client
r = higgsfield_client.subscribe('bytedance/seedream/v4/text-to-image',
    arguments={'prompt': '...', 'resolution': '2K', 'aspect_ratio': '16:9'})
print(r['images'][0]['url'])
```
Video and image-to-video models take an input image URL; see the SDK README / examples for the model ids available to the account.

## Rules for our CG work

- Prompt like a production brief: lens, light, exposure, camera move ("slow dolly, ~25 cm, keep geometry"), "no text, no logos, no watermark".
- Clips are short (4-5 s), often 720p/24 fps: upscale/interpolate for 1080p25 and say that it is not native detail.
- Reject clips whose geometry warps; regenerate rather than hide.
- Keep a ledger in the clip folder: model, prompt, seed, job id, cost, which frames were used.
- Free alternatives first when they are good enough: Canva `generate-image` (approved by the client), our own three.js engine (`tools/cg-render-3d`), Remotion (`tools/remotion`).
