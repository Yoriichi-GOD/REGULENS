# REGULENS presentation evidence pack

Saishreek Singh | 26 October 2026 | private engineering audit.

This is a bounded technical evidence package for a working synthetic prototype. Read the separate [103 question answers](SIH26261_QUESTION_ANSWERS.md), [full benchmark scorecard](SIH26261_BENCHMARK_SCORECARD.md) and overnight verification/handoff together. The historical research paper and decks are preserved. No new PowerPoint is generated.

## 1 Executive project summary

REGULENS takes real PDF/PNG/JPEG files through local extraction, category/date simulation checks, fictional institutional/issuer comparison, evidence-linked findings, human review, rectification/resubmission and preliminary PDF/JSON reporting. It is a functioning integrated local demonstration. It does not establish real document authenticity, official regulatory correctness or measured human efficiency.

Strongest defensible claim: **REGULENS performs reproducible preliminary documentary checks on supported synthetic institutional packages and retains an inspectable path from each finding to original evidence, the rule/run snapshot and human review.** The four annotated walkthrough gaps have been repaired and replayed: entry priority rationale/uncertainty, readable missing-document checklist, visible selected-source association and plain-language review/rectification actions. Automated replay is not a novice-user study.

## 2 Problem statement alignment

Supplied identity: SIH26261 | AICTE | Software | Smart Automation | AI-Powered Application Validation, Document Authentication and Regulatory Compliance Verification. The official directory returned403 on direct access. The supplied October28 deadline and exact official wording need primary portal/SPOC confirmation; no current official closing time is asserted.

IMPLEMENTED describes the supported local function; PARTIAL means bounded coverage or incomplete validation; MOCKED means fictional authority data; NOT IMPLEMENTED means absent capability. Implementation does not imply legal endorsement.

| Group / requirement | Status | Exact source / executed evidence | Limitation |
| --- | --- | --- | --- |
| A Correct application category | PARTIAL | main.py:NewApplication; service.py:active_rules; test_draft_rule_and_category_dates | User selects two categories; no automatic legal category inference |
| A Missing documents | IMPLEMENTED | service.py required_document; review_context.py; test_only_active_category_requirements_are_listed | Simulation checklist, not universal law |
| A Incomplete information | PARTIAL | service.py integrity critical-field gate; test_partial_extraction_and_missing_policy_abstain | Limited fields/classes; errors remain |
| A Expired documents | IMPLEMENTED | processing.py:canonical_value; service.py expiry; date unit tests and expiry browser replay | Modeled day-first/ISO forms; arbitrary locale ambiguity unresolved |
| A Inconsistent information | IMPLEMENTED | service.py identity/year/intake; final case_binary_tasks | Limited configured values; not semantic comprehension |
| A Historical institutional comparison | MOCKED | records table; service.py field comparisons; browser history view | Fictional history and paid ledger |
| B Document classification | PARTIAL | processing.py:heading_class; final confusion matrix | Exact folded heading region or UNKNOWN; no learned class model |
| B OCR/information extraction | PARTIAL | executed RapidOCR models; document_predictions.jsonl; parser tests | Synthetic English; name/programme spacing and ID confusion remain |
| B Duplicate detection | IMPLEMENTED | SHA256 comparison in service.py; duplicate fixtures | Exact bytes only; reuse is not forgery |
| B Manipulation detection | PARTIAL | processing.py:declared_revision; benign negative tests | Lexical review leads only; no visual tamper detector |
| B Digital signature validation | NOT IMPLEMENTED | main.py:capabilities; signature_status NOT_VERIFIED | Mock HMAC is a different trust axis |
| B Issuing-authority verification | MOCKED | issuer.py:MockIssuer; mock honesty/source semantic audit | Available compared fields only; no real authority connection |
| B QR verification | NOT IMPLEMENTED | no decoder/trust resolver | Printed appearance provides no authentication |
| C Applicable AICTE requirements | PARTIAL | service.py:active_rules; frozen pack and category/date tests | All executable predicates are simulation interpretations |
| C Configurable rules | IMPLEMENTED | policies/demo_rules.json; policy role/revision tests | Limited JSON/status lifecycle; no complete legal editor |
| C Handbook clause mapping | PARTIAL | POLICY_PROVENANCE.md; retained PDF and inspected_anchors.json | One research anchor; no officially approved complete predicate |
| C Documentary deficiencies | IMPLEMENTED | service.py:validate; findings/raw procedural labels | Not official compliance classifications |
| C Infrastructure evidence gaps | PARTIAL | DEMO_PLAN; floor-plan preview; APP-DEMO-032 | Document presence does not establish facility dimensions |
| C Physical inspection referral | IMPLEMENTED | infrastructure predicate; browser infrastructure check | Referral only; actual inspection remains external |
| D Evidence-linked findings | IMPLEMENTED | document_ref; finding/source browser geometry checks | Structural reference validity is not legal sufficiency |
| D Explainable verification | PARTIAL | review_context.py; CaseGuide; separate trust states | Independent human comprehension not measured |
| D Human review | IMPLEMENTED | review/correction/rectification/resubmit endpoints; browser persistence tests | Review notes do not clear findings or grant approval |
| D Audit trails | PARTIAL | db.py:audit and triggers; append-only/concurrency tests | Individual preview/download/extraction reads not logged; filesystem admin remains powerful |
| D Role-based access | PARTIAL | main.py:identity/require/get_app/get_doc; tenant negative tests | Open synthetic identity selection is not production authentication |
| D Preliminary reports | IMPLEMENTED | ReportLab PDF/JSON endpoints; actual exported report | Local preliminary evidence report only |

