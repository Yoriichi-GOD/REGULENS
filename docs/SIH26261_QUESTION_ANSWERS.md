# REGULENS technical and evidence questions answered

Author: Saishreek Singh. Working audit dated 26 October 2026.

**Status: all103 numbered questions answered; frozen final-test measurements are available in the linked scorecard. The overnight verification record defines operational closure and remaining limits.**

Evidence hierarchy: tests/raw predictions, then source, then design intention. IMPLEMENTED means local synthetic prototype; MOCKED means fictional authority behavior. Regulatory simulation and real applicability are separate.

## PART 1 — CURRENT IMPLEMENTATION

### P1-Q1 What is REGULENS's exact current purpose?

A local preliminary-scrutiny workbench for fictional institutional applications under two simulation categories. It preserves evidence, identifies documentary gaps/contradictions and supports human review. It never grants AICTE approval or establishes authenticity. Source: backend/service.py:validate and docs/MASTER_SPEC.md.

### P1-Q2 What does the platform successfully accomplish from beginning to end?

Create application, upload real PDF/PNG/JPEG, extract source-linked fields, run category/date checks, inspect original regions/records, record a reasoned review, request rectification, resubmit retaining originals and export PDF/JSON. Twelve isolated browser workflow checks execute this chain; see scripts/browser_tests.mjs and regression-workflows.json.

### P1-Q3 Which requirements from SIH26261 are already implemented?

Implemented locally: documentary presence, expiry/identity/year/intake comparison, heading classification, OCR, exact duplicates, revision-text leads, evidence pointers, review/rectification history, reports and server role/resource checks. The requirement matrix in the evidence pack separates these from certified regulatory correctness.

### P1-Q4 Which requirements are partially implemented?

Partial: extraction generalization, official category/rule applicability, provenance completeness, document integrity beyond lexical leads, production identity/security, document-read audit coverage, async scalability and real-world evaluation. Sources: docs/LIMITATIONS.md and SECURITY_THREAT_MODEL.md.

### P1-Q5 Which requirements remain unimplemented?

Absent: authorized AICTE/DigiLocker/issuer connections, PDF trust-chain validation, QR authenticity, trained pixel forgery detection, physical facilities verification, independent real-document/legal gold labels and measured human workload benefit. Disabled adapters fail closed.

### P1-Q6 Which features are functional versus simulated, hardcoded, or dependent on mock services?

File processing, persistence, review and export are functional. Authority records/issuer are fictional. Category is user-selected; policy predicates are simulations. New demo defaults hardcode academic year 2026-27, reference date 2026-10-25 and programme Computer Engineering unless explicitly overridden; they are not live academic-calendar integration. Dashboard totals derive from SQLite. Pretrained OCR is not a custom-trained REGULENS model.

### P1-Q7 What is the most technically impressive capability that genuinely works?

The strongest engineering capability is the working source-linked review/rectification loop with retained originals, rule/run snapshots and human reasons. It is demonstrated by history/source-pointer tests and browser upload/resubmission/export, not by a novelty assertion.

### P1-Q8 What three capabilities most clearly distinguish REGULENS from a conventional document-management system?

Three concrete distinctions from file storage: category/date-specific scrutiny with retained rules; reconciliation against history and explicitly mocked issuer data; and inspectable findings with reasoned review and retained rectification. No commercial superiority study was run.

### P1-Q9 Is the application a functioning end-to-end prototype, an integrated demonstration, or a set of individually working components?

A functioning integrated local end-to-end prototype with real parsing and durable review, mocked institutional authority and bounded synthetic evidence. Its verified maturity is a local vertical slice, not production regulatory automation.

### P1-Q10 Can an evaluator upload an application package, process it, inspect deficiencies, open supporting evidence, and export a preliminary scrutiny report without manually editing database records?

Yes for supported synthetic inputs/categories, through UI/API without database editing. The twelve workflow checks include actual upload, extraction, inspection, saved review, rectification and downloads. Auditors cannot record decisions. Arbitrary real-package reliability remains unproved.

## PART 3 — COMPLETE TECHNICAL ARCHITECTURE

### P3-Q1 What frontend framework and libraries are used?

