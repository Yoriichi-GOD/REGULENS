# Local development and verification

[Back to the repository](../README.md) · [Reviewer guide](REVIEWER_GUIDE.md) · [Repository inclusion scope](GITHUB_PRIVATE_REPOSITORY.md)

The measured environment is Windows with Python 3.12.14 and local CPU execution. Use Python 3.12, Node.js 22+ and npm. Cloning requires an authorized GitHub account. Fresh-machine installation and Docker startup have not been verified; these commands describe the supplied local workflow.

## Install and start

```powershell
git clone https://github.com/Yoriichi-GOD/REGULENS.git
cd REGULENS
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
npm.cmd ci --prefix frontend
npm.cmd run build --prefix frontend
.\.venv\Scripts\python.exe scripts/start_dev.py --production
```

Choose an installed Python 3.12 interpreter when creating the environment. Installation needs network access; the demo needs no paid model key, GPU, cloud account or live issuer.

The launcher seeds fictional cases and generates the V1 corpus if absent, preserving existing application IDs. It starts its own services, selects free loopback ports, prints the UI/API addresses and records `.runtime/ports.json`. Production mode serves the built frontend and API together. Stop with `Ctrl+C`; only the launcher's own children are terminated.

For frontend development after dependency installation:

```powershell
.\.venv\Scripts\python.exe scripts/start_dev.py
```

This starts Vite and computes the API proxy. Optional `API_PORT` / `FRONTEND_PORT` values request specific ports; an occupied requested port fails without stopping unrelated programs. No `.env` file is required; `.env.example` documents the optional values.

## Keep demo data separate

The default store is `.runtime/store`, with SQLite records and original blobs. Do not use real institutional data. Demo role selection is not production authentication.

On a fresh verification checkout, choose a separate store before launching:

```powershell
$env:REGULENS_DATA = Join-Path (Get-Location) '.runtime/reviewer-store'
.\.venv\Scripts\python.exe scripts/start_dev.py --production
```

Use a new path for clean seeded behavior. Never reset a store containing work you need. The environment value above applies to the current PowerShell session.

## Quick regression

```powershell
.\.venv\Scripts\python.exe -m pytest -q
npm.cmd run build --prefix frontend
```

`pytest.ini` selects `backend/tests` and uses `.runtime/pytest` as scratch. The 26 October pre-push run passed 42 tests and the TypeScript/Vite build. These checks do not establish production security or real-document accuracy.

Full browser/workflow tools live in `scripts/`. They require installed Chrome (or supported Edge configuration), a running app and the intended runtime discovery file. Some create cases or rewrite screenshot/report outputs. Use an isolated store/verification checkout and preserve existing evidence. The [historical reproduction guide](sih_presentation_assets/REPRODUCE.md) records the executed paths and commands. The clean-room smoke script also writes OpenAPI and smoke-result documents; do not overwrite historical evidence casually.

## Reproduce benchmarks carefully

The frozen V2 corpus is committed at `data/benchmark_v2_20261026`, alongside retained original/candidate predictions and errors under `benchmarks/v2_results`. V1 generated data and local stores are ignored; startup regenerates the V1 demo if needed.

The [source freeze](CANDIDATE_V2_FREEZE.json) identifies the selected candidate. [Recorded reproduction commands](sih_presentation_assets/REPRODUCE.md) describe the original workstation. Historical "no Git repository" statements refer to measurement time.

Baseline/candidate source snapshots are in the [overnight evidence ZIP](../Research/2026-10-26_REGULENS_Overnight_Evidence/REGULENS_Overnight_All_Deliverables.zip), below `REGULENS_Overnight_2026-10-26/.runtime/overnight-20261026/`. An ordinary clone does not restore these ignored snapshots. Extract separately for historical replay; never run an original-baseline command against current source.

Frozen output folders must not be overwritten; use new names for reruns. This documentation update performs no new experiments or parser tuning.

## Troubleshooting

| Symptom | Check |
| :--- | :--- |
| UI URL differs from an old note | Read the launcher's printed URL or `.runtime/ports.json`; ports are dynamic. |
| Frontend build missing | Run `npm.cmd ci --prefix frontend`, then `npm.cmd run build --prefix frontend`. |
| Requested port occupied | Unset/change the requested port; leave unrelated processes running. |
| Virtual-environment activation blocked | Invoke `.venv\Scripts\python.exe` directly; activation is unnecessary. |
| Case differs from a screenshot | The selected store retains prior work; choose a new isolated store for seeded behavior. |
| Dependency/OCR installation differs | Check Python and lockfile versions plus [third-party metadata](THIRD_PARTY_METADATA.json). Existing-environment success is not a fresh-OS result. |

The original Codex-bundled Python lacks `ensurepip`; using a system Python's `python -m pip --python .venv install -r requirements.lock` was an environment-specific fallback. A standard Python installation should use the ordinary venv commands above.

## Container configuration

`Dockerfile` and `compose.yaml` remain supplied. Compose configuration was checked historically; image build/start were not verified. This is not a production deployment/security approval. Review [third-party notices](THIRD_PARTY_NOTICES.md) and [known limits](LIMITATIONS.md) before distribution or hosting.