## 3 Feature implementation matrix

The matrix above identifies every requested A-D function, status, code path, test and limit. Actual versus simulated behavior is explicit: parsing, storage, guards, rule execution, review and export run locally; the rules' authority and issuer/history records are simulated. Demo defaults are AY2026-27, reference date2026-10-25 and Computer Engineering unless explicitly overridden. Dashboard counts derive from the selected store.

Executed software evidence:42 backend tests; seven targeted review-flow groups;12 original browser workflows;11 Pixel Noir regression groups covering55 route/viewport combinations. Source/canvas/viewport intersection assertions verify actual visible highlights, not mere element existence. Original and new test outputs are separate. No production scale/security certification is implied.

## 4 Technical architecture

React/TypeScript/Vite -> FastAPI role/resource guards -> extension/magic/size checks and SHA256 originals -> bounded synchronous parser subprocess -> PyMuPDF embedded PDF text or pretrained RapidOCR CPU -> source-linked class/fields -> category/date simulation predicates using documents and fictional history/issuer -> retained runs/findings -> human evidence inspection/reason/rectification -> preliminary ReportLab PDF/JSON.

SQLite stores entities, extraction/rule/run snapshots and application audit. Hash-addressed original blobs stay outside static assets. No distributed queue, deployed cloud service or real government adapter exists. ML supplies pixel text detection/orientation/recognition; CV/PyMuPDF supply rasterization/geometry; deterministic code supplies labels, dates, comparisons, rule selection and readiness; SHA256/HMAC supply local byte/response integrity; humans retain interpretation and legitimate decision authority.

Editable16:9 SVG and matching Mermaid: [A system](sih_presentation_assets/architecture/A_system_architecture.svg), [B document pipeline](sih_presentation_assets/architecture/B_document_intelligence.svg), [C regulatory pipeline](sih_presentation_assets/architecture/C_regulatory_decision.svg). Source geometry is retained. Dashed mock/planned nodes do not imply functioning government integrations.

Trust boundaries: untrusted file bytes; browser/server resource authorization; parser subprocess budgets; local mock response signing; real issuer/PKI and qualified regulatory interpretation outside the verified implementation. Reading a document never proves authenticity.

## 5 AI/ML methodology

Executed document models: ch_PP-OCRv4_det_infer.onnx, ch_PP-OCRv4_rec_infer.onnx and ch_ppocr_mobile_v2.0_cls_infer.onnx. RapidOCR1.4.4, ONNX Runtime1.31.0, CPUExecutionProvider, two intra/inter-op threads; PyMuPDF2.0; Python3.12.14. Model paths, hashes, providers, call phases and counts: `sih_presentation_assets/raw/MODEL_EXECUTION.json`. Additional PyMuPDF sessions initialize; a table model has an import warm-up, while layout/feature sessions have zero document calls. Those are not an additional REGULENS document-classification contribution.

No REGULENS training/fine-tuning, LLM, VLM, model ensemble or learned forgery classifier. Complete upstream training populations were not independently established. Bundled thresholds were not tuned: text0.5, detector0.3/box0.5, angle0.9. OCR scores are not authenticity probabilities.

