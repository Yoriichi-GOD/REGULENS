# Reproduce the REGULENS overnight evidence

Canonical project: `C:/Users/nrgen/.codex/scratch/Regulens`. All commands below run from that folder in PowerShell. Python3.12, the pinned `requirements.lock`, Node/frontend lock and installed Chrome are the executed environment. No paid credentials, external model API or live issuer is used. Do not introduce real institutional records into this local demo.

## Frozen populations and source

- V1 corpus: `data/generated`;120 packages/474 document records. Its exposed test and old reports remain historical.
- V2 corpus: `data/benchmark_v2_20261026`;240 packages/960 records/950 unique document hashes. Development/validation/test:96/48/96 packages,384/192/384 documents. Ten split-disjoint parameterized templateIDs. Label aliases repeat modulo4 and font/renderer families are shared; this does not establish independent template-family generalization.
- V2 manifest SHA256: `a0cb68d246f4f0aec07f03fb4ebe1def489337f6bad306421293dc75ef3ef7f4`.
- Baseline: `.runtime/overnight-20261026/baseline-source` and `BASELINE_SHA256.json`.
- Selected candidate: `.runtime/overnight-20261026/candidate2-frozen-source` and `docs/CANDIDATE_V2_FREEZE.json`.
- Commit: **NOT AVAILABLE**, because the source folder has no Git repository. Source hashes substitute for a commit identifier, not for full dependency reproducibility.
- No REGULENS training occurred. The split named `train` is development. No changes to OCR weights, packaged thresholds, simulation predicates or test labels followed final-test exposure.

## Actual evaluation commands

These exact output folders are already frozen; reruns must use new output names. Never delete or overwrite an old result folder to rerun.

```powershell
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split train --engine baseline --source-root .runtime/overnight-20261026/baseline-source --out benchmarks/v2_results/baseline-development
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split train --engine candidate --source-root . --out benchmarks/v2_results/candidate-development
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split train --engine candidate --source-root . --out benchmarks/v2_results/candidate2-development
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split validation --engine baseline --source-root .runtime/overnight-20261026/baseline-source --out benchmarks/v2_results/baseline-validation
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split validation --engine candidate --source-root . --out benchmarks/v2_results/candidate2-validation
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split test --engine baseline --source-root .runtime/overnight-20261026/baseline-source --out benchmarks/v2_results/baseline-test
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split test --engine candidate --source-root . --out benchmarks/v2_results/candidate2-test
```

Candidate1 was an earlier parser revision and is retained as predictions; the current candidate command does not reproduce that superseded source. Candidate2 freeze hashes identify the selected source. Dataset frozen before tuning; candidate selected using development+validation; final test then opened once per engine. Scenario design was known to the author. Timing is nondeterministic and runs share a desktop; no isolated-speedup claim.

Each result folder contains `document_predictions.jsonl`, `application_predictions.jsonl`, `source_attempts.jsonl`, `document_metrics.csv`, `summary.json` and an isolated synthetic store. Stores contain temporary benchmark IDs/audit timestamps and are not the user's store. The public evidence ZIP excludes temporary DBs/sessions; retained project folders contain them for internal reproduction.

## Metric definitions

- Readiness: exact three-class procedural outcome, per-class and micro/macro metrics. PRELIMINARY_COMPLETE does not mean approval.
- Field exact: normalized value equality with significant spaces retained. Wrong nonempty value counts FP+FN, absent valueFN, unsupported extraFP. Critical set is institutionID, academic year, approved intake, validity date and reference.
- CER/WER: edit distance divided by reference character/word count. Full-page metric folds case and whitespace, retaining punctuation. Field-value and full-page populations differ. Lower error is better.
- Document class: five true classes; UNKNOWN is abstention, counted as a false negative for the true class.
- Findings: check/outcome sets per package, collapsing repeated same-outcome findings; binary tasks are presence per package. These are not per-pixel forgery results.
- Rule selection: independent category/date procedural oracle. All executable rules remain simulation interpretations; officially approved applicability count0.
- Source: MOCK only. Match covers reported compared fields, never complete authenticity. Unavailable sources remain unresolved. Response-construction timing precedes HMAC generation and is not an issuer network round trip.
- Evidence-link rate: valid IDs/page/box geometry or application/record/attempt existence. It is structural validity, not legal sufficiency or a full semantic localization benchmark. Real highlighted-source replay verifies the selected demo example separately.
- p95: nearest-rank empirical percentile; small HTTP sample has wide uncertainty. RSS sampled process-tree memory is not a guaranteed maximum allocation.

## Runtime and independent checks

```powershell
.venv\Scripts\python.exe benchmarks/http_performance_v2.py
.venv\Scripts\python.exe scripts/audit_source_semantics_v2.py
.venv\Scripts\python.exe -m pytest backend/tests -q
npm.cmd run build --prefix frontend
node.exe scripts/review_flow_tests.mjs
node.exe scripts/overnight_pixel_regression.mjs
node.exe scripts/capture_audit_evidence.mjs
.venv\Scripts\python.exe scripts/build_benchmark_assets_v2.py
.venv\Scripts\python.exe scripts/finalize_audit_documents.py
```

HTTP timing refuses to overwrite `http-candidate-r1`. It starts/stops only its own loopback server/store. Six packages:3 digital+3 clean-scan,4 real uploads each, then validation and actual PDF export. Parser subprocess is fresh per upload; repeated HTTP requests do not imply warm OCR workers. Cached-extraction package timings in challenge_v2 exclude OCR. No human timing was measured.

Browser scripts read `.runtime/overnight-20261026/ports.json` and use an isolated synthetic store. Start `scripts/overnight_server.py` only if that owned server is not already alive; it allocates a free port. The original user runtime discovery is `.runtime/ports.json`; do not point mutating workflow tests at user records. Existing12-workflow suite accepts `REGULENS_RUNTIME_FILE` and `REGULENS_SCREENSHOT_DIR` environment paths. No script may terminate an unrelated process to reclaim a port.

SVGs contain editable native text; adjacent Mermaid is the editable diagram source. Charts use actual final-test raw JSON. Screenshot manifest records actual URLs/actions/viewport and synthetic-store scope. The preliminary report PDF is a real API export; its pagePNG is a labelled rendering of that export, not a fabricated app screen. No new PowerPoint was generated.

## What this does not reproduce or establish

No real-form accuracy, legally certified rules, genuine forgery discrimination, real issuer confirmation, digital-signature/QR trust, actual infrastructure dimensions, production security/scalability, minimum hardware, Docker operation, independent reviewer comprehension, measured time saving or external novelty. The official SIH directory remained inaccessible403; supplied identity and deadline require primary portal/SPOC confirmation. Historical paper/decks are preserved rather than silently updated with newer evidence.