React 19, TypeScript, React Router, Vite, Lucide and locally bundled Pixelify Sans/Silkscreen/IBM Plex fonts. Exact installed versions are in frontend/package-lock.json; package.json contains ranges.

### P3-Q2 What backend framework is used?

FastAPI, Pydantic, Starlette middleware/static files and Uvicorn. Ingestion/checking is synchronous. Source: backend/main.py.

### P3-Q3 What databases are used?

SQLite with WAL, foreign keys, migration record and JSON entity bodies. Tables include institutions, applications, documents, runs, findings, verifications, reviews, records, sessions, rulepacks and audit. Source: backend/db.py.

### P3-Q4 How are uploaded documents stored?

Original bytes are SHA256-named blobs under REGULENS_DATA outside static assets. Metadata/extraction are separate. Replacements deactivate earlier active class entries while retaining originals/history. Source: backend/service.py:ingest.

### P3-Q5 How are documents processed?

Magic/extension/size guards precede a parser subprocess with 75-second timeout. PyMuPDF extracts PDF lines/boxes; low-text PDF pages and raster inputs use OCR. Heading/label parsing returns structured values with source regions. See backend/processing.py and the candidate change record.

### P3-Q6 Which OCR engine is used?

RapidOCR ONNX CPU, installed rapidocr-onnxruntime 1.4.4: PP-OCRv4 detector/recognizer and mobile-v2 angle model. MODEL_EXECUTION.json separates document inference from import initialization.

### P3-Q7 Which AI/ML models are used?

Pretrained OCR detection, angle and recognition models execute. Document heading class, field interpretation and rules are deterministic. PyMuPDF initializes additional sessions and performs table-model import warm-up; that is not evidence of document-layout inference. See MODEL_EXECUTION.json.

### P3-Q8 Are any LLMs or vision-language models used?

No LLM or vision-language model, paid AI endpoint or document-directed tool path exists in the implemented scrutiny pipeline.

### P3-Q9 What deterministic algorithms are implemented?

SHA256 hashing/duplicates; heading matching; field regex; explicit date/numeric interpretation; category/date predicates; ID/year/intake/expiry comparisons; lexical revision leads; procedural readiness; mock HMAC; hash-linked audit. None is a learned regulatory reasoner.

### P3-Q10 How does regulatory rule evaluation work?

load_pack selects a persisted simulation pack. active_rules requires active pack/date/status/category. validate retains exact rules/revision. Missing evidence yields INCOMPLETE; other findings or uncovered policy yield REQUIRES_REVIEW; no findings under applicable rules yield PRELIMINARY_COMPLETE.

### P3-Q11 How does the system connect findings to source evidence?

Findings carry document/page/box or application/record/verification references plus rule_ref/run ID. Original previews use source boxes without recolouring. Added review_context explains checklist and workflow priority. Structural validity is separate from legal sufficiency or human comprehension.

### P3-Q12 How does issuer verification operate?

MockIssuer compares extracted values with a local fictional registry and signs responses with TEST_ONLY HMAC. Offline/timeout/unauthorized/malformed stays SOURCE_UNAVAILABLE. Revoked/missing references remain review/unverifiable. Real adapters are disabled. HMAC does not verify PDF or real issuer identity.

### P3-Q13 How is human review incorporated?

Local demo officers record constrained disposition/reason/actor/time. Reviews do not clear findings. Rectification requests evidence; resubmission increments version; explicit rerun creates a new snapshot. Corrections retain prior interpretation/originals. Source: main.py review/rectify/resubmit/correct_field.

### P3-Q14 How are reports generated?

ReportLab generates preliminary PDFs; JSON serializes evidence/findings. Both exports are audited and disclaim approval. Research paper/deck artifacts are separate retained reports. Source: main.py:report_pdf/report_json.

### P3-Q15 What security boundaries exist between components?

Server roles/resource authorization separate browser access; file parsing has process/budget boundaries; originals are outside static assets; mock trust is local; DB triggers block audit edits. Real identity, OS memory quotas, encryption/retention and independent security validation are absent.

## PART 4 — AI AND MACHINE LEARNING

### P4-Q1 Which ML models are actually integrated?

Bundled OCR detector, angle classifier and recognizer actually execute on documents. No learned document classifier, regulatory model, semantic forgery model or LLM is integrated. Exact paths/providers/hashes and import-only sessions are in MODEL_EXECUTION.json.