Candidate changes came from development failures: source-row grouping compensates measured quadrilateral slope without resampling originals; explicit date/numeric forms are canonicalized; heading whitespace is folded in a source region; explicit revision wording is checked with negation/example exclusions. Raw OCR text and source boxes remain inspectable. O/0 and expected names are never guessed. Arbitrary real-form locale ambiguity is unsupported; V2 fixtures print the modeled day-first convention.

| Approach | Defensible comparison | Limit |
| --- | --- | --- |
| Pure rule-based validation | Same checks need pixel text to process raster evidence; retained V1 embedded-text ablation exists | No real-data superiority claim |
| Conventional OCR + manual checks | REGULENS adds linked predicates, snapshots and retained review | Human time/error benefit NOT MEASURED |
| Generic LLM document analysis | This implementation constrains outputs and exposes sources/unknowns | No LLM baseline executed; architectural comparison only |
| Human-only scrutiny | Humans can use broader context and authority | No participant/manual baseline; no workload saving percentage |

Strongest implementation contribution: the retained source -> rule/run -> reasoned human review -> later-submission chain. It combines established methods; external novelty is unproved.

## 6 Dataset inventory

| Dataset | Downloaded/generated | Trained on | Evaluated on | Actual population and location | Terms/limits |
| --- | --- | --- | --- | --- | --- |
| REGULENS-EoA-SYNTH V1 | Generated | No | Yes; old exposed test plus regression |120 packages/474 records;data/generated;60/20/40 cases | Procedural English; license not selected |
| REGULENS-SYNTH-CHALLENGE V2 | Generated/frozen before tuning | No | Development/validation/new final test |240 packages/960 records;data/benchmark_v2_20261026;96/48/96 cases | Known scenario design/shared renderer; no legal/forensic labels |
| FUNSD | Metadata card only | No | No images | data/external/funsd and data/acquisition | Publisher terms need review; no public score |
| SROIE | Metadata card only | No | No images | data/external/sroie and data/acquisition | No sample redistribution/evaluation |
| DocLayNet/DocVQA/DocTamper | Not downloaded; related/planned | No | No | No local evaluated population | NOT EVALUATED |
| AICTE handbook | Government-source research PDF | No | Not an ML benchmark |231 pages;docs/sources/APH_2024_2027.pdf | Research anchors; no complete amendment model |
| Seeded/ad hoc UI records | Generated demonstrations | No | Software workflows | Six canonical seeds plus test-created records in isolated store | Separate population; dashboard totals are store-specific |

Manifest-derived populations (not authenticity labels):

| Population | V1 | V2 |
| --- | ---: | ---: |
| Application packages | 120 | 240 |
| Document records | 474 | 960 |
| Unique document SHA256 values | 468 | 950 |
| PRELIMINARY_COMPLETE oracle packages | 48 | 90 |
| INCOMPLETE oracle packages | 12 | 20 |
| REQUIRES_REVIEW oracle packages | 60 | 130 |
| Literal clean scenario | 6 | 10 |
| Non-complete procedural packages | 72 | 150 |
| Genuine adjudicated forgery positives | 0 | 0 |

V1 split documents: 237/79/158; V2:384/192/384 (development/validation/test). Five truth classes; V2 has eight quality strata. Full class/quality/scenario counts and hashes: `sih_presentation_assets/raw/DATASET_INVENTORY.json`. Non-complete and source-unavailable are not synonyms for forged. V2 intake values120/180 produce no grouped-thousands examples; grouped numeric support is unit-tested separately. Distribution license has not been selected; no public benchmark images are bundled.

## 7 Benchmark methodology

[Protocol](BENCHMARK_V2_PROTOCOL.md) predates candidate tuning. New corpus frozen before diagnosis; development used for changes, validation for selection, source freeze before final-test predictions. V2 split institution IDs, template IDs, references and file hashes are disjoint; shared rendering/scenario mechanisms remain. This is not an externally secret real-world benchmark. Parameterized template IDs are disjoint, but label aliases repeat modulo4 and fonts/rendering families are shared; independent template-family generalization is not established.

Exact commands and all runtime/environment/source hashes are in [reproduction guide](sih_presentation_assets/REPRODUCE.md) and the scorecard. No Git repository exists: commit NOT AVAILABLE. Baseline source and selected candidate snapshots are retained. No pipeline/threshold/model/rule change followed final-test exposure. No old results were overwritten.

