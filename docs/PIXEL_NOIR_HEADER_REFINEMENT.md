# Header and scrollbar refinement — 25 October 2026

The header now uses the user-supplied `REGULENS_Pixel_Noir_Codex_Kit/assets/Moonlit Cherry Blossom Study.png` instead of the earlier narrow panorama. Its original bytes are copied unchanged to `frontend/public/regulens/pixel-noir/moonlit-cherry-blossom-study.png`. A responsive CSS `cover` crop fills the entire header. Overview height follows its width to retain the moon, desk and cat on desktop; compact review and short-screen headers keep the inspection area visible. Mobile has its own framing. Focus mode still collapses the scene.

The full source contains no baked REGULENS sign or camera. No generative artwork or image repainting was used. The browser applies the visual crop; the source file remains intact.

The root page and nested scroll areas use a 10px dark track with copper/amber thumb, brighter hover/active states and a squared profile. Chromium/WebKit receive scrollbar pseudo-element styling; the standard thin/color properties provide Firefox fallback. The actual browser check covered Chrome, including a real page scroll, sidebar scroll, and horizontal/vertical evidence-viewer scroll. Forced-colors mode retains system colors.

Changed: `frontend/src/PixelNoir.tsx`, `frontend/src/styles.css`, `scripts/prepare_pixel_noir_assets.py`, the new runtime image and regenerated asset QA manifest. No backend or evidence processing changed.

Verification: production build PASS; six viewports (2560×1440, 1920×1080, 1440×900, 1366×768, 1024×900, 390×844), each on Overview and the scrutiny workbench. The image fills the header without side gaps; the page has no horizontal overflow; desktop/laptop document previews stay above the fold. Source-image filters remain absent, Focus mode works, and no browser runtime errors occurred. The original source and served image hashes match.

Proof: `assets/pixel-noir/header-refinement/VERIFICATION.json` and neighboring screenshots. This is a targeted visual/scrolling check; the earlier backend and workflow suite results remain the preceding release's evidence. Firefox and Safari were not run for this follow-up.

The running local address remains http://127.0.0.1:50686. Reload an already-open tab to receive the new built assets. The earlier header delivery is retained as `submissions/regulens-pixel-noir-before-header-refinement.zip`; the current delivery archive includes this update. The prior package startup smoke result remains bound to its recorded earlier archive hash; this follow-up verifies the new build in the running browser and verifies archive contents/hashes.