### P4-Q2 What is each model's purpose?

Detection locates text; angle classification handles supported orientation; recognition converts regions to characters. Document class and fields then use deterministic logic. OCR scores are not truth, authenticity or regulatory probabilities.

### P4-Q3 Are these pretrained models, fine-tuned models, or custom-trained models?

Pretrained third-party OCR artifacts only. No REGULENS training or fine-tuning occurred.

### P4-Q4 What datasets were used for training?

No local training dataset. Complete upstream training populations were not independently verified; do not invent them. Packaged model hashes and primary RapidOCR references identify the artifacts.

### P4-Q5 What datasets were used for evaluation?

Original evaluation: REGULENS-EoA-SYNTH v1. New work: frozen challenge v2, with separate development/validation/final-test protocol. FUNSD/SROIE cards are metadata, not evaluated images.

### P4-Q6 What preprocessing techniques are implemented?

Baseline: file budgets, PDF line extraction, low-text rasterization, RGB input and bundled OCR resizing/angle processing. Candidate interpretation joins physical-line segments and canonicalizes explicit date/numeric forms. This is distinct from image deskew/denoising; report measured candidate changes.

### P4-Q7 How does the system handle low-quality scans?

Raster/low-text invokes OCR; unknown heading or missing critical extraction routes to review. V2 measures quality strata including unreadable scans. Handwriting/multilingual/real-form robustness remains unproved.

### P4-Q8 How are uncertain predictions handled?

Unknown critical extraction, unavailable/unverifiable sources and uncovered policy remain explicit. The case summary exposes them. Mock-source matching compares available ID/intake/date fields only; a partial match is not authentication, and missing critical identity still produces a separate review finding. No OCR-confidence-to-authenticity conversion occurs.

### P4-Q9 How are extracted fields normalized?

Raw recognized text/value and source boxes are retained. Explicit date/numeric/label interpretation supplies normalized values. Identifiers are not guessed from character confusions. Spaces remain significant in strict field exact match; no expected-name dictionary fabricates text. Slash/dash dates use the modeled day-first convention, explicitly printed in V2 fixtures; automatic locale disambiguation for arbitrary real forms is not implemented.

### P4-Q10 How does the system detect anomalous documents?

Exact duplicate bytes and explicit correction/modified-copy wording are review leads; class disagreement/critical-field absence are separate checks. Benign negation/quotation tests exist. There is no continuous learned anomaly score or proof of forgery.

### P4-Q11 Does the system use confidence thresholds?

Packaged thresholds include text score 0.5, detector 0.3/box 0.5 and angle 0.9 in installed config. They were not tuned to inflate scores. Regulatory readiness uses predicates rather than calibrated probability thresholds.

### P4-Q12 Can the reviewer inspect the source evidence behind a prediction?

Yes: original page/field box or recorded context opens from findings. The new association banner and geometry tests verify visible source evidence at four viewport sizes without another manual page scroll.

### P4-Q13 What happens when models disagree?

No model ensemble exists. Submitted-class/heading disagreement and value/record conflicts create review findings. Missing evidence remains unresolved. Do not imply model-consensus machinery.

### P4-Q14 How are false positives controlled?

Category/date/draft filtering, explicit record substitution, contextual proposed-increase review, outage abstention and benign negative tests constrain false positives. Actual false positives remain reported.

### P4-Q15 Why is AI necessary for the tasks where we use it?

OCR provides value when text exists only in pixels. It is unnecessary for embedded text or deterministic checks. No experiment establishes that an LLM is necessary or superior here.

## PART 5 — DATASETS AND EXPERIMENTAL DESIGN

### P5-Q1 What datasets are currently available locally?

Local evidence includes v1 generated cases/documents/annotations, frozen v2 cases/documents/full-page transcripts, seeded demo/test fixtures, a government handbook and source anchors, and external dataset metadata cards. The inventory records actual counts and locations.

### P5-Q2 Which public datasets have actually been downloaded?

No public document benchmark images are present. FUNSD/SROIE metadata cards were downloaded. DocLayNet, DocVQA and DocTamper are not downloaded/evaluated corpora here.

### P5-Q3 What dataset sizes are available?

