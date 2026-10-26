# REGULENS — PIXEL NOIR: implementation contract for Codex

**Read this file from top to bottom before touching the repository.** This is a *working AICTE regulatory-scrutiny application*, not a concept landing page. Implement the redesign in the actual existing app and retain all operational flows. Use the images under `assets/`, the before/after UI screenshots under `references/`, and the nine initial cutouts under `assets/sprites/`.

## 0. Immediate instructions and priority

1. Inspect the current repository, existing routing and every page before editing. Create a feature branch or checkpoint of the current working state; do not erase or rewrite business logic.
2. Respect the **October 28, 2026 user-reported SIH submission deadline**; verify the precise deadline separately through the relevant portal, and do not jeopardize a working submission to chase decoration. Make the functional submission and evidence/reporting checks a release gate.
3. Implement **REGULENS Pixel Noir**, using the `references/pixel-noir-target-mockup.png` as the principal visual reference. The reference is *not* a functioning page to display as one large image.
4. Actual design language: **black / charcoal work surfaces, copper-and-amber controls, 1990s 16/32-bit-style pixel-art environments**, a vintage camera-lens identity, cozy nighttime postal/archive artifacts, restrained pixelated ornamentation. No generic navy or purple dashboard panels; sky/window art may retain blues/purples.
5. Render real, editable UI, live text, controls, and data over the art. Never embed text/buttons into screenshots and pretend they function.
6. Do **not** alter real uploaded PDFs/images/document pixels to make them “parchment” or “pixelated”. Style the **viewer frame**; keep the original evidence content visually faithful and preserve overlays, annotations, zoom, PDF/print and accessible text layers.
7. All visual assets must be conditional and contextual; never cover findings, form fields, source citations, action buttons, or a source document.

## 1. Primary sources in this kit

### Screenshots (reference only)

- `references/regulens-original-overview.png` — current white Overview screen; inventory its data/controls.
- `references/regulens-original-application.png` — current application scrutiny workstation, document viewer, evidence list, finding cards; preserve geometry and interaction logic.
- `references/pixel-noir-target-mockup.png` — desired Pixel Noir look and direction, *not* literal copy. The illustrative design may show details not yet implemented: do not fabricate data/features.
- `references/sprite-contact-sheet.jpg` — view of the nine manually extracted decorative clusters; visually check their cut edges before integrating.

### Full environment and primary transparent PNGs

| Bundled file | Design role | Integration rule |
|---|---|---|
| `assets/header-panorama.png` | Broad illustrated retro archive/post-office header | **Art**, not UI; moon window, warm lamps, books, cat and postbox; retain height and crop intelligently. **Warning:** illustration already has raster REGULENS text/camera and cat. Avoid duplicate overlays. |
| `assets/workspace-background.png` | Subtle all-page background behind cards/panels | Use low-opacity underlay and deep-black gradient; focus art toward margins; use black overlay behind real data. |
| `assets/postal-camera-original.png` | Camera-and-postal-stamp logo source | Preserve original, transparent art; it is more realistic than pixel art. |
| `assets/postal-camera-pixel-variant.png` | Pixel-stylized derivative of camera | Prefer as actual site/app logo; check at 48–80px and compare to reference. Don't use an unreadable oversized logo. |
| `assets/red-postbox.png` | Postal decoration | Far-left sidebar lower empty area (or Overview decoration); **not** an actionable inbox icon. |
| `assets/sleeping-cat.png` | Cat mascot | Header ledge or Overview companion; **do not place a second cat atop the baked cat in the header**. |
| `assets/bankers-lamp.png` | Green lamp, quill and books | Overview / review empty-state corner, never obscure evidence or inputs. |
| `assets/decorative-objects-sheet.png` | Original flat nine-object sprite sheet | Source of truth for the nine cutouts; do **not** display the whole sheet stretched behind panels. |

### Nine separate cutouts prepared from last sheet

Files already exist in `assets/sprites/`:

1. `01-ivy-book-stack.png` — stacked old rulebooks, leafy decoration.
2. `02-standing-rulebooks.png` — row of bound rulebooks.
3. `03-ink-quill-and-letters.png` — ink, quill and correspondence.
4. `04-wax-sealed-dossier.png` — sealed application document bundle.
5. `05-archive-trunk-and-flowers.png` — institutional archives / storage.
6. `06-lantern-and-open-book.png` — reading, scrutiny workbench, educational empty state.
7. `07-filebox-clock-and-ink.png` — pending queue and archival time.
8. `08-hot-drink-and-papers.png` — quiet desk, audit history empty state.
9. `09-globe-and-books.png` — research and benchmark lab contextual art.

