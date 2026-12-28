# Remotion project (React video)

```bash
npm install
npx remotion studio src/index.ts                       # preview in a browser
npx remotion render src/index.ts ThreadTitle out/x.mp4  # render
```

Rendering needs Remotion's headless browser. Its download hosts (`remotion.media`, `storage.googleapis.com`) are blocked in this cloud environment unless allowed; until then render with the preinstalled shell:
`--browser-executable=/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell`.

**License:** Remotion is free for individuals and companies with up to 3 people; larger companies need a Company License (see the `remotion-license` skill).
Thai fonts: load Kanit/Sarabun with `@remotion/google-fonts` before using them (the test composition falls back to a system font).
