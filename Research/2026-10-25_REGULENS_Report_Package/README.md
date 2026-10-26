# REGULENS private report package

Author: Saishreek Singh. Date: 25 October 2026. Affiliation and additional authors are intentionally unfilled.

The `deliverables` folder contains six files:

- Research paper: editable Word and matching four-page PDF.
- JP1: editable eight-slide PowerPoint and matching PDF, following the supplied Jaypee order, white layout, serif headings, purple oval identity and blue footer. Key benchmark charts appear on slides 4 and 5.
- Evidence deck: editable fifteen-slide PowerPoint and matching PDF, with cohort composition, denominators, ablations, field errors, scan weaknesses, latency, trust boundaries, software evidence and usability gaps.

The paper follows the supplied article's Letter page size, two columns, Times-style 10-point body, 24-point full-width title, author line, bold abstract/index terms, Roman sections, lettered subsections, numbered figures/tables and references. Its four-page length reflects the concise REGULENS content. The source paper's arXiv banner, author credentials and publication metadata do not apply. Reference PDFs remain unchanged in `references`.

Open DOCX in Microsoft Word and PPTX in PowerPoint. The slide text, tables, diagrams and all sixteen charts are native objects. Each chart includes an embedded editable Excel workbook. Text and tables in the paper are editable; its four scientific plots are normal embedded figure images. Full-precision plot data and the figure sources are retained under `build` for regeneration.

All claims use frozen local evidence. This is a private status report, not a publication submission. The strongest aggregate score is 40/40 synthetic readiness labels. The important weakness is 24/42 exact raster field values on only six generated scans. The repeated exposed test, simulated rule applicability, fictional issuer, absent real-document validation and unmeasured human benefit are explicit.

Trace claims through `evidence/EVIDENCE_MAP.md`, original paths through `evidence/SOURCE_INDEX.csv`, and hashes through `evidence/EVIDENCE_SHA256.json` and `SHA256.json`. `VERIFICATION.json` records the final artifact checks.

Verification used Microsoft Word and PowerPoint 16 PDF exports and inspection of all 27 final pages/slides. Native chart titles and values were edited, saved, and reopened successfully in disposable copies of both decks. The original final PPTX files remained unchanged. Package, geometry and chart/workbook checks also passed. One conservative table-overflow estimate on evidence slide 4 was resolved by actual PowerPoint geometry and the rendered export: table bottom 490.5 points, footer starts at 495 points.

The bundled LibreOffice-based Word renderer could not run because LibreOffice is absent. Native Microsoft Word rendering provided the final PDF and page images. The artifact renderer's PDF font embedding path was unavailable for Calibri, so the decks also use native PowerPoint PDF exports. The JP1 reference-font inspector treated the PDF subset label `Cambria,Bold` as a separate family; actual reference fonts were checked manually and preserved as Cambria, Times New Roman and Calibri.

Original source files, software reports and benchmark results were preserved. No benchmark, training, deployment, publication or live source verification was performed for this package.