**These are *first-pass rectangular crops*, not source-layer sprites.** The original art was generated as a single flattened composition with some clusters touching/overlapping; alpha transparency does *not* automatically encode nine independent layers. Some crops may contain clipped petals, foliage, book edges, tiny color fragments or flat cut lines. Inspect in the contact sheet and clean these masks before shipping. `SPRITE_CROP_MANIFEST.json` records crop coordinates; `tools/split_decorative_sheet.py` regenerates the initial cuts. You may fix an individual crop with hand polygon alpha masking, pixel-aware eraser / Pixelorama / Aseprite, then export as RGBA PNG, but DO NOT erase meaningful art or leave rectangular black backdrops. If a crop cannot be made seamless, **omit that decorative sprite** and use a clean alternate—never conceal defects with opaque rectangles.

### Expected repository paths (adapt, don't impose structure)

Copy into the app's existing public static assets system, e.g.:

```
public/regulens/pixel-noir/
  header-panorama.webp
  workspace-background.webp
  postal-camera-pixel-variant.png
  red-postbox.png
  sleeping-cat.png
  bankers-lamp.png
  sprites/
    01-ivy-book-stack.png
    ...
    09-globe-and-books.png
```

Retain uncompressed originals in an assets/source location outside the runtime bundle if that's consistent with repository conventions. Prefer optimized web versions for backgrounds; for pixel-art sprites preserve sharp edges and transparency; verify against originals rather than blindly converting. Ensure no real URLs are hardcoded to `localhost` numeric ports.

## 2. Nonnegotiable functional surface inventory — ALL routes

Before restyling, click through every application route and note what currently works. Ensure all of these are addressed with the *same* global theme and still function:

| View / area | Keep working | Contextual pixel decoration (optional; choose **one** small asset, not all) |
|---|---|---|
| **Overview** | Review operations, current application counts, applications received, preliminary-review status, queue, attention/finding breakdown, links to workbench, `New application`. Values reflect actual state. | `06-lantern-and-open-book` in an empty/hero side region, or small banker's lamp; leave metrics unobscured. |
| **Applications / application detail** | Search, filtering, list, create/open application, ID, AY, version, status, evidence upload, submitted documents, preview, findings, export JSON/PDF, `Run checks`. | `04-wax-sealed-dossier` tiny near intake header/empty state; NO faux parchment overlay on actual files. |
| **Review queue** | Sort/filter, priorities/status, reviewer actions, drilldown; do not change result meanings. | `07-filebox-clock-and-ink` when no queued reviews / unused lower corner. |
| **Source verifications** | Real reference comparisons, verification attempt statuses and provenance; don't fake authenticity or completed checks. | `03-ink-quill-and-letters` in no-source-selected empty state; optional small camera emblem as a process icon. |
| **Rulebook** | Policy/version browsing, search, regulation/checklist text, links from finding to rule. Keep policy text legible. | `02-standing-rulebooks` for section hero; `01-ivy-book-stack` for no rule selected. |
| **Infrastructure** | Physical/institutional evidence, facilities, data display, validations, real source-linked claims. | `05-archive-trunk-and-flowers` in genuinely unused corner; omit if too literal/irrelevant. |
| **Benchmark lab** | Benchmarks, evaluation results, runs, evidence/accuracy labels, meaningful scales. | `09-globe-and-books` on intro/empty state; don't confuse decorative globe for geographic evidence. |
| **Audit trail** | Real event history, filters, timestamps, actor/action, changes, links, immutable records, exports. | `08-hot-drink-and-papers` when the trail is empty; optional small sealed letter for header. |
| **Integrations & settings** | Connections, status, configured options, validation, save/error states and credentials masking. | Usually **none**; if empty, subtle quill in an informational panel only. Never compromise settings usability. |
| **Global search** | Search application query, shortcuts, result navigation, keyboard accessibility, loading and zero results. | No decoration inside results; just a clean black input with amber focus. |
| **Application scrutiny workbench** | Document list, independent viewer, overlay, zoom, evidence-source links, findings/action cards, status, tabs (`Scrutiny workbench`, `Document intelligence`, `Audit history`), `Run checks`, export. | Mostly **no decoration** in workbench; allow narrow visual border/header ambiance only. |