V1: 120 cases/474 document records. V2: 240 cases/960 document records. Keep these populations separate; seeded UI/test records are a third population, with totals from the selected store.

### P5-Q4 How many synthetic applications have been generated?

120 v1 and 240 v2 synthetic application packages, plus seeded/ad hoc UI test applications excluded from those corpus counts.

### P5-Q5 How many individual documents exist?

474 v1 and 960 v2 document records. Duplicate scenarios intentionally repeat bytes; record count is not unique-file or independent-document count. SHA256 and manifests identify both.

### P5-Q6 How many document classes exist?

Five truth classes: EOA_LETTER, AFFIDAVIT, NOC, ACCREDITATION_CERTIFICATE, FLOOR_PLAN. OTHER is an upload category; UNKNOWN is classifier abstention.

### P5-Q7 How many anomalous cases exist?

V1 has72 non-complete procedural packages (12 incomplete+60 review);V2 has150 (20+130). These are not150 genuine anomalies/forgeries. Genuine independently adjudicated forgery positives:0. Source-unavailable and non-complete cases are not counterfeit labels.

### P5-Q8 How many normal cases exist?

V1 has6 literal clean-scenario cases and48 PRELIMINARY_COMPLETE oracle packages;V2 has10 literal clean and90 preliminary complete. Benign transforms/record substitution/prompt-text negatives may be complete under simulation; none implies actual approval.

### P5-Q9 What anomalies are represented?

V1 has 20 scenario families. V2 has 24, adding benign revision quotation, invalid date, policy date boundary and missing critical ID while broadening scan/layout conditions. Missing/substituted evidence, expiry, ID/year/intake discrepancies, outages, duplicates and revision leads remain distinct.

### P5-Q10 What ground-truth labels are available?

Case readiness/check-outcome sets; document class/quality/template; expected canonical and visible raw fields; institution/reference IDs; hashes; and v2 full-page synthetic text. Labels are procedural, not independently adjudicated law or forensics.

### P5-Q11 How are training, validation, and test sets separated?

V1: 60/20/40 cases and 237/79/158 documents. V2: 96/48/96 cases and 384/192/384 documents. The first split is named train but no training occurred. Diagnose on development, choose on validation, test after candidate freeze.

### P5-Q12 Are institution identities and document-template families separated across splits?

Institution identities, reference IDs, file hashes and parameterized template IDs are disjoint. Independent document-template FAMILIES are not fully separated: label aliases repeat modulo4, fonts repeat and all layouts share the renderer/scenario mechanisms. This is a frozen new parameterized-layout holdout, not proof of unseen real template-family generalization.

### P5-Q13 What measures prevent train/test leakage?

Immutable metadata/file hashes, disjoint assignments, retained prior results, development-only diagnosis and a final-test candidate freeze guard. Original v1 test exposure remains disclosed. V2 scenario design is known to the author, not externally secret.

### P5-Q14 Are the results deterministic and reproducible?

V1 has an executed regeneration/leakage test. V2 was regenerated into a separate directory:all954 metadata/document files match byte-for-byte in the same installed environment. Split/hash checks also pass. Timings, UUIDs and audit timestamps are nondeterministic.

### P5-Q15 What are the limitations of our dataset?

Synthetic English forms, narrow categories/shared procedural assumptions, no consented real submissions or independent reviewers, no genuine-forgery labels and no human-performance baseline. V2 strengthens stress coverage rather than external regulatory validity.

## PART 8 — REGULATORY COMPLIANCE AND PROVENANCE

### P8-Q1 Which AICTE Approval Process Handbook edition is supported?

The retained 231-page government-hosted reference is APH 2024-25 to 2026-27, with recorded SHA256. Executable rules remain DEMO_INTERPRETATIONS; amendment completeness is not claimed.

### P8-Q2 Are amendments and administrative instructions versioned?

Pack version/status/effective dates/hash and run snapshots exist. Full authoritative amendment ingestion, precedence/conflict resolution and official administrative-instruction lifecycle do not. Later addenda must be checked before real use.

### P8-Q3 Which actual clauses are represented by implemented rules?

Annexure 2 section 2.1(i), printed p81/PDF p97, was inspected for affidavit research. Presence checking does not implement all digital signature, signatory, stamp or institution-type conditions. Other predicates lack separately verified mandatory applicability.

