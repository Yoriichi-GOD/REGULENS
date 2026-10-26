# REGULENS Pixel Noir — implementation and verification

> Header follow-up (25 October 2026): the active header now uses the full Moonlit Cherry Blossom Study with a full-width responsive CSS crop. Custom theme scrollbars were added. See [the follow-up and its verification](PIXEL_NOIR_HEADER_REFINEMENT.md); the panorama-crop details below describe the initial release.

Completed locally on 25 October 2026 in `C:\Users\nrgen\.codex\scratch\Regulens`.

The supplied pasted message, Markdown brief, target mockup, asset folder, crop manifest and preparation instructions were reviewed before implementation. The brief was treated as the design specification within the user's request to implement it. This release changes presentation and accessibility behavior; the regulatory engine, routes, database semantics and historical benchmark results retain their existing scope.

## Open the app

Current local UI/API: **http://127.0.0.1:50686**. This is the running loopback instance, not a public deployment. The next launch may allocate a different free port; `.runtime/ports.json` is authoritative. `python scripts/start_dev.py --production --no-seed` starts the built app without reseeding an existing store.

## Definition of Done

| Requirement | Result and evidence |
|---|---|
| Pixel Noir identity across the app | PASS: camera brand, live pixel headings, black/charcoal panels, amber actions, copper borders and shared archive scene on all eleven routes. |
| Responsive header and lower background | PASS: optimized environment underlay; full overview scene, compact workbench scene and session-persistent Focus mode. The source crop removes the entire baked logo/camera; only the original scene's one cat remains. |
| Nine transparent crop outputs | PASS: all nine exported, all four corners transparent, checkerboard inspection retained. Five accepted; four omitted from UI for clipped primary contours. |
| Contextual decoration | PASS: books in rulebook/benchmarks, dossier on Applications, filebox on Queue, lantern/book on Overview. Decoration stays outside evidence and forms. |
| Evidence fidelity | PASS: original preview response hash remains identical before/after zoom and overlay changes; image and ancestors have normal opacity and no filters. Source links, field highlights and overlays remain live. No decorative watermark is applied to documents. |
| Real data and truthful scope | PASS: totals come from the API. Existing synthetic/mock indicators, unavailable-source results, preliminary-review wording and disabled live integrations remain visible. No fabricated application or benchmark data was added to the running store. |
| Laptop/mobile usability | PASS: 55 route/viewport checks at 1920×1080, 1440×900, 1366×768, 1024×900 and 390×844. No page-width overflow; desktop/laptop source previews appear above the fold. Mobile dialog bounds and internal width are checked separately. |
| Keyboard and motion | PASS: search shortcut, skip link, navigation/Escape, dialog focus containment, focus restoration, Focus mode persistence and reduced motion. |
| Regression and release | PASS: production build, 20 backend tests, all 12 original browser workflows, all 11 additional Pixel Noir acceptance groups. Separate source package keeps the earlier delivery intact. |

The contrast check samples 69 operational text elements on solid surfaces; the minimum measured ratio is 7.9:1. This is a scoped browser check, not a complete accessibility certification.

## Routes reviewed

All eleven were rendered in Chrome, captured at 1440×900, and checked at all five target viewport sizes:

- `/` — Overview, real totals, findings mix and activity.
- `/applications` — Applications, category/status filters, search, empty state and new application dialog.
- `/queue` — Review queue and case entry.
- `/applications/APP-DEMO-018` — Scrutiny workbench, document rail, original preview, extracted fields, findings and actions.
- `/intelligence/APP-DEMO-018` — Document intelligence and evidence context.
- `/sources` — Source results, mock conditions, provenance and unavailable state.
- `/rulebook` — Source handbook links, rule detail, explicit simulation scope and role restrictions.
- `/infrastructure` — Original plan images and bounded conclusions.
- `/benchmarks` — Existing measured results and their scope; benchmark data was not regenerated for this redesign.
- `/audit` — Existing recorded actions, timestamps and inspectable event dialogs.
- `/settings` — Role switching, capabilities and connection status.