If nested subroutes, dialogs, tables, settings pages, error states, first-use tours or responsive layouts exist beyond the table, discover and skin them too. No tab left with the old white/green theme.

## 3. Pixel Noir visual tokens

Aim for **neutral black, NOT dark navy**. Suggested CSS variables (adjust contrast during testing):

```css
:root[data-theme="pixel-noir"] {
  --pn-void: #030302;
  --pn-bg: #070605;
  --pn-panel: #0d0b09;
  --pn-panel-raised: #15110d;
  --pn-control: #1b1510;
  --pn-border: #55402b;
  --pn-border-subtle: #322a23;
  --pn-amber: #f2b65e;
  --pn-gold: #dab074;
  --pn-rust: #bc6234;
  --pn-brass: #ac7d42;
  --pn-text: #f7efe0;
  --pn-muted: #bbb0a1;
  --pn-dim: #8c8277;
  --pn-success: #65c789;
  --pn-warning: #e5b45b;
  --pn-error: #ec7466;
  --pn-focus: #f4c47e;
}
```

- Panels 88–96% opaque neutral black; background art should be **atmospheric around edges**, not distracting beneath lists, data, forms or PDF content.
- 1–2px bronze/silver separators, inset highlight, step-like pixel corners or understated square radii (4–8px). Avoid modern round-pill UI throughout.
- Selected nav, tabs, buttons: subtle amber edge and warm local glow; no full-board orange haze. Use semantic status labeling alongside color.
- Deliberate pixelated borders/shadows where attractive, but preserve polished modern application spacing and document legibility.
- Faint dither/grain at frame edges only (never a texture filter applied to user documents).
- The uploaded image with pink blossom trees is **STYLE INSPIRATION ONLY**, not the working dashboard background. Avoid daytime pink theme.

## 4. Typography — use three roles, with readability discipline

- **`Pixelify Sans`** for prominent headings, card titles, main brand mark `REGULENS`, splash/empty state text; start with 28–32px main headings.
- **`Silkscreen`** for very short chips, tiny decorative banner text, navigation overline headings only, at legible sizes (e.g., 12–14px). Do not use Silkscreen for paragraphs or fine print.
- **`IBM Plex Sans`** for everyday forms, finding descriptions, longer policy content, tables, navigation, help text and document-adjacent UI; body 14–16px, comfortable line height.
- **`IBM Plex Mono`** for reference IDs, academic year, timestamps, numerical evidence and audit trails.

Keep font files/licensing within the repository or install reputable `@fontsource` packages. Text in genuine PDF renderings must not be overridden. Pixel font weight and spacing should be visually tested, especially at 1366×768.

Font resources:
- https://fontsource.org/fonts/pixelify-sans/about
- https://fontsource.org/fonts/silkscreen/about
- https://fontsource.org/fonts/ibm-plex-sans/about
- https://fontsource.org/fonts/ibm-plex-mono/about

## 5. Header architecture — visually broad, but preserve workspace

### Main plan

Use `assets/header-panorama.png` as a wide scene, not a full-screen wallpaper. Its source is panoramic **1983×793**, with the visual action concentrated at the top. On **Overview**, initial design target is a *roughly 220–280px visible scene*, adjusted by viewport height. On dense application detail/workbench, start around *150–210px*, with optional user collapse, to preserve room for review tools. These are starting points, not rigid CSS heights. Do not crop out the cat, crescent moon or postbox automatically; audit at actual breakpoints.

Use a responsive `background-position`, `object-position` and a top-to-bottom dark fade so the header joins the workspace background without a hard seam. Header art should not contain fixed-position action buttons; controls are live HTML above/around it.

### Critical duplicate warning

The source `header-panorama.png` was generated with a **baked-in camera/logo/REGULENS text at top-left** and a **baked-in sleeping cat near the window**. `assets/postal-camera-pixel-variant.png` and `assets/sleeping-cat.png` are separate assets **too**.

**Do not display both copies in the same place.** Preferred professional solution: use a brand-free and cat-free region/derived approved header image if available, then position the separate transparent camera + live text and cat. If clean removal is unavailable, treat the original pixels as already present for that breakpoint and add a screen-reader-accessible semantic brand (visually hidden) rather than stacking a duplicate. You may place the separate cat on a different view, but not directly over another cat. If extracting a clean header entails manual source-image editing, report that limitation and use the most coherent nonduplicated design now.