### P8-Q4 How many regulatory checks exist?

Twelve JSON entries: eleven ACTIVE, one DRAFT. EoA selects eight active rules; intake-increase eleven within modeled dates. Rule-entry count is not a count of legally approved conditions.

### P8-Q5 Which rules are verified and approved for demonstration?

Zero executable rules are independently approved as a complete authoritative interpretation. Local ACTIVE permits simulation demonstration, not AICTE endorsement. One inspected research anchor is a different count.

### P8-Q6 Which rules are provisional or demonstration-only?

All executable predicates are provisional simulation/evidence checks; draft accreditation is excluded. Intake-change NOC/plan examples are not certified universal requirements.

### P8-Q7 Can the system identify the applicable application category?

Category is user-selected from two options; backend filters rules. Automatic legally correct category inference is NOT IMPLEMENTED.

### P8-Q8 Can the system explain why a particular rule applies?

The app can show category/date, active rule ID, revision and checklist. The new guide explains workflow priority. Institution exceptions, amendment precedence and official applicability remain unvalidated.

### P8-Q9 Can it link a deficiency to both source evidence and regulatory provenance?

Yes for traceability: evidence pointers and retained rule/pack/source context. A shared handbook citation does not prove each predicate follows that clause. The provenance appendix explicitly marks missing authoritative grounding.

### P8-Q10 How does it handle conflicting or missing evidence?

Conflicts generate findings; missing critical extraction/applicable policy or unavailable source yields review. No silent authoritative winner or counterfeit verdict is produced. Humans inspect original evidence and record reasons.

### P8-Q11 How does it distinguish documentary compliance from infrastructure that requires physical inspection?

Submitted plan/document presence is inspectable. Actual dimensions, safety, accessibility and facilities require independent inspection; the infrastructure predicate refers the case rather than verifying facilities.

### P8-Q12 Can a human reviewer override or correct a preliminary finding?

Officers can correct an extracted interpretation with history or disagree with a finding using a reasoned disposition. A review note alone does not clear validation or produce approval; later evidence/correction and rerun create a new snapshot.

### P8-Q13 Is every important action recorded in an audit log?

Uploads, checks, source attempts, rule changes, corrections, reviews, rectification/resubmission, exports and identity selection are audited. Preview/download/extraction reads authorize access but lack per-read audit entries. The application audit is not immutable against filesystem administrators.

## PART 10 — FEASIBILITY, SECURITY AND DEPLOYMENT

### P10-Q1 Does the application run locally without paid credentials?

Yes on the installed local CPU environment, without paid credentials. Startup/clean-store tests ran. Dependencies/models must already be installed; it is not a zero-dependency executable.

### P10-Q2 Can it run without an external AI API?

Yes. No external AI API exists in the scrutiny path. OCR is local; mock source checks make no authority network calls.

### P10-Q3 What are its hardware requirements?

The original measured host was Windows 11 with 32 logical CPU cores and about 23.05 GiB RAM. V2 records environment/RSS. Minimum supported hardware is NOT MEASURED.

### P10-Q4 Does it need a GPU?

No GPU is required/used in measured extraction. OCR sessions use CPUExecutionProvider and the wrapper configures two intra/inter-op threads.

### P10-Q5 Is deployment containerized?

Dockerfile/compose exist, but container build/start is unverified. The local docker command resolves to a nonfunctional placeholder, not a proven daemon. Status: PARTIAL.

### P10-Q6 Which components can scale independently?

UI and API can run separately in development. API/parser/SQLite are not independently scalable distributed workers. No queue or verified production multi-tenant scaling exists.

### P10-Q7 How are uploads protected?

PDF/PNG/JPEG extension+magic, 15 MiB, 25 pages, 24M pixels, 40k PDF objects, active/encrypted/embedded-content rejection and 75-second parser timeout. Safe hash paths preserve originals. Antivirus/CDR and OS memory quotas remain absent.

### P10-Q8 How are sensitive records stored?

Local synthetic blobs and SQLite outside static assets. Production encryption/key vault/retention are absent; real sensitive records were not introduced or validated.

### P10-Q9 Is role-based authorization enforced?

Backend role checks enforce local officer/policy-admin/auditor/applicant/demo operations; negative tests deny auditor writes. Anyone local can select a demo identity, so this is not production authentication.

