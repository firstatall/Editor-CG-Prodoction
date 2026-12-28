# Remotion project (React video)

```bash
npm install
npx remotion studio src/index.ts                       # preview in a browser
npx remotion render src/index.ts ThreadTitle out/x.mp4  # render
```

Rendering uses Remotion's own headless browser (`npx remotion browser ensure`). In this cloud environment run Node tools with `export NODE_USE_ENV_PROXY=1` first: Node's built-in fetch ignores the HTTPS proxy otherwise and downloads fail with "fetch failed". The environment "Editor-CG-Prodoction" allows the download hosts.

**License:** Remotion is free for individuals and companies with up to 3 people; larger companies need a Company License (see the `remotion-license` skill).
Thai fonts: load Kanit/Sarabun with `@remotion/google-fonts` before using them (the test composition falls back to a system font).