Wrong nonempty fields count FP+FN; missing fields FN; unknown class abstains. Full-page CER/WER fold case/whitespace but retain punctuation; field-value metrics are separate. Case finding sets collapse repeated same check/outcome. Evidence-link metric checks IDs/page/box structure, not semantic/legal adequacy. Undefined denominators are NOT MEASURED. No continuous anomaly score or genuine-forgery labels supports PR-AUC.

Evaluation changes/failures are recorded: V2 adds full-page transcripts/quality strata, independent category/date oracle, per-field FP/FN, raw predictions and process-tree RSS; final-test freeze guard prevents accidental opening. A real HTTP harness first failed on a response-status accessor after one upload; its failed folder/log/source are retained, and corrected measurement uses a new folder. Screenshot capture QA found an early/stale-case frame; waits now verify the expected institution heading and source document ID. These were harness fixes, not product tuning.

## 8 Actual benchmark results

**Primary population: new frozen V2 test,96 packages/384 document records.** Candidate selected on development and validation, source frozen before final-test predictions. No parser/rule/threshold tuning followed test exposure.

| Benchmark | Baseline | REGULENS | Sample / scope |
| --- | --- | --- | --- |
| A OCR | Full-page CER 6.39% / WER 53.22% | CER 6.39% / WER 53.22% | 384 docs; quality strata in appendix |
| B Class | 32.55%; macroF1 0.4651 | 98.96%; macroF1 0.9953 | 384 docs;5 truth classes |
| C Fields | 69.23% | 81.59% | 2684 expected values |
| D Missing documents | 1.0000 | 1.0000 | 96 packages; F1 |
| E Discrepancies | 1.0000 | 1.0000 | 96 packages; binary F1 |
| F Rule selection | 100.00% | 100.00% | 96 procedural category/date cases; legal-approved0 |
| G Integrity leads | 0.7222 | 1.0000 | 96 packages; F1; genuine forgery NOT MEASURED |
| H Source outage | 0 incorrectly confirmed | 0 incorrectly confirmed | 16 offline candidate attempts; MOCK only |
| I Readiness | 75/96 = 78.12% | 95/96 = 98.96% | 96 packages; exact procedural labels |
| J Actual HTTP | NOT MEASURED | Digital 3.83s / scan 19.70s median | 6 four-document packages; digital/clean scan |
| K Paired comparison | Preserved original source | 20.83 percentage-point readiness change | Same frozen test files; no new OCR training |

Full requested precision/recall/F1, TP/FP/TN/FN, per-class confusion, quality-stratum OCR, date/numeric/critical fields, rule activation, source outcomes, cold/warm/RSS and exact commands: [A-K scorecard](SIH26261_BENCHMARK_SCORECARD.md). [Raw table CSV](sih_presentation_assets/raw/BENCHMARK_A_K.csv) and [independent derivation JSON](sih_presentation_assets/raw/FINAL_TEST_DERIVED.json) retain denominators. B/C raw folders are `benchmarks/v2_results/baseline-test` and `candidate2-test`; each retains all predictions.

Candidate readiness 95% Wilson interval: 94.33% to 99.82%. This is synthetic-sample uncertainty, not real regulatory generalization. Critical-field exact is 98.90% across 1916 expected critical values. Strict names/programmes remain much weaker than IDs/dates; high readiness is driven by the limited configured fields, not general semantic comprehension. Full-page raw OCR text is unchanged, so structured interpretation improvements must not be called a better OCR recognizer.

Development/validation history retained: original73/96 and37/48 readiness; candidate1 development84/96; candidate2 development94/96 andvalidation47/48. These are not substituted for final test. Original V1 exposed-test evidence remains separate. PR-AUC, real-authority accuracy, real-forgery sensitivity, official rule correctness, production load and human time savings are **NOT MEASURED**.

Figures: seven editableSVG charts, adjacent rawJSON/CSV, sample sizes and captions under `sih_presentation_assets`. First three recommended: 01 same-file comparison,07 honest field reliability,03 validation reliability.

## 9 Baseline comparisons

V1 retains embedded-text, full pipeline, no-source and no-category ablations on the same exposed40 packages. V2 compares original parser/validator with selected source interpretation on identical384 test records/96 packages, using the same pretrained OCR weights and predicates. No new model training or public SOTA comparison exists.