### P10-Q10 Is tenant isolation implemented and tested?

Applicant institution scoping is implemented/tested across application/document/preview/report/review resources. Real tenant provisioning and production isolation remain unvalidated; officers have broad synthetic review scope.

### P10-Q11 Are document access and reviewer actions audited?

Reviewer writes, validation and exports append audit events. Source preview/download/extraction reads authorize but lack individual read events. This accountability gap is explicitly retained in the audit.

### P10-Q12 How are prompt injection and malicious documents handled?

No LLM/tool execution consumes document instructions; adversarial text remains inert. Active-PDF and budget guards constrain files. This does not substitute for malware inspection, OS sandboxing or future VLM injection testing.

### P10-Q13 How are retention and deletion handled?

Originals/history are retained. Automated retention/deletion, legal hold and production erasure are absent. No broad deletion was introduced because evidence preservation is required.

### P10-Q14 What happens when an external authority is unreachable?

Mock offline/timeout/unauthorized/malformed returns SOURCE_UNAVAILABLE and review, never live confirmation. Real-authority latency/retries are NOT MEASURED.

### P10-Q15 What is required for authorized AICTE production integration?

Authorized endpoints/credentials/agreement/consent, reviewed rules/amendments, real identity/tenant provisioning, trust roots, encryption/retention, parser isolation and independent security/usability testing. No actual AICTE, DigiLocker or issuer connection exists.

## PART 11 — IMPACT AND BENEFITS

### P11-Q1 Does the system reduce repetitive checking?

Synthetic predicates automate repeated checks, but human repetitive-work reduction is NOT MEASURED. Walkthrough and browser checks prove behavior/reachability, not percent workload savings.

### P11-Q2 How many distinct validation checks can it perform automatically?

Eleven active entries implement presence, validity, identity, year, intake, issuer, integrity and infrastructure referral. Rules may fire on multiple documents; entry count is not the count of independent legal requirements solved.

### P11-Q3 How long does it take to analyze an application?

Report extraction, cached-ingestion/validation and bounded HTTP end-to-end timing separately. Original mixed median is not scan responsiveness. Human review duration is NOT MEASURED.

### P11-Q4 Can findings be directly traced to source documents?

Yes. Page/box and record/source-attempt pointers are retained and structurally checked. Visible source association is browser-tested. Legal sufficiency and independent human comprehension are separate.

### P11-Q5 Can multiple discrepancies be identified in one workflow?

Yes. APP-DEMO-018 presents missing affidavit, expired NOC, intake mismatch and revision indicator with distinct evidence in one workflow. It never grants approval.

### P11-Q6 Does it reduce manual document navigation?

Automated replay removes the observed extra-scroll step after source selection. No independent human baseline measures total navigation effort/time; no productivity percentage is claimed.

### P11-Q7 Does it improve consistency of regulatory checks?

Deterministic checks apply the same selected simulation revision and retain it for replay. This establishes repeatable configured behavior, not legally correct regulatory interpretation.

### P11-Q8 Does it prioritize uncertain cases for human review?

Unresolved extraction/source/policy/infrastructure routes to review. The guide exposes uncertainty and workflow order. There is no empirically calibrated case-risk score or legal priority ranking.

### P11-Q9 Can its checks be updated when regulations change?

JSON packs/status revisions update simulation checks while retaining old snapshots. Authoritative amendment ingestion and official approval of interpretations remain incomplete.

### P11-Q10 What existing institutional workflows could it support following authorized integration?

After authorization/validation it could support preliminary document scrutiny, evidence preparation, clarification/rectification and officer review. Full statutory approval, real inspection and live portals remain external.

## PART 12 — INNOVATION AND DIFFERENTIATION

### P12-Q1 What makes REGULENS different from an OCR document scanner?

It converts fields into category/date-specific findings, evidence links and retained rule/run/reviewer history. That is more than OCR text acquisition; no competitive-product superiority study exists.

### P12-Q2 What makes it different from an ordinary rules engine?

It acquires evidence from actual files and preserves originals/geometry while connecting rule outcomes to records and human actions. The predicate engine itself is established deterministic technology, not a new algorithm.

### P12-Q3 What makes it different from a generic document chatbot?