## Asset decisions

Original kit: `REGULENS_Pixel_Noir_Codex_Kit/`. It remains intact. Prepared runtime assets live in `frontend/public/regulens/pixel-noir/`.

| Sprite | QA decision | UI use |
|---|---|---|
| 01 ivy book stack | Accepted after disconnected fragments removed | Benchmark heading |
| 02 standing rulebooks | Accepted after disconnected fragments removed | Rulebook heading |
| 03 ink quill and letters | Omitted: clipped right primary contour | None |
| 04 wax-sealed dossier | Accepted after disconnected fragments removed | Applications heading |
| 05 archive trunk and books | Omitted: clipped left primary contour | None |
| 06 lantern and open book | Accepted after disconnected fragments removed | Overview callout |
| 07 filebox, clock and ink | Accepted after disconnected fragments removed | Queue heading |
| 08 drink and papers | Omitted: clipped left primary contour | None |
| 09 globe and books | Omitted: truncated upper primary contour | None |

`python scripts/prepare_pixel_noir_assets.py` reproduces the component masks, trimming, transparent safety borders, optimized header/background and logo outputs. It uses the manifest-aligned supplied crops rather than a uniform grid. No replacement artwork was invented to conceal clipped edges. `image-rendering: auto` was selected after display-size inspection; these high-resolution painted pixel assets degraded with forced pixelation when reduced.

The separate sleeping cat is intentionally unused. A banker lamp output is prepared but not overlaid on the already illustrated header. The camera is used only as the sidebar brand icon and favicon. Art is decorative, inert, has empty alt text and is hidden from assistive technology.

QA: `assets/pixel-noir/asset-qa/asset-manifest.json` and `sprites-after-checkerboard.png`.

## Typography and component approach

- Pixelify Sans 400/600: live brand, page and panel headings.
- Silkscreen 400: short overlines and environment labels.
- IBM Plex Sans 400/500/600: body text, evidence controls, labels and tables.
- IBM Plex Mono 400: identifiers, hashes, numbers and timestamps.

All four font families are bundled locally through Fontsource; the browser acceptance run requested no remote assets. OFL notices are included under the runtime asset `licenses/` folder. The approved art is user-supplied; no new artwork license claim is made.

The existing React controls were retained and themed after consulting the 8bitcn and shadcn component documentation. No component-framework migration or animation package was needed. Native CSS provides short hover/reveal effects with reduced-motion support. `layout.css` holds the existing layout in a lower-priority cascade layer; `styles.css` owns the Pixel Noir tokens and appearance. This preserves the existing responsive structure while making theme precedence explicit.

## Files changed or added

- `frontend/src/main.tsx`: local fonts, shared shell/art, skip link, mobile navigation semantics and normal source-image visibility, and an honest loading/error state for Infrastructure evidence.
- `frontend/src/PixelNoir.tsx`: reusable scene, persistent Focus mode and contextual route art.
- `frontend/src/styles.css`, `frontend/src/layout.css`: theme and retained layout layer.
- `frontend/index.html`: theme metadata, favicon and title.
- `frontend/package.json`, `frontend/package-lock.json`: the four Fontsource packages.
- `frontend/public/regulens/pixel-noir/`: optimized runtime art, nine cleaned outputs and font notices.
- `scripts/prepare_pixel_noir_assets.py`: reproducible art preparation and QA inventory.
- `scripts/pixel_noir_tests.mjs`: route, responsive, evidence, typography, contrast and keyboard acceptance checks.
- `scripts/verify_pixel_noir.py`: original workflow suite on a copied store and separately owned test server.
- `scripts/browser_tests.mjs`: optional runtime/output/report paths; original test behavior retained.
- `scripts/package_delivery.py`: optional separate output/manifest and supplied-kit inclusion.
- `README.md`, `docs/THIRD_PARTY_NOTICES.md`, this report and `assets/pixel-noir/`: reproduction instructions and new verification evidence.

No backend source or backend test file changed. All seven checkpointed backend files match their original hashes. Twenty-five original stored evidence files match before/after the isolated workflow runs. The initial checkpoint and original hashes are retained at `.runtime/pixel-noir/before-source.zip` and `before-source-hashes.json`.

## Verification evidence

- `assets/pixel-noir/BACKEND_TEST_RESULTS.xml`: **20 passed**. One existing Starlette/httpx deprecation warning remains.
- `assets/pixel-noir/WORKFLOW_TEST_RESULTS.json`: **12 passed**. Upload/extraction, finding/source/rule context, review persistence, JSON/PDF downloads, source outage/retry, three distinct golden cases, rectification/history, role enforcement and responsive navigation.
- `assets/pixel-noir/PIXEL_NOIR_TEST_RESULTS.json`: **11 passed**, including 55 route/viewport checks, 69 contrast samples, source-image hash/rendering checks, keyboard behavior, no unexpected failed requests and no remote runtime requests. Initial `/me` 401 is recorded separately as expected before synthetic session creation.
- `assets/pixel-noir/INTEGRITY_VERIFICATION.json`: source evidence and backend hash checks.
- `submissions/PIXEL_NOIR_PACKAGE_SMOKE_RESULT.json`: safe archive extraction, fresh database with six seeded cases, real OCR, golden-case distinctions, PDF generation, occupied-port preservation and packaged frontend assets. This reused the installed Python environment; it was not a fresh operating-system installation.
- `assets/pixel-noir/screenshots/route-audit/route-inventory.json`: all eleven route captures, no page errors.
- `assets/pixel-noir/screenshots/responsive/`: exact viewport captures, keyboard states and corrected mobile dialog.
- `assets/pixel-noir/screenshots/workflows/`: executed workflow screens and downloaded JSON/PDF reports from the isolated test store.

The first workflow attempt failed because a test-file edit used the wrong text encoding. The file was restored from the checkpoint and edited explicitly as UTF-8. A fresh-page keyboard test and expected-auth-response classification also needed correction. Separately, visual inspection found real mobile dialog overflow that a page-width test missed; the container was fixed and a dialog-bounds assertion added. The final route-image audit also exposed a nested Infrastructure request being captured before its evidence loaded. The page now distinguishes loading/error from missing evidence; a new acceptance check waits for the real plan and follows its case link. Those failed reports remain alongside the passing final reports.

Useful screenshots:

- `assets/pixel-noir/screenshots/responsive/overview-1920x1080.png`
- `assets/pixel-noir/screenshots/responsive/overview-1440x900.png`
- `assets/pixel-noir/screenshots/responsive/workbench-1366x768.png`
- `assets/pixel-noir/screenshots/responsive/workbench-1024x900.png`
- `assets/pixel-noir/screenshots/responsive/overview-390x844.png`
- `assets/pixel-noir/screenshots/responsive/mobile-new-application-dialog.png`

## Reproduce and remaining limits

Build with `npm.cmd run build --prefix frontend`. Start locally using the README, then run `node scripts/pixel_noir_tests.mjs` and `python scripts/verify_pixel_noir.py`. The latter copies the current store and runs the original workflow suite without adding applications or review actions to the user's working database. It preserves its copied evidence and stops only its own temporary API process.

The finished scope is the supplied Pixel Noir redesign of the existing local prototype. Chrome on Windows was verified; Safari, Firefox, a physical mobile device and screen-reader usability were not tested. The contrast sample does not cover every pixel over decorative imagery. No cloud deployment or container runtime was performed in this redesign.

Existing product limits remain explicit: synthetic data, simulation policy interpretations, open local demo identities, unavailable live AICTE/DigiLocker connectors, unavailable PDF trust-chain verification and unmeasured human time savings. The redesign does not establish real-world regulatory accuracy or official approval authority. No official deadline or problem-statement amendment was revalidated during this visual implementation; consult the existing completion scorecard before external submission.
