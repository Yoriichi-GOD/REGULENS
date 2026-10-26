"""Generate human-readable delivery documents from the actual latest test run."""
import hashlib,importlib.metadata,json,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def write(path,text):
 p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.strip()+'\n',encoding='utf-8')

def main():
 runs=[(p,json.loads(p.read_text())) for p in sorted((ROOT/'benchmarks/results').glob('*/summary.json'),reverse=True)]
 path,s=next((p,s) for p,s in runs if s['split']=='test');m=s['metrics'];browser=json.loads((ROOT/'docs/BROWSER_TEST_RESULTS.json').read_text());clean=json.loads((ROOT/'docs/CLEAN_ROOM_RESULT.json').read_text())
 metric_table=f'''| Measurement | Actual result | Denominator / scope |
|---|---|---|
| Preliminary status accuracy | {m['status_accuracy']*100:.1f}% | {s['test_cases']} synthetic cases |
| Status macro-F1 | {m['status_macro_f1']:.4f} | 3 readiness classes |
| Finding micro precision / recall / F1 | {m['finding_precision']:.4f} / {m['finding_recall']:.4f} / {m['finding_f1']:.4f} | Unique check:outcome sets per case |
| Field strict exact match | {m['field_exact_match']*100:.2f}% | {m['field_right']} / {m['field_total']} field values |
| Heading-class accuracy | {m['class_accuracy']*100:.2f}% | {s['documents']} documents |
| Structural evidence reference validity | {m['evidence_link_rate']*100:.1f}% | {m['evidence_refs']} references |
| False live-source verification claims | {m['false_live_verified']} | All mock attempts |
| Scan field-value CER / WER | {m['field_value_cer_on_scans']:.4f} / {m['field_value_wer_on_scans']:.4f} | {s['ocr_documents']} raster inputs, includes unreadable scans |
| Document extraction median / p95 | {s['latency']['median_ms']:.2f} / {s['latency']['p95_ms']:.2f} ms | {s['latency']['n']} mixed digital/scan timings |
| Human time saved | Not measured | No human study |
'''
 comparison='| Pipeline | Correct cases | Finding F1 | Status 95% Wilson interval |\n|---|---|---|---|\n'+'\n'.join(f"| {c['name']} | {c['correct_cases']}/{s['test_cases']} | {c['finding_f1']:.4f} | [{c['status_wilson_95'][0]:.4f}, {c['status_wilson_95'][1]:.4f}] |" for c in s['comparisons'])
 evidence=f'''Run `{s['run_id']}`. Dataset SHA-256 `{s['dataset_hash']}`. Source manifest SHA-256 `{s['source_manifest_sha256']}`. The run directory includes exact per-file source hashes, configuration, environment, predictions and failure rows. Runtime: {s['environment']['platform']}, Python {s['environment']['python']}, {s['environment']['logical_cores']} logical CPU cores, {s['environment']['ram_gib']} GiB RAM. No GPU or paid model API used.

The original heldout result was inspected before the deterministic OCR-label whitespace fix. A validation-set inspection reproduced the same problem. No oracle or test manifest was changed, but the final test is a repeat evaluation and cannot support pristine unseen model-selection claims. Earlier runs are retained. Character/word error counts are derived from extracted field values, not full-page transcription. Latencies mix digital and scan inputs, use a shared in-process OCR engine and include cold initialization; p95 is dominated by digital inputs. They are not uncached HTTP upload or human-review latency.

{s['limitations']}'''
 write('docs/EXPERIMENTAL_RESULTS.md','# Actual experimental results\n\n'+metric_table+'\n\n'+comparison+'\n\n'+evidence+'''\n\n## Failure analysis

Deliberately unreadable affidavits cause missed fields and UNKNOWN classification. Some legible scan text concatenates words in names/programmes, so strict exact match remains lower than critical-field coverage. These are stored in failures.csv and error_gallery/index.html. There is no full-page OCR benchmark, learned tamper model, calibrated AUROC/PR-AUC, public-dataset score or human workload study. Structural source pointers are checked for document/page/box existence, not legal sufficiency. Perfect procedural readiness scores do not validate the policy interpretation.
''')
 scorecard='''# Completion scorecard

Scope: working offline prototype in this Windows workspace, not full production implementation.

| Gate | Status | Executed evidence | Remaining limitation |
|---|---|---|---|
| A - Scope | PARTIAL | PS_TRACEABILITY.md, real app/API surfaces | Official SIH directory returned 403; full official text/deadline needs SPOC confirmation |
| B - Dataset provenance | PARTIAL | 120 cases / 474 document records; deterministic generation and zero split overlap | External cards only; no FUNSD/SROIE evaluation or human-reviewed gold set |
| C - End-to-end vertical slice | PASS | Real PDF/PNG/JPEG, two categories, mock issuer, review/correction/resubmit, exported PDF/JSON | Synchronous prototype; advanced features tracked separately |
| D - Trust boundaries | PASS | Negative issuer/auth/approval tests, distinct status axes, MOCK labels | PDF signature validation and real issuers unavailable and disclosed |
| E - UI quality | PARTIAL | 12 Playwright checks, functional navigation, source box, desktop/mobile screenshots | No full WCAG AA audit, PDF text layer or compare/rotate |
| F - Synthetic evaluation | PASS | Real test split, baseline + 2 ablations, metrics/charts/errors/environment/source hashes | Narrow procedural corpus; heldout exposure disclosed, no real-world inference |
| G - Security | PARTIAL | Backend RBAC/tenant tests, safe file checks, active/encrypted/oversized denial, append-only audit | Production identity, parser memory sandbox, encryption, retention and independent audit incomplete |
| H - Local reproduction | PASS | Installed dependencies, build, fresh-store smoke, real OCR, port-collision check | Fresh OS and container image start not tested |
| I - Submission evidence | PARTIAL | Storyboard, technical report, diagrams, actual screenshots, scorecard and sample report | Official deck template/team info and actual video not supplied or confirmed |

See LIMITATIONS.md for the prioritized next work. PASS describes the stated local gate only.
'''
 write('docs/COMPLETION_SCORECARD.md',scorecard)
 write('submissions/BENCHMARK_SCORECARD.md','# Measured synthetic scorecard\n\n'+metric_table+'\n\n'+comparison+'\n\n'+evidence)
 write('submissions/TECHNICAL_REPORT.md',f'''# REGULENS technical report

SIH26261 / AICTE / preliminary institution-application scrutiny. Prepared 25 October 2026.

The prototype addresses evidence scattered across institutional submissions and source records. It extracts fields from actual files, selects a category-sensitive simulation checklist, compares prior mock approvals, records explicitly mocked issuing responses, routes uncertainty to an officer and exports a traceable report. Final approval/inspection remain external.

The implementation uses React/TypeScript, FastAPI, SQLite, immutable hash-addressed originals, PyMuPDF and CPU RapidOCR. Every finding points to an application, document/field, source response or institution record and an exact simulation rule snapshot. A two-category dataset contains 120 applications and 474 document records, with six template families and entity/template-disjoint partitions. Oracles are procedural, not reviewed law.

{metric_table}

{comparison}

{evidence}

Backend regression results are in TEST_RESULTS.xml. Browser acceptance ran {len(browser['checks'])} checks and reported {browser['status']}. A fresh SQLite store reproduced six cases, actual scan OCR, three expected readiness states and a PDF export. A deliberately occupied loopback socket remained open while allocation rejected its port.

Policy research captured the government-hosted handbook and inspected Annexure 2 §2.1(i), printed page 81 / PDF page 97. The executable pack is labeled DEMO_INTERPRETATIONS. Other documentary conditions are simplified scenarios, not certified universal requirements. The official SIH directory was unavailable to automation (403); the secondary reproduction supports project alignment but not an official deadline claim.

No real AICTE or issuer system is connected. No PDF signature chain is validated. HMAC verifies integrity of local mock response payloads only. No trained forgery model, measured human time saving or real infrastructure compliance is asserted. External datasets were researched at metadata level and not evaluated. Production deployment requires authorization, policy review, real gold labels, identity/security controls, retention and officer trials.

The closure objective was a usable, reproducible local evidence loop. The next investment should target scan robustness and real label/rule review before adding models or cloud services.
''')
 write('docs/CASE_STUDIES.md','''# Reproducible demo cases

APP-DEMO-001: consistent EoA evidence with fictional source references. Expected and seeded result: PRELIMINARY_COMPLETE, zero findings. The UI explicitly states that this does not grant approval. Run /validate to reproduce.

APP-DEMO-018: three active documents and four current findings: missing affidavit (application pointer), expired NOC (valid_through source box), declared intake 180 vs mock prior 120 (application + PDF + historical record), and a correction-pending certificate phrase (source box). Expected INCOMPLETE because the simulation checklist lacks required evidence. Source matching remains independent. Screenshot: assets/screenshots/03-workbench-expiry.png.

APP-DEMO-027: four documents with offline mock issuer. Expected and seeded result: REQUIRES_REVIEW with four SOURCE_UNAVAILABLE findings, not counterfeit or verified. Browser acceptance retries a separate case through outage/valid modes and records the source attempts.

APP-DEMO-032: proposed increase has a different checklist and inspection referral. A proposed intake increase is contextual follow-up, not misconduct. Submitted floor plan cannot establish actual facilities. Screenshot: assets/screenshots/06-infrastructure.png.

APP-DEMO-046: one affidavit is a real PNG scan. Actual RapidOCR output and coordinates can be inspected through Document intelligence. Original files remain unchanged when an officer records an interpretation correction.

The browser acceptance test creates an additional synthetic application to demonstrate upload/rectification and retains it as audit evidence. Overview totals therefore derive from the current database rather than assuming six forever. Fresh-store seed always starts with six.
''')
 notices=[]
 for name in ['pymupdf','rapidocr_onnxruntime','onnxruntime','opencv-python','reportlab','pillow','fastapi','matplotlib','cryptography']:
  distribution=importlib.metadata.distribution(name);meta=distribution.metadata
  notices.append({'name':name,'version':distribution.version,'license_metadata':meta.get('License-Expression') or meta.get('License'),'project_urls':meta.get_all('Project-URL') or [],'model_files':[{'file':str(f),'sha256':hashlib.sha256(distribution.locate_file(f).read_bytes()).hexdigest()} for f in distribution.files or [] if str(f).endswith('.onnx')]})
 write('docs/THIRD_PARTY_METADATA.json',json.dumps(notices,indent=2))
 write('docs/THIRD_PARTY_NOTICES.md','''# Distribution review notes

No project-wide license was selected or changed on the user's behalf. Original code remains subject to the owner's licensing decision. Third-party packages and model weights retain their own terms. Exact installed package versions, declared license metadata, project references and ONNX model hashes are in THIRD_PARTY_METADATA.json. Metadata is an inventory, not a legal compatibility opinion.

Review PyMuPDF's AGPL/commercial terms before distributing or hosting a derivative application. RapidOCR and its bundled models, ONNX Runtime, OpenCV, ReportLab, Pillow, FastAPI, Matplotlib and cryptography require their respective notices and terms. React, Vite, Lucide and transitive browser packages are in frontend/package-lock.json. The web UI requests DM Sans/IBM Plex Mono from Google Fonts when online and has local system fallbacks; no remote font is required for core functionality. Remove the font import for strictly disconnected installations if desired.

The APH PDF is a government-hosted reference with a recorded hash; this project does not claim its authorship or endorsement. No external benchmark images are included. Publisher dataset cards were inspected; no automatic terms acceptance or unrestricted dataset redistribution is asserted.
''')
 # Supplemental images in the actual extraction error gallery.
 from PIL import Image
 import pymupdf as fitz
 import io,html
 gallery=path.parent/'error_gallery';entries=[]
 docs={d['id']:d for d in [json.loads(x) for x in (ROOT/'data/generated/documents.jsonl').read_text().splitlines()]}
 for id in sorted({e['document_id'] for e in s['field_errors']}):
  d=docs[id];source=ROOT/'data/generated'/d['path']
  if source.suffix=='.pdf':
   with fitz.open(source) as pdf:pix=pdf[-1].get_pixmap(matrix=fitz.Matrix(.7,.7));im=Image.open(io.BytesIO(pix.tobytes('png')))
  else:im=Image.open(source)
  im.thumbnail((550,800));im.convert('RGB').save(gallery/(id+'.jpg'))
  es=[e for e in s['field_errors'] if e['document_id']==id]
  entries.append('<article><h2>'+html.escape(id)+'</h2><img style="max-width:100%" src="'+id+'.jpg"><pre>'+html.escape(json.dumps(es,indent=2))+'</pre></article>')
 (gallery/'index.html').write_text('<!doctype html><html><meta charset="utf-8"><title>Actual synthetic extraction failures</title><style>body{max-width:1100px;margin:50px auto;font:16px system-ui;color:#2b4835}article{padding:30px;border-bottom:1px solid #ccc}pre{white-space:pre-wrap;background:#f1f5ed;padding:20px}</style><h1>Actual synthetic extraction failures</h1><p>'+html.escape(s['limitations'])+'</p>'+''.join(entries),encoding='utf-8')
 print('Final evidence documents generated from',s['run_id'])

if __name__=='__main__':main()