It uses constrained findings, versioned rules, recorded source pointers and authorized local actions rather than free-form generated answers. No experimental generic-LLM comparison was run.

### P12-Q4 How does it combine extraction, evidence and regulatory reasoning?

Text/OCR supplies source-linked fields; predicates reconcile dates/declarations/history/mock issuer data; runs retain findings; humans record interpretation/corrections. Document understanding never establishes authenticity.

### P12-Q5 What is innovative about its verification workflow?

The strongest implementation contribution is the retained chain from discrepancy through original source, policy snapshot, mock-source uncertainty, human reason and later submission. It combines established methods; external novelty is unproved.

### P12-Q6 How is uncertainty managed?

UNKNOWN extraction/class, unavailable/unverifiable sources and uncovered policy remain explicit. Summary and preliminary states preserve human oversight. OCR scores are not authenticity probabilities.

### P12-Q7 How are findings made auditable?

Finding IDs link run/evidence/rule revision; review includes actor/reason/time; corrections preserve earlier interpretations; audit hashes and triggers constrain application edits. Filesystem administrators remain able to alter storage.

### P12-Q8 What makes the platform adaptable to changing regulations?

Versioned configurable simulation packs and category/date filtering retain historical decisions. Amendment precedence and authoritative interpretation remain missing; do not claim automatic legal understanding.

### P12-Q9 How much of the workflow is automated?

Automated: input guards, parsing, configured checks, mock comparisons, source pointers and export. Human category selection, legal applicability, interpretation, clarification and final authority remain. Full-workflow automation percentage is NOT MEASURED.

### P12-Q10 What human authority is deliberately preserved?

Humans inspect evidence, record reasons/dispositions, request correction and make legitimate institutional decisions. REGULENS neither grants statutory approval nor declares forgery. SIH26262 concerns broader workflow/monitoring; exact official wording remains pending accessible primary confirmation.

## Requirement and benchmark appendices

The full A-D requirement matrix, A-K benchmark scorecard, rule provenance, three demonstrations, risk matrix, theoretical comparisons and exact six-slide brief belong in [the evidence pack](SIH26261_PRESENTATION_EVIDENCE_PACK.md). Final verification must cover all bullet requirements as well as the 103 numbered questions.

## Reproduction and limits

Canonical project: `C:/Users/nrgen/.codex/scratch/Regulens`. There is no Git repository; commit is NOT AVAILABLE. Use `.runtime/overnight-20261026/BASELINE_SHA256.json`, the preserved source snapshot and frozen dataset manifests. Protocol: `docs/BENCHMARK_V2_PROTOCOL.md`. Values come from raw results, not charts.

No regulatory certification, genuine-forgery validity, real issuer integration, independent user efficiency, production security or publication novelty is claimed. Historical report/deck/ZIP artifacts remain unchanged.

## Current measured facts

Final V2 test: 95/96 readiness (baseline 75/96); 380/384 document classes; 2190/2684 strict field values. Read [the full A-K scorecard](SIH26261_BENCHMARK_SCORECARD.md) for denominators, negative results and exact commands. None is legal or genuine-forgery accuracy.

## Evidence by question group

| Questions | Source and executed evidence |
| --- | --- |
| P1 | backend/service.py and main.py; test_core.py; isolated12 browser workflows; implementation matrix in evidence pack |
| P3 | backend/{processing,service,db,main,issuer}.py; frontend source; architecture SVG/Mermaid; candidate source freeze |
| P4 | processing.py; MODEL_EXECUTION.json model hashes/call phases; parser tests; final document_predictions.jsonl |
| P5 | both corpus manifests/JSONL; DATASET_INVENTORY.json; frozen split/hash checks; regeneration record when available |
| P8 | POLICY_PROVENANCE.md; retained APH hash/inspected anchors; policies/demo_rules.json; active_rules and retained run snapshots |
| P10 | backend/main.py resource guards;20 original core tests including authorization/tenant/PDF negatives;42 total current backend tests; runtime measurement |
| P11 | final-test raw predictions; actual HTTP raw/summary; review-flow and pixel-regression RESULTS; no human participant study |
| P12 | source-linked review/correction/resubmission implementation; baseline/candidate evidence; six-slide brief and explicit external-validity limits |