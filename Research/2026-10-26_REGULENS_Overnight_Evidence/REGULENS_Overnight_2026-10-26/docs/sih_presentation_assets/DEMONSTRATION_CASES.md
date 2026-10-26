# Three reproducible REGULENS demonstrations

Actual isolated-store captures and API exports,26 October2026. These are fictional software demonstrations, not independently adjudicated legal outcomes. Each screenshot now waits for the expected case heading and source documentID, preventing stale SPA frames.

## APP-DEMO-001

| Required fact | Actual evidence |
| --- | --- |
|1 Input application | Aranya Institute of Technology 000;EOA_SELF_DISCLOSURE;AY2026-27;version1;reference2026-10-25 |
|2 Input documents | 4 active of4 retained records: EOA_LETTER (`doc_63d8249e3efa4e41`), AFFIDAVIT (`doc_fe7fb6b4e9854b30`), NOC (`doc_005b2b8745264ddb`), ACCREDITATION_CERTIFICATE (`doc_a5b46a738c774177`) |
|3 Ground-truth status | PRELIMINARY_COMPLETE under the explicit seeded procedural scenario; no real legal gold label |
|4 Actual system output | PRELIMINARY_COMPLETE;0 current findings |
|5 Detected findings | None under selected simulation rules |
|6 Evidence links | 0 actual references; complete IDs/page/boxes/records/attempts are in adjacent case JSON. Select the finding source in the running app. |
|7 Rule references | Applied rule IDs retained in current_run/runs;APH_DEMO_V1,DEMO_INTERPRETATIONS |
|8 Verification status | {"MATCHED_IN_DEMO_REGISTRY": 4};MOCK only;PDF cryptographic statusNOT_VERIFIED |
|9 Preliminary recommendation | No outstanding configured findings; human authority still required |
|10 Reviewer sees | No outstanding simulation findings, checklist, readable originals and no-approval disclaimer |
|11 Remaining uncertainty | Official applicability, genuine authenticity, real source connection and actual facilities are not established; human-review efficiency is unmeasured |

### Original source records

| Type | Original filename | SHA256 | Active |
| --- | --- | --- | --- |
| EOA_LETTER | syn_case_00000_EOA_LETTER.pdf | `ca357051678b9ae049351f7926a33463adb73f7402241b81597f254e3930b47e` | True |
| AFFIDAVIT | syn_case_00000_AFFIDAVIT.pdf | `8b14adc2bad3451ce20519b90e68d21e1a6da353e5239d087942849861969bef` | True |
| NOC | syn_case_00000_NOC.pdf | `94c90b61bbaf5b5b9d939f2dabe7dace239e0457d9a15332121157c46ed2b598` | True |
| ACCREDITATION_CERTIFICATE | syn_case_00000_ACCREDITATION_CERTIFICATE.pdf | `b740b877afe5e1c42298d684d7b7ba4dc56160898fcbacfebbb3c83c810b85fe` | True |

### Reproduce and inspect

Open the active loopback URL from `.runtime/ports.json`, then `/#/applications/APP-DEMO-001`. The packaged views were captured on an isolated store at the URL in CAPTURE_MANIFEST. Current original-store runtime was independently verified at50686. Do not run mutating test workflows on the user store.

- `screenshots/02_complete_case.png`: Open /#/applications/APP-DEMO-001.

Actual API snapshot: `screenshots/APP-DEMO-001-actual.json`. No review disposition/rectification was saved for screenshot capture.

## APP-DEMO-018

| Required fact | Actual evidence |
| --- | --- |
|1 Input application | Northstar Institute of Technology 003;EOA_SELF_DISCLOSURE;AY2026-27;version1;reference2026-10-25 |
|2 Input documents | 3 active of4 retained records: EOA_LETTER (`doc_0f2c9edbe08745c6`), NOC (`doc_609ed595247148ee`), ACCREDITATION_CERTIFICATE (`doc_1d0f0193be7e461a`) |
|3 Ground-truth status | INCOMPLETE under the explicit seeded procedural scenario; no real legal gold label |
|4 Actual system output | INCOMPLETE;4 current findings |
|5 Detected findings | required_document:MISSING_DOCUMENT; expiry:EXPIRED; intake:MISMATCH_DETECTED; integrity:POTENTIAL_ANOMALY |
|6 Evidence links | 7 actual references; complete IDs/page/boxes/records/attempts are in adjacent case JSON. Select the finding source in the running app. |
|7 Rule references | DEMO_AFFIDAVIT, DEMO_INTAKE, DEMO_INTEGRITY, DEMO_VALIDITY;APH_DEMO_V1,DEMO_INTERPRETATIONS |
|8 Verification status | {"MATCHED_IN_DEMO_REGISTRY": 3};MOCK only;PDF cryptographic statusNOT_VERIFIED |
|9 Preliminary recommendation | Request/inspect missing evidence, then rerun after correction |
|10 Reviewer sees | Priority rationale, missing checklist, selected source association, uncertainty and plain-language actions |
|11 Remaining uncertainty | Official applicability, genuine authenticity, real source connection and actual facilities are not established; human-review efficiency is unmeasured |

### Original source records

