# REGULENS

Local evidence workbench for **SIH26261: AI-Powered Application Validation, Document Authentication and Regulatory Compliance Verification**.

REGULENS takes fictional institution applications through document ingestion, text/OCR extraction, category-sensitive simulation checks, mock issuer confirmation, human review, rectification and evidence-linked PDF/JSON export. It is preliminary decision support. It never issues AICTE approval/rejection, treats a QR or readable text as authentication, or claims a government connection.

## Latest overnight evidence - 26 October 2026

The four review-flow gaps are repaired and verified. Start with [the overnight handoff](docs/OVERNIGHT_2026-10-26_HANDOFF.md), [all103 question answers](docs/SIH26261_QUESTION_ANSWERS.md), [the17-section evidence pack](docs/SIH26261_PRESENTATION_EVIDENCE_PACK.md) and [the A-K scorecard](docs/SIH26261_BENCHMARK_SCORECARD.md). The new frozen synthetic test reports95/96 readiness versus75/96 original-parser baseline and2190/2684 strict fields versus1858/2684. These are procedural synthetic results, not legal/authenticity accuracy. Seven editable charts, three architecture SVG/Mermaid pairs and real screenshots are under docs/sih_presentation_assets. No newPPT was generated; historical paper/decks remain unchanged.

Original-store app: http://127.0.0.1:50686/#/ (read .runtime/ports.json for current discovery). Refresh an existing tab. Final scope, remaining limits and source/data preservation are recorded in docs/OVERNIGHT_2026-10-26_VERIFICATION.json. The overnight evidence ZIP in Research/2026-10-26_REGULENS_Overnight_Evidence also includes the six preserved editable/exported historical report deliverables.

## Start locally