Header landmarks:
- camera emblem and live `REGULENS / INSTITUTIONAL SCRUTINY` typography (unless baked image necessitates single visual instance),
- breadcrumbs/workspace/academic year,
- application search,
- `SYNTHETIC DEMO` clearly labeled (never misleading real regulator endorsement),
- save/connection status as actual app state.

**On short screens, keep the document preview visible without forcing a full page of scrolling to reach the workbench.** Header can collapse after navigation/scroll while preserving key controls.

## 6. Full page background below header

Use `assets/workspace-background.png` as a **low-contrast wallpaper under the workspace shell**. Its center is mostly black, with illustrated margins—ideal for side atmosphere. Not every page needs the same crop: set `background-size: cover; background-position: center center`, with an extra neutral-black fade in the content area. Keep actual panel backgrounds near-black and opaque.

For densely populated screens such as `Applications` detail, `Rulebook`, `Audit trail`, and `Integrations`, prioritize document clarity over art visibility. The background is *ambience*, not content.

## 7. Camera / stamp brand mark

- Keep the **vintage lens in a postal-stamp chassis**; prefer `postal-camera-pixel-variant.png` so the icon belongs to the pixel UI. Compare with original; if pixel variant loses legibility, manually refine the sprite or use the original rather than an ugly blurred logo.
- Pair with live text `REGULENS` in Pixelify Sans and `INSTITUTIONAL SCRUTINY` in Silkscreen/IBM Plex Sans.
- It must work at nav dimensions and as a cropped square favicon. The hero treatment may be more detailed, but nav logo must not overwhelm search/navigation.
- **Avoid duplicate logo** already baked into header artwork (see section 5).

## 8. Per-view practical interaction details

### Overview

- Retain all real KPI values, current counts, attention list, review links and `New application` flow. Use pixel borders and muted amber accents, no icon or illustration in the middle of data tables.
- A small lantern-books sprite may decorate *one* hero corner if no overlap with the `Open scrutiny workbench` call-to-action. No fake metrics.

### Application detail — highest priority

- Keep evidence list compact and legible; do not render it as a fake paper stack. Use neutral dark list rows with clear selection and source labels.
- Center document canvas should show the **actual underlying PDF/image as-is**. A warm pixel frame outside is fine, but **no CSS `filter`, `opacity`, `image-rendering: pixelated`, watermark, postage stamp, sepia or saturation** on actual documents.
- The illustrative mockup includes a stamp on a synthetic document. **Do not inject it on real documents.** Only show a synthetic watermark if supplied by the actual synthetic file or as a clearly separate UI badge outside the evidence pixels.
- Right findings/action cards: preserve real rule references, expired/missing evidence, relevant date comparisons, source links and status; no fake counts or fixed mock data.
- `Run checks`, `Export JSON`, `PDF report`, tabs, per-finding review actions, uploads, zoom controls, overlays, snippets and source anchors must still work.

### Source verification

- Real verification operation/source results, errors, provenance and authorization limits must stay unambiguous. A camera-lens illustration cannot substitute for an actual verifiable source.

### Rulebook and Infrastructure

- Serif or pixel headings can frame content, but citations, provision IDs, tabular regulations, building/facility specs and references remain in regular legible type and never as fake “aged document” textures.

### Audit trail / Benchmark

- Show actual measured data, no fictional progress or chart strokes; preserve searchable/filterable history and real timestamps.

### Search / Settings

- Complete keyboard search, no-results and loading states; dark controls with clear focus. Do not put decorative PNGs behind credentials or toggles.

## 9. Motion and interactivity: pixel ambience, no arcade gimmicks

Use native CSS first; install Motion only if needed and compatible with current framework.

Recommended:
- Menu/button hover: 120–180ms amber highlight, maybe 1–2px pixel-step shift.
- Panel reveal: 180–280ms opacity/short translation.
- Results load: honest UI loading tied to actual async state; *no fake determinate progress*.
- Book/cat illustrations: optional 1–2px gentle bob/breath at slow cadence in true empty states, and **honor `prefers-reduced-motion`**.
- For the green banker lamp, subtle static shadow/glow is enough; do NOT put moving flicker behind forms or evidence.
- Tiny cherry-blossom petal motion only in header at low count and opacity, not over PDF or form fields. Prefer no global particle engine.
- Keyboard focus and accessible hover/touch handling have priority over animation.