Final extraction and HTTP runs were sequential on a shared desktop. Direct extraction includes first OCR initialization and warm calls. Every HTTP upload creates a fresh parser subprocess; cached-extraction package timing excludes OCR. Candidate observed extraction latency/RSS is slightly higher in this single run; no speedup claim. No LLM or human-only comparison was measured.

## 10 Regulatory provenance

Retained government handbook: APH2024-25 to2026-27;231 pages;SHA256 `153d54816f2cf11489218e239113544e8d49b73680009688baa7dc4880636051`. [Provenance](POLICY_PROVENANCE.md), inspected anchors and JSON pack retain source context. Twelve rule entries,11 ACTIVE/one DRAFT; EoA selects8 and modeled intake increase11 within dates. Officially approved complete interpretations:0. ACTIVE permits local simulation, not AICTE endorsement. Amendment/exception/conflict completeness is absent.

1. EoA -> missing affidavit -> DEMO_AFFIDAVIT -> MISSING_DOCUMENT -> human evidence request. Annexure2 section2.1(i), printedp81/PDFp97, is the inspected research anchor. Presence is implemented; digital-signature/notary/signatory/stamp/institution-type conditions are incomplete. Missing evidence links to application/checklist, not an invented document page.
2. EoA -> NOC date2026-09-30 versus reference2026-10-25 -> DEMO_VALIDITY -> EXPIRED -> inspect date and record review/rectification. This is a simulation evidence check, without an independently verified universal NOC requirement/clause. The actual date region and application reference remain linked.
3. EoA -> declaration180 versus fictional history120 -> DEMO_INTAKE -> MISMATCH_DETECTED -> compare retained evidence and record interpretation. No certified handbook threshold/applicability is claimed. Intake-change context routes proposed increases for review rather than misconduct.

All12 rule entries with categories/status/effective dates/source hash and their explicit grounding limits are in `sih_presentation_assets/raw/RULE_PROVENANCE.csv` and JSON. Each example retains category, input evidence, rule/run revision and human-review status. The shared handbook URL does not ground every predicate as mandatory law. NOC/plan examples for intake increases are simulation assumptions. Actual facility dimensions/safety/accessibility need physical inspection.

## 11 Demonstration cases

| Case | Procedural ground truth / actual output | What the reviewer sees | Remaining uncertainty |
| --- | --- | --- | --- |
| APP-DEMO-001 | PRELIMINARY_COMPLETE; no outstanding configured finding | EoA/affidavit/NOC/accreditation; readable originals, mock matches and no-approval notice | No genuine authenticity or legal completeness |
| APP-DEMO-018 | INCOMPLETE; missing affidavit, expired NOC, intake mismatch and revision lead | Entry rationale/checklist, exact NOC date, fictional history, source association and plain-language actions | Applicability, issuer confirmation and revision reason need human authority |
| APP-DEMO-027 | REQUIRES_REVIEW; four SOURCE_UNAVAILABLE findings | Explicit uncertainty, pending mock confirmations and source evidence | No connected real authority; unavailable is not verified or forged |

All11 requested facts per case, active/original document IDs, actual findings/rule refs/verification outcomes and reproduction actions are in [demonstration cases](sih_presentation_assets/DEMONSTRATION_CASES.md). Actual screenshots and case JSON are under `sih_presentation_assets/screenshots`; `CAPTURE_MANIFEST.json` records requested URL, observed case heading and capture conditions. Strongest technical view:05_evidence_linked_expiry.png. Dashboard totals include isolated test records, not benchmark population counts.

Actual API-generated preliminary PDF/JSON and labelled Poppler page renders are retained. A rendered exported report is distinguished from an app screenshot; no UI mockup is presented as execution evidence.

## 12 Feasibility and security

CPU-local/no paid AI API is executed. Minimum hardware, Docker build/start and production scalability are NOT MEASURED. The docker command is a nonfunctional placeholder here. UI/API can separate during development; parser/checking remains synchronous and SQLite local. No actual AICTE, DigiLocker or issuing-authority integration exists.

Upload guards: PDF/PNG/JPEG extension+magic,15MiB,25 pages,24M pixels,40k PDF objects, active/encrypted/embedded-content rejection,75-second subprocess timeout. No OS memory quota, antivirus/CDR, production identity, encryption/key-vault, retention/deletion or rate-limit assurance exists. Resource/role denials are server-enforced in the local synthetic model; anyone local can select a demo identity. Writes/checks/exports are audited; individual source reads lack audit entries. Hash chains/triggers cannot constrain a filesystem administrator.

