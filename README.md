<p align="center">
  <img src="docs/github/brand-banner.svg" width="100%" alt="REGULENS — Evidence first. Human accountable." />
</p>

<p align="center">
  <strong>From submitted documents to evidence-linked officer review.</strong><br />
  SIH26261 · Local prototype · CPU execution · Synthetic demonstration
</p>

<p align="center">
  <a href="docs/REVIEWER_GUIDE.md"><strong>Start here</strong></a> ·
  <a href="Research/2026-10-26_REGULENS_SIH_Submission/deliverables/REGULENS_SIH26261_Team_SN.pptx">Submission deck</a> ·
  <a href="#measured-evidence">Benchmarks</a> ·
  <a href="#run-locally">Run locally</a> ·
  <a href="#reports-and-submission-files">Reports</a>
</p>

REGULENS is a working local evidence workbench for **SIH26261: AI-Powered Application Validation, Document Authentication and Regulatory Compliance Verification**. It brings submitted PDF/PNG/JPEG documents, extracted fields, configured checks, source references and reasoned officer actions into one review flow.

**The prototype supports preliminary scrutiny.** Its rules are simulation interpretations, issuer/history data are fictional, and final decisions stay with human authorities. There is no hosted demo or live government integration.

<p align="center">
  <a href="docs/sih_presentation_assets/screenshots/01_dashboard.png"><img src="docs/sih_presentation_assets/screenshots/01_dashboard.png" width="100%" alt="Actual REGULENS Pixel Noir dashboard with applications, review operations and local evidence status" /></a>
  <br /><sub>Actual application capture with fictional records. Pixel Noir theme; no generated UI mockup.</sub>
</p>

## A review that keeps its evidence

| Collect | Inspect | Act |
| :--- | :--- | :--- |
| Ingest originals, preserve hashes and extract text/OCR fields. | Check required evidence, dates and conflicting values; open the selected source region. | Record officer reasoning, request rectification and export a preliminary PDF/JSON report. |

For **APP-DEMO-018**, the workbench explains why missing evidence comes first, opens a readable document checklist, highlights the expired certificate date and keeps unresolved issuer confirmation visible.

<p align="center">
  <a href="docs/sih_presentation_assets/screenshots/05_evidence_linked_expiry.png"><img src="docs/sih_presentation_assets/screenshots/05_evidence_linked_expiry.png" width="100%" alt="Selected expiry finding beside the original NOC, with the exact validity date highlighted and the next officer action visible" /></a>
  <br /><sub>The selected finding stays associated with its original document and highlighted field.</sub>
</p>

[Three-case walkthrough →](docs/REVIEWER_GUIDE.md) · [Missing-document checklist](docs/sih_presentation_assets/screenshots/04_missing_document_checklist.png) · [Plain-language review](docs/sih_presentation_assets/screenshots/06_plain_language_review.png) · [Source unavailable](docs/sih_presentation_assets/screenshots/07_source_unavailable.png)

## What works today

| Area | Implemented behavior | Boundary |
| :--- | :--- | :--- |
| Document intake | File/page/resource guards, retained originals and SHA256 hashes | Local synthetic demonstration |
| Document intelligence | PDF text, pretrained OCR, heading classes, fields and source regions | Name/programme extraction remains weak |
| Preliminary checks | Required-document, expiry, identity/year/intake and category/date checks | Simulation rules; no certified legal interpretation |
| Source handling | Separate mock match, mismatch and unavailable states | No live issuer, PKI or QR authenticity verification |
| Officer workflow | Case rationale, checklist, review reasons, rectification and retained history | Human authority; demo role selection |
| Reporting | Actual PDF/JSON exports with findings and provenance | Preliminary reports, not approval certificates |

## Measured evidence

**Frozen V2 test: 96 synthetic application packages, 384 document records.** The selected candidate was frozen before final-test predictions. The comparison is against our earlier parser on the same files, with the same pretrained OCR weights.

| Metric | Earlier parser | REGULENS | Population |
| :--- | ---: | ---: | :--- |
| Correct preliminary status | 75/96 · 78.12% | **95/96 · 98.96%** | 96 packages |
| Critical-field exact extraction | 82.20% | **98.90%** | 1,916 expected values |
| All-field exact extraction | 69.23% | **81.59%** | 2,684 expected values |
| Heading-based document classification | 32.55% | **98.96%** | 384 document records |
| Finding-set micro F1 | 0.7553 | **0.9935** | Check/outcome sets per package |

All **52 expected officer-review cases** were routed to review in this test; the earlier parser incorrectly marked four of them complete. One procedurally complete case was unnecessarily escalated by REGULENS.

The corpus uses generated English forms with shared alias/font/renderer families. These results do not establish real-document, legal or competitor accuracy. Institution-name exact extraction remains **25.0%**, programme extraction **51.82%**, and human time savings are unmeasured. Full-page OCR error rates are unchanged.

[Full A–K scorecard](docs/SIH26261_BENCHMARK_SCORECARD.md) · [Original raw results](benchmarks/v2_results/baseline-test/summary.json) · [REGULENS raw results](benchmarks/v2_results/candidate2-test/summary.json) · [Source/dataset freeze](docs/CANDIDATE_V2_FREEZE.json) · [Measured charts](docs/sih_presentation_assets/CAPTIONS.md)