## 10. Libraries/resources to consult (do not blindly install all)

| Use | Resource (official) | Recommended approach |
|---|---|---|
| Retro-styled accessible components | https://www.8bitcn.com/docs/components | Best direct style starting point for pixel buttons, dialogs, inputs, cards. Restyle deep black/amber; inspect license/dependencies. |
| Professional UI foundation | https://ui.shadcn.com/docs | Adapt current controls, dialogs, menus, tabs, accessibility. Own the actual source. |
| Small animations | https://motion.dev/docs/react | Add only to selected states, not every list row or decoration. |
| Creative components | https://reactbits.dev/ | Explore tasteful pixel/text/hover components; avoid full-screen reactive shaders in dashboard. |
| Exotic effect references | https://ui.aceternity.com/components | Its Dither Shader / Pixelated Canvas can inspire treatment, but use cautiously and avoid modifying evidence display. |
| Community UI inspiration | https://21st.dev/community/components | Compare layout and motion patterns; never import an entire unrelated landing-page template. |
| Pixel editor | https://pixelorama.org/ | Best free option to refine flattened-sheet cutout alpha edges manually. |
| Sprite editor | https://www.piskelapp.com/ | Fast pixel repairs and exporting sprites, GIF or PNG. |
| Desktop sprite pipeline | https://www.aseprite.com/docs/slices/ | Slice/layer tools when available; original input is flattened, so automatic layer export is insufficient. |
| Sharp CSS pixel scaling | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-rendering | Use `image-rendering: pixelated` on low-resolution **decorative sprites**, never PDF/evidence viewer. |
| Decorative font | https://fontsource.org/fonts/pixelify-sans/about | Brand / primary headings, OFL. |
| Short pixel UI labels | https://fontsource.org/fonts/silkscreen/about | Chips/overlines, OFL. |
| Reading & data font | https://fontsource.org/fonts/ibm-plex-sans/about | Legible dense text, OFL. |
| Technical mono | https://fontsource.org/fonts/ibm-plex-mono/about | IDs/monospace metrics, OFL. |

Avoid the following unless there is a strong existing dependency: whole-site GSAP timelines, auto-playing 3D scene, WebGL canvas running behind document preview, heavy shader backgrounds.

### How to select components

1. Try existing app components and re-theme them first.
2. If controls lack accessibility, adopt compatible shadcn/ui patterns; for pixel presentation consider individual 8bitcn components, not a full migration.
3. Use one consistent design-token system and a few reusable components instead of ten unrelated CSS effect libraries.
4. Audit new code/licenses and run the build after adding a dependency.

## 11. Sprite-sheet extraction — precise technical instructions

We have **already included nine first-pass crops** in `assets/sprites`, but they still need alpha-edge inspection. They are generated from `assets/decorative-objects-sheet.png` (2172 × 724, RGBA, **not** a sprite atlas with metadata).

- **Not a 3×3 grid.** Top row contains **5 independent clusters**, bottom contains **4**. A naive equal 3×3 split will destroy the artwork.
- Crop boundaries and intended names are in `SPRITE_CROP_MANIFEST.json`; recreate the initial files with `tools/split_decorative_sheet.py`. Do not arbitrarily split in nine equal rectangles.
- Inspect each candidate crop against a dark checkerboard. Edges where neighboring foliage/papers overlap can include stray pixels; manually remove using transparency masks. Use small anti-alias exceptions where needed, but preserve pixel-art hard edges.
- When an object extends across a bounding rectangle into its neighbor, refine the **mask**, not just bounding-box cropping. Use polygon mask paths, flood fill/components, or a pixel editor; do not duplicate adjacent papers/books across two cutouts.
- Trim fully transparent padding; preserve meaningful small particles and petals only if truly part of that object's silhouette.
- Export each as separate `RGBA PNG`, verify corner pixels have alpha zero, verify no black box on black/amber background, and inspect at **actual display sizes** (typically 80–220px), not just full-resolution.
- For 16-bit-style graphics at large native resolution, nearest-neighbor **upscaling** can sharpen edges, but inappropriate downscale can produce jaggies; preview `image-rendering: auto` *versus* `pixelated` at the final display size. Don't rely on CSS pixelation as a substitute for preparing good sprites.
- Some sprites may remain imperfect because this source has painted groups overlapping. If they cannot be cleaned economically, use the intact sheet only as a *creative reference* and omit those objects; do not show visibly sliced edges.