| Risk | Current mitigation | Evidence | Remaining work |
| --- | --- | --- | --- |
| Incorrect legal applicability | Simulation labels; category/date/draft guards | Policy tests/snapshots; inspected anchor | Qualified clause/exception/amendment review |
| Scan/field errors | Original geometry, explicit unknowns and correction history | Final raw errors; parser tests | Consented real forms and independent gold labels |
| False authenticity inference | Distinct OCR/source/HMAC/PDF-signature states; outage abstention | Mock honesty and independent source semantics | Authorized endpoints, trust roots and genuine integrity dataset |
| Data exposure/abuse | Synthetic loopback use, resource authorization and parser budgets | Tenant/upload/active-PDF tests | Real auth, encryption, retention, per-read audit and independent security review |
| Operational reliability/scale | Originals/history preserved; bounded parser and free ports | Workflows/runtime/preservation checks | Fresh-OS/container, worker queue, load/recovery/monitoring tests |

Production integration requires institutional authorization/consent, approved endpoints/credentials, reviewed rules, real tenant/identity lifecycle, trust-store validation, data governance and independent security/usability evidence.

## 13 Measured and projected impact

Prospective direct beneficiaries: scrutiny officers, institutions preparing evidence/rectification and regulatory administrators reviewing accountability. Measured functions: actual extraction/check/export, source visibility, retained correction/review/submission history and explicit unknowns. Human time saved, workload reduction, financial ROI and novice comprehension are NOT MEASURED.

Three presentation-safe impact statements: findings expose inspectable evidence and the retained simulation rule revision; missing evidence stays distinct from unresolved issuer confirmation; later submissions preserve earlier evidence/reasons. Potential reductions in repetitive checking/navigation and more consistent officer preparation are hypotheses for a pilot.

Fair human experiment: recruit first-time authorized reviewers; counterbalance matched synthetic/consented packages between current manual workflow and REGULENS; predefine correct next actions, missed-deficiency/false-escalation, evidence retrieval and time endpoints; separate learning effects; blind adjudication; report participant/case counts and uncertainty. Do not claim a time-saving percentage before measurement.

Scalability opportunities are future engineering: asynchronous bounded workers, appropriately governed storage, source adapters and reviewed pack updates. No production throughput or legal workload percentage is established.

## 14 Differentiators

Ranked by present evidence:1 functioning source-linked review/rectification history;2 separate trust axes and unavailable-source abstention;3 category/date simulation rules with retained snapshots;4 real PDF/raster extraction with original source regions;5 reproducible frozen synthetic benchmark/error evidence. Each combines established techniques; no patented/publication novelty or competitive superiority is claimed.

REGULENS targets preliminary evidence validation/scrutiny. Supplied/secondary SIH26262 context concerns broader approval workflow automation/monitoring/alerts; exact official comparison wording remains unverified from the blocked portal. Do not expand into end-to-end statutory approval simply to add scope.

## 15 Limitations and unresolved risks

No independent real-document/legal gold set, genuine-forgery detector, authorized issuer/QR/PDF trust, actual facility assessment, production identity/security/retention, human study or external novelty proof. V1 test is exposed. V2 new split prevents exact identity/template/file overlap but shares procedural scenarios/rendering mechanisms known to the author. OCR names/programmes and character confusions remain weak. Four held-out benign quotation cases are a small negative cohort, not a broad forgery benchmark.

A mock match compares available ID/intake/date fields; the independent audit discloses4 partial matches with missing identity among319 mock matches (356 attempts), versus3 partial matches in baseline. Incorrect confirmation of the specifically claimed compared fields:0; this does not establish genuine authenticity. Missing critical identity still produces review. Source adapter uses raw reference text, so normalization does not guarantee registry lookup; no post-test tuning was performed. Real-form date locale disambiguation is not implemented. Individual document reads are not audited.

Historical paper/decks/ZIP remain unchanged; their six delivered files match their savedSHA256 manifest. Current evidence is a separate package. Do not silently transplant new metrics into old documents or turn targets into achieved results.

## 16 References