| Type | Original filename | SHA256 | Active |
| --- | --- | --- | --- |
| EOA_LETTER | syn_case_00003_EOA_LETTER.pdf | `dbe28ffb3cb83d6993b53494f3e4c3284d22567cc0840144aa25eb748fc1309c` | True |
| NOC | syn_case_00003_NOC.pdf | `24044765f3f9c94811efe3074a2a5d13baa3854420934b6c0e160216febbe08e` | True |
| ACCREDITATION_CERTIFICATE | syn_case_00003_ACCREDITATION_CERTIFICATE.pdf | `f979109ae04faa62c952d192d7e8a43f6c5963c0abb34fd2a081af623c35f19c` | False |
| ACCREDITATION_CERTIFICATE | revision-certificate.pdf | `ca3bcc73c28902f909b04d9cf848ddce25ee95569921c91a0c37dd68ac03388e` | True |

### Reproduce and inspect

Open the active loopback URL from `.runtime/ports.json`, then `/#/applications/APP-DEMO-018`. The packaged views were captured on an isolated store at the URL in CAPTURE_MANIFEST. Current original-store runtime was independently verified at50686. Do not run mutating test workflows on the user store.

- `screenshots/03_case_summary.png`: Open /#/applications/APP-DEMO-018.
- `screenshots/04_missing_document_checklist.png`: APP-DEMO-018: missing-affidavit finding > Application record.
- `screenshots/05_evidence_linked_expiry.png`: APP-DEMO-018: expiry finding > Document p.1.
- `screenshots/06_plain_language_review.png`: APP-DEMO-018: missing-affidavit finding > Review.

Actual API snapshot: `screenshots/APP-DEMO-018-actual.json`. No review disposition/rectification was saved for screenshot capture.

## APP-DEMO-027

| Required fact | Actual evidence |
| --- | --- |
|1 Input application | Aranya Institute of Technology 015;EOA_SELF_DISCLOSURE;AY2026-27;version1;reference2026-10-25 |
|2 Input documents | 4 active of4 retained records: EOA_LETTER (`doc_1d75bdd22f5e494c`), AFFIDAVIT (`doc_634ee4e7a9f543e6`), NOC (`doc_bd6e237462ea4581`), ACCREDITATION_CERTIFICATE (`doc_56cf154300884055`) |
|3 Ground-truth status | REQUIRES_REVIEW under the explicit seeded procedural scenario; no real legal gold label |
|4 Actual system output | REQUIRES_REVIEW;4 current findings |
|5 Detected findings | issuer:SOURCE_UNAVAILABLE; issuer:SOURCE_UNAVAILABLE; issuer:SOURCE_UNAVAILABLE; issuer:SOURCE_UNAVAILABLE |
|6 Evidence links | 8 actual references; complete IDs/page/boxes/records/attempts are in adjacent case JSON. Select the finding source in the running app. |
|7 Rule references | DEMO_ISSUER;APH_DEMO_V1,DEMO_INTERPRETATIONS |
|8 Verification status | {"SOURCE_UNAVAILABLE": 4};MOCK only;PDF cryptographic statusNOT_VERIFIED |
|9 Preliminary recommendation | Obtain issuer confirmation through an authorized channel; preserve review status |
|10 Reviewer sees | Four explicit source-unavailable checks, uncertainty summary and original evidence |
|11 Remaining uncertainty | Official applicability, genuine authenticity, real source connection and actual facilities are not established; human-review efficiency is unmeasured |

### Original source records

| Type | Original filename | SHA256 | Active |
| --- | --- | --- | --- |
| EOA_LETTER | syn_case_00015_EOA_LETTER.pdf | `672ea313fa2fb4709ab790498ae29a2a1caa83acb17607082b588e59a4e03c83` | True |
| AFFIDAVIT | syn_case_00015_AFFIDAVIT.pdf | `6654f7ed4ed186cbd9566f1575806511643d4dfe7064577aab445966ad59dc2b` | True |
| NOC | syn_case_00015_NOC.pdf | `6e66bc98398f4e7744e4e3375c80177dd0bbbe3c0081eb9992c79adf584e41d6` | True |
| ACCREDITATION_CERTIFICATE | syn_case_00015_ACCREDITATION_CERTIFICATE.pdf | `a9085a40faaf38fe3c151f242636a776779dfa91c62be5d29ac51b7010884b0f` | True |

### Reproduce and inspect

Open the active loopback URL from `.runtime/ports.json`, then `/#/applications/APP-DEMO-027`. The packaged views were captured on an isolated store at the URL in CAPTURE_MANIFEST. Current original-store runtime was independently verified at50686. Do not run mutating test workflows on the user store.

- `screenshots/07_source_unavailable.png`: Open /#/applications/APP-DEMO-027.

Actual API snapshot: `screenshots/APP-DEMO-027-actual.json`. No review disposition/rectification was saved for screenshot capture.

## Presentation screenshot selection

Primary technical screenshot: `screenshots/05_evidence_linked_expiry.png` (finding association, unfiltered original NOC, visible2026-09-30 highlight). Support it with `04_missing_document_checklist.png` for readable absence and `06_plain_language_review.png` for next-action semantics. `01_dashboard.png` shows actual interface aesthetics but its store totals are not benchmark sample sizes.

`APP-DEMO-018-preliminary-report.pdf` is an actual API export. `09_preliminary_report_page-*.png` are labelled Poppler renders of those bytes, not app screenshots. Report JSON is adjacent. The current report is functional and dense; raw evidence references are machine-readable text rather than embedded document thumbnails. It is not a polished research paper or a statutory decision.