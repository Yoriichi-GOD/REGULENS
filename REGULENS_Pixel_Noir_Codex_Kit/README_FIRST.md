# REGULENS — Pixel Noir Codex Kit

**Start with `REGULENS_PIXEL_NOIR_CODEX_BRIEF.md`.**

This kit contains the researched design references, detailed Codex instructions for *all routes*, generated pixel-art reference and original UI screenshots, the header/page environment, camera logo art, standalone postbox/cat/lamp assets, plus **nine first-pass individual cutouts** from the last flattened illustration sheet. The original full sheet and a repeatable crop script are also included.

To use: unzip into your project's UI-design folder or repo root; then ask Codex to **read the entire brief and inspect the current application before editing**. Use the existing app's static assets folder conventions when importing the images; do not just point a CSS background at the reference mockup. No special framework is assumed.

### Transparent sprite crop caution

The nine generated cutouts are already isolated into nine RGBA PNGs under `assets/sprites`, but the source collage isn't a layered sprite atlas. Some cutouts have imperfect source-edge details; view `references/sprite-contact-sheet.jpg` and inspect alpha before production use. The spec gives exact cleanup and placement guidance. No claim that crops are pixel-perfect.

### Included design files

- Header: `assets/header-panorama.png` (source art includes logo text and cat; avoid duplicates)
- Page background: `assets/workspace-background.png`
- Camera: `assets/postal-camera-original.png`, `assets/postal-camera-pixel-variant.png`
- Postbox: `assets/red-postbox.png`
- Sleeping cat: `assets/sleeping-cat.png`
- Lamp: `assets/bankers-lamp.png`
- Source sheet: `assets/decorative-objects-sheet.png`
- Nine initial sprites: `assets/sprites/*.png`
- Target image and two current screenshots: `references/*.png`
- Contact sheet: `references/sprite-contact-sheet.jpg`
- Source dimensions/bounds: `SPRITE_CROP_MANIFEST.json`
- Reproducible crop script: `tools/split_decorative_sheet.py`

Do not include design-source/reference files in production builds unnecessarily. No fonts are included in this kit; the brief links to licensed font sources for Codex to integrate if appropriate.