Primary source ledger: `sih_presentation_assets/REFERENCES.json`, with access limits and scope. [Government ACPC handbook](https://gujacpc.admissions.nic.in/document/aicte-approval-process-handbook-2024-25-to-2026-27/), [PIB handbook release](https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1983013&lang=2&reg=48), [RapidOCR source](https://github.com/RapidAI/RapidOCR), [PyMuPDF text recipes](https://pymupdf.readthedocs.io/en/latest/recipes-text.html).

Relevant implemented-method context: [PP-OCRv4 upstream technical report](https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version2.x/ppocr/blog/PP-OCRv4_introduction.md), [Differentiable Binarization](https://arxiv.org/abs/1911.08947), predecessor [PP-OCRv3](https://arxiv.org/abs/2206.03001). These are upstream/related work; no external benchmark scores are REGULENS results. No new paper was claimed as our model. Official SIH directory attempt: https://sih.gov.in/sih2026PS returned403; independent repositories are not official authority.

Local sources: backend/{processing,service,main,db,issuer,review_context}.py; policies/demo_rules.json; frontend; protocol/freeze; raw benchmark outputs; source execution trace; tests/real captures. Distribution notices: THIRD_PARTY_NOTICES.md. No project-wide license or broad artwork redistribution right was selected.

## 17 Presentation-ready key findings and exact six-slide brief

### Slide 1 - TITLE PAGE

Supplied identity:SIH26261,AICTE,Software,Smart Automation. Solution:REGULENS. One line:Evidence-linked preliminary scrutiny of institutional applications. Confirmed author:Saishreek Singh. Team ID/name, affiliation and additional members:UNKNOWN. Exact official wording/deadline require portal/SPOC confirmation.

### Slide 2 - PROPOSED SOLUTION

Problem: officers must reconcile required evidence, conflicting values and unverifiable sources without losing accountability. Core solution: actual files -> configured checks -> source-linked findings -> reasoned human review/rectification. Capabilities: required-document checklist; dates/ID/year/intake checks; explicit source uncertainty; exact source inspection; retained reviews/reports. Three evidence-backed contributions: source-to-human history; separate trust states with abstention; versioned category/date rules. Best visual:05_evidence_linked_expiry.png, with04_missing_document_checklist.png if space permits. Claim the supported local loop, not authentication of arbitrary documents.

### Slide 3 - TECHNICAL APPROACH

Stack:React,TypeScript,Vite,FastAPI,Pydantic,SQLite,SHA256 originals,PyMuPDF,RapidOCR/ONNX CPU,deterministic predicates,mock HMAC,ReportLab,Playwright/pytest/Matplotlib evidence. Flow: guarded bytes -> original geometry/text/OCR -> constrained fields/headings -> selected simulation rules/documents/fictional records -> evidence-linked findings -> human review -> report. Actual ML:detector,angle model,recognizer; no LLM/training. Best diagram:A_system_architecture.svg; use B/C for detail outside the six-slide deck. Label mock and external trust boundaries.

### Slide 4 - FEASIBILITY AND VIABILITY

Working prototype evidence:42 backend tests,7 targeted review groups,12 workflows,11 Pixel Noir groups/55 route-viewports and actual report export. Three measured anchors: final readiness, strict fields and class confusion with original-parser baselines from section8. Show name/programme errors and sample limits. Risks: scan generalization, legal applicability, real source trust. Mitigation: inspect originals, retain unknowns/reasons, reviewed packs/authorized integrations before real use. CPU-local operation measured; minimum hardware/container/production load unmeasured. Use01_accuracy_comparison.svg plus07_field_reliability.svg.

### Slide 5 - IMPACT AND BENEFITS

Beneficiaries: officers,institutional compliance teams,regulatory administrators. Measured operational behavior: exact evidence access, multiple findings in one case, retained history and explicit uncertainties. The most convincing quantitative readiness result is in section8 with96-case denominator; it is procedural synthetic agreement, not legal accuracy. Projected benefits: less repetitive checking/navigation and better case preparation; label these pilot hypotheses. No measured human time saving. Potential worker/source scaling is future work, not achieved throughput. Use03_validation_reliability.svg or06_review_outcomes.svg.

### Slide 6 - RESEARCH AND REFERENCES

Government handbook edition/hash/inspected Annexure2 anchor; actual V1/V2 synthetic manifests/split/freeze; executed OCR artifact/library versions; PP-OCRv4/DB method context; source/test/reproduction links. FUNSD/SROIE cards are not evaluated corpora; DocLayNet/DocVQA/DocTamper not used. Include concise limitations: simulation rules, mock issuers, synthetic-only results, no human baseline. Preserve exactly these six prescribed sections; no seventh slide and no PowerPoint generated now.