Use Python 3.12 and Node 22 or newer. The measured environment was Windows, Python 3.12.14, CPU-only. Install once:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
npm.cmd ci --prefix frontend
npm.cmd run build --prefix frontend
.\.venv\Scripts\python.exe scripts/start_dev.py --production
```

The launcher generates the corpus and seeds six cases if needed, chooses a free loopback port, and prints the actual UI/API addresses. Read `.runtime/ports.json` to rediscover them. The build and API share one origin in production mode. For development, omit `--production`; the launcher starts Vite with its allocated port and computed API proxy. Optional `API_PORT` / `FRONTEND_PORT` environment values are respected; an occupied requested port fails without stopping another process. Press Ctrl+C in the launcher to stop owned services. No paid API, model key, cloud account or external issuer is needed after dependency installation.

This machine used Codex's bundled Python 3.12 to create the environment. That embedded runtime lacks ensurepip; `python -m pip --python .venv install -r requirements.lock` from the system Python bootstrapped it. This is an environment-specific fallback, not a requirement on a standard Python installation.

## Pixel Noir interface

The current interface uses the supplied Pixel Noir kit: neutral black panels, amber controls, local pixel headings, readable IBM Plex data text, a responsive archive scene and a persistent Focus mode. Source documents retain their original rendering. All eleven routes share the theme. The implementation, asset decisions, acceptance checklist and screenshots are recorded in [docs/PIXEL_NOIR_IMPLEMENTATION.md](docs/PIXEL_NOIR_IMPLEMENTATION.md).

After starting the app, verify the interface and run the original workflows on an isolated copy of the current store:

```powershell
node scripts/pixel_noir_tests.mjs
.\.venv\Scripts\python.exe scripts/verify_pixel_noir.py
```

The first command reads the running app's actual address from `.runtime/ports.json`. The second starts and stops its own temporary API instance with a copied database and evidence files. Results go to `assets/pixel-noir/`; historical pre-redesign reports remain intact. It requires the same installed Chrome and local loopback access as the existing browser suite.

## Verify

```powershell
.\.venv\Scripts\python.exe scripts/validate_generated_data.py --dataset data/generated
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/clean_room_smoke.py
.\.venv\Scripts\python.exe benchmarks/run.py --suite core --dataset data/generated --split test
node scripts/browser_tests.mjs
```

Browser tests need a running launcher and installed Chrome (default) or Edge (`BROWSER_CHANNEL=msedge`). They use `.runtime/ports.json` and create one synthetic test application per run. The tests save real screenshots and downloaded reports. Python async API tests require local loopback permission; the Windows execution sandbox otherwise blocks event-loop initialization. Tests use scratch files inside `.runtime`.

To generate a new corpus:

```powershell
.\.venv\Scripts\python.exe scripts/generate_benchmark.py --seed 26261 --cases 120 --out data/generated-v2
```

Existing manifests are frozen by default. Reproduction with the same seed/config yields matching manifests and deterministic PDF bytes. The shipped corpus protocol uses 60 development, 20 validation and 40 test applications with disjoint institutions, reference IDs, hashes and template families. No model was trained.

## Walk through the evidence

1. Open `APP-DEMO-018`: missing affidavit, expired NOC, declared intake mismatch and explicit revision indicator. Click a finding's document button to highlight its field. Open the mock history and rule context.
2. Record a reasoned preliminary review, request rectification, open resubmission and upload replacement evidence. Historical runs and inactive originals remain stored. Document intelligence supports audited interpretation corrections.
3. Open source verifications. Run valid, offline, timeout, mismatch or revoked modes. `MATCHED_IN_DEMO_REGISTRY` is distinct from `SOURCE_UNAVAILABLE`. PDF cryptographic verification remains unavailable.
4. Open `APP-DEMO-001` for preliminary completeness and `APP-DEMO-027` for source outage. Export real PDF and JSON reports. Switch to auditor in Settings to check server-enforced read-only behavior.

## Where the proof lives

- `docs/COMPLETION_SCORECARD.md`: acceptance status and remaining work.
- `docs/EXPERIMENTAL_RESULTS.md` and `benchmarks/results/`: measured numbers, predictions, confidence intervals, charts and errors.
- `docs/BROWSER_TEST_RESULTS.json`, `docs/TEST_RESULTS.xml`, `docs/CLEAN_ROOM_RESULT.json`: executed verification.
- `assets/screenshots/`, `assets/contact_sheets/`, `assets/diagrams/`: actual UI and fixture evidence.
- `submissions/`: adaptable SIH storyboard, technical report, scorecard and jury defenses.
- `docs/API_OPENAPI.json` and local `/docs`: executable API schema. The frontend currently consumes JSON directly; generated response types are remaining work.

## Trust and licensing limits

All seeded institutions and issuing records are fictional. Local demo identities intentionally have open role selection; never expose this configuration to real users/data. No real AICTE/DigiLocker adapter or PDF trust-chain validation is connected. Simulation rules are not certified APH interpretations. The government-hosted handbook's Annexure 2, §2.1(i), printed page 81 / PDF page 97 was inspected; other conditions remain simplified demo assumptions.

The official SIH directory returned 403 during this run. Confirm the current problem wording, official deadline, amendments and presentation template with the portal/SPOC before submission. External dataset cards were acquired; external benchmark samples were not acquired or evaluated. Synthetic results do not estimate real regulatory performance or time saved.

Review `docs/THIRD_PARTY_NOTICES.md` before redistribution, especially PyMuPDF's distribution terms. No project-wide open-source license was selected on the user's behalf. The handbook is a government-hosted reference, not an endorsement.

## Container option

```powershell
docker compose config
docker compose up --build
docker compose port regulens 8080
```

Compose chooses a free host port on loopback; 8080 is internal to the container. Configuration was validated. Image build/start were not verified in this session. The container option requires network on first build and is not a production security approval.

## Private repository and current SIH deck

Private source backup: https://github.com/Yoriichi-GOD/REGULENS (authorized GitHub access required). The current editable submission deck is [REGULENS SIH26261 - Team SN](Research/2026-10-26_REGULENS_SIH_Submission/deliverables/REGULENS_SIH26261_Team_SN.pptx). Its original template headings, styling and editable charts are preserved; the repository QR remains a placeholder. See [repository inclusion and verification scope](docs/GITHUB_PRIVATE_REPOSITORY.md). Historical documents that report no Git commit describe their original measurement time.