**Reproducibility:** `python tools/split_decorative_sheet.py` runs on bundled source PNG and writes initial sprite crops. If you improve masks, update script/manifest accordingly.

## 12. Engineering requirements

- Current framework, API, storage semantics and routes remain unchanged unless a specific improvement is necessary and tested.
- Avoid a full rewrite. Implement a cohesive theme at the app shell + component level.
- Preserve real AI/regulatory tool output and audit logs. Keep the difference between **recommendation**, **preliminary check** and **official review** clear.
- Do not imply AICTE endorsement on synthetic demo material. Preserve `SYNTHETIC DEMO / NO GOVERNMENT ENDORSEMENT` distinctions.
- Keep source-related actions traceable to evidence; never fake missing document, expired dates or confidence, nor guess source verification status.
- Don't install fonts/assets with unclear commercial rights; bundle proper notices when needed.
- For the local environment, respect existing user-selected ports, do not force fixed port numbers or terminate unrelated local apps; print actual chosen endpoints.
- All art decorative (`alt=""` and `aria-hidden`) unless it is content-bearing (e.g., explanatory illustration). Include reduced-motion rules.
- Any element that resembles a button must actually work or be deliberately and clearly disabled.
- Use responsive design: test 1920×1080, 1440×900, 1366×768, 1024px, mobile. Protect usable document/inspection area on laptop screens.

## 13. Execution plan

**Gate A — inventory and baseline:** list all routes, verify current screenshots and functional checks, checkpoint working code, identify the actual repo entry points. Write a small route/feature checklist.

**Gate B — assets:** copy art to public folder, compress hero/environment versions, audit alpha on nine sprites, select camera pixel logo, solve baked-in duplicate camera/cat in header. Make header and page-background layering responsive.

**Gate C — global system:** CSS tokens, typography, black panels, amber controls, sidebar/header, nav/tabs/modals, neutral readable states.

**Gate D — route pass:** Overview, Applications, Review queue, Source verifications, Rulebook, Infrastructure, Benchmark lab, Audit trail, Integrations & settings, dialogs, search, responsive.

**Gate E — decorations:** contextual assets by route/real state; minimize art in data-dense workbench; genuine document untouched.

**Gate F — UX polish:** responsive, hover/focus, reduced motion, modest entrance transitions; no backend-affecting cosmetic code.

**Gate G — verification:** builds/tests + browser-based route audit; screenshot match for desktop and laptop; check real document zoom/overlay, required status warnings, safe source links, forms/search/upload/export; verify no old white/green pages remain and no extra synthetic data was invented.

Do not deploy an unverified mixed release. One release owner should merge and deploy if other Codex chats are editing the same codebase.

## 14. Definition of done

- [ ] Target Pixel Noir identity is apparent within three seconds of opening app.
- [ ] Dark mode is *neutral black* across **every** page, not navy/purple.
- [ ] Camera-lens brand icon is visually coherent with 16/32-bit pixel-art references.
- [ ] Page header and lower background both exist, fit responsively, and don't duplicate a baked logo/cat.
- [ ] Actual text, controls and all links work; no screenshot pretending to be UI.
- [ ] All nine crop outputs exist and any shown in UI have been inspected/cleaned.
- [ ] Stickers are used with contextual restraint, not just scattered for decoration.
- [ ] Doc viewer preserves original pixels, PDF/text fidelity, correct zoom/overlay behavior.
- [ ] Overview/application/detail/review/verification/rulebook/infrastructure/benchmark/audit/settings/search routes all reviewed.
- [ ] Synthetic demo labels and regulatory disclaimers remain visible and truthful.
- [ ] No fabricated findings, metrics, history, source verifications, or progress.
- [ ] High-density UI remains usable at common laptop and mobile sizes.
- [ ] Tests pass (or failures are documented precisely), and release remains deployable.

**End product:** a trustworthy AI-powered institutional scrutiny workstation, art-directed like a warm 1990s pixel-art postal archive after dark, with real regulatory evidence taking precedence over art.

---

### Reply format after implementation

Report: routes reviewed; files changed; asset inventory/cleanups (which nine sprites passed QA, which were omitted); pixel-art font decisions; interactions tested; screenshots at key viewports; build/tests; remaining issues; deployment status and exact actual URL if deployed. **Do not assert success without testing.**