## How it is built

**React + TypeScript → FastAPI → preserved originals → PDF text / RapidOCR ONNX → structured checks → evidence-linked findings → officer review → PDF/JSON + retained audit history.** SQLite holds local records and snapshots; processing runs on CPU.

<details>
<summary><strong>Open the system architecture</strong></summary>

![System architecture: client, API guards, retained files, extraction, simulation checks, source references, officer review and export](docs/sih_presentation_assets/architecture/A_system_architecture.svg)

[Document intelligence diagram](docs/sih_presentation_assets/architecture/B_document_intelligence.svg) · [Decision and review diagram](docs/sih_presentation_assets/architecture/C_regulatory_decision.svg) · [Editable Mermaid sources](docs/sih_presentation_assets/architecture)

</details>

## Reports and submission files

| Artifact | Open or download |
| :--- | :--- |
| **Current SIH submission deck** | [Editable PowerPoint](Research/2026-10-26_REGULENS_SIH_Submission/deliverables/REGULENS_SIH26261_Team_SN.pptx) |
| Current technical evidence | [17-section evidence pack](docs/SIH26261_PRESENTATION_EVIDENCE_PACK.md) · [103 question answers](docs/SIH26261_QUESTION_ANSWERS.md) |
| Research paper · 25 October snapshot | [Word](Research/2026-10-25_REGULENS_Report_Package/deliverables/REGULENS_Research_Paper.docx) · [PDF](Research/2026-10-25_REGULENS_Report_Package/deliverables/REGULENS_Research_Paper.pdf) |
| JP-format deck · 25 October snapshot | [PowerPoint](Research/2026-10-25_REGULENS_Report_Package/deliverables/REGULENS_JP1.pptx) · [PDF](Research/2026-10-25_REGULENS_Report_Package/deliverables/REGULENS_JP1.pdf) |
| Evidence deck · 25 October snapshot | [PowerPoint](Research/2026-10-25_REGULENS_Report_Package/deliverables/REGULENS_Evidence.pptx) · [PDF](Research/2026-10-25_REGULENS_Report_Package/deliverables/REGULENS_Evidence.pdf) |
| Overnight evidence + historical reports | [Download ZIP](Research/2026-10-26_REGULENS_Overnight_Evidence/REGULENS_Overnight_All_Deliverables.zip) · [Package index](Research/2026-10-26_REGULENS_Overnight_Evidence/README.md) |

Historical papers/decks retain their original measurements. Use the current scorecard above for V2 results. The SIH deck keeps the supplied template headings, formatting and editable charts; its repository QR is still a placeholder.

## Run locally

**Requirements:** GitHub access to this private repository, Python 3.12, Node.js 22+ and npm. Windows is the executed environment; fresh-machine and container operation are not established by the existing local checks.

```powershell
git clone https://github.com/Yoriichi-GOD/REGULENS.git
cd REGULENS
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
npm.cmd ci --prefix frontend
npm.cmd run build --prefix frontend
.\.venv\Scripts\python.exe scripts/start_dev.py --production
```

Use the **UI URL printed by the launcher**. It selects a free loopback port, generates/seeds the fictional demo if needed and records discovery in `.runtime/ports.json`. Stop with `Ctrl+C`. First-time dependency installation needs network access; no paid model API, GPU or live issuer credentials are required for the local demonstration.

[Development, verification and troubleshooting →](docs/LOCAL_DEVELOPMENT.md)

## Verification and limits

The pre-push check on **26 October 2026** passed **42 backend tests** and the **TypeScript/Vite production build**. Recorded browser evidence covers source selection, missing-document checklists, review actions, read-only roles and desktop/mobile views. Software tests, browser replays and synthetic benchmark samples have separate scopes.

For a quick regression after setup:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
npm.cmd run build --prefix frontend
```

This is a local prototype with demo identities. Production identity/security, authorized issuer trust, certified rules, genuine-forgery evaluation, real-form generalization and measured reviewer productivity remain open. No comparative competitor study or official endorsement is claimed.

[Known limits](docs/LIMITATIONS.md) · [Full verification](docs/OVERNIGHT_2026-10-26_VERIFICATION.json) · [Third-party notices](docs/THIRD_PARTY_NOTICES.md) · [Repository scope](docs/GITHUB_PRIVATE_REPOSITORY.md)

## Explore the repository

| Path | Purpose |
| :--- | :--- |
| [`frontend/`](frontend) · [`backend/`](backend) | Review interface, API, local storage and processing |
| [`policies/`](policies) · [`integrations/`](integrations) | Simulation packs and disabled real-adapter boundary |
| [`benchmarks/`](benchmarks) · [`data/benchmark_v2_20261026/`](data/benchmark_v2_20261026) | Evaluation, frozen inputs, predictions and errors |
| [`docs/sih_presentation_assets/`](docs/sih_presentation_assets) | Actual app captures, editable diagrams/charts and raw data |
| [`Research/`](Research) | Editable/exported report and submission packages |
| [`scripts/`](scripts) | Launch, generation, replay and packaging tools |

No project-wide open-source licence has been selected. Third-party software, fonts, models and supplied artwork retain their own terms. Historical documents that report no Git commit describe their original measurement time.
