# Definition of Done

The master specification is archived in MASTER_SPEC.md. This implementation targets its offline vertical slice first.

- [x] Two category-dependent checklists and persisted synthetic applications.
- [x] Real PDF/PNG/JPEG ingestion, embedded text, scan OCR and page-coordinate evidence.
- [x] Missing, expired, ID/year/intake mismatches; cautious integrity indicators.
- [x] Signed local mock registry, outage/mismatch/revoked paths and independent trust axes.
- [x] Server-enforced roles/tenant isolation, safe uploads and append-only application audit.
- [x] Queue -> evidence -> rule -> human action -> rectification -> JSON/PDF export.
- [x] Deterministic corpus, institution/template-disjoint holdout, measured baseline and ablations.
- [x] Functional browser screens, meaningful browser checks and screenshots.
- [x] Dynamic startup, clean-store smoke, reproducible instructions and gate scorecard.
- [x] Submission storyboard, diagrams, model/security/provenance/limitations documents.

Verified local slice: see TEST_RESULTS.xml, BROWSER_TEST_RESULTS.json, CLEAN_ROOM_RESULT.json and EXPERIMENTAL_RESULTS.md. This checklist does not waive the broader partial gates in COMPLETION_SCORECARD.md.

Known external dependencies: official SIH directory returned HTTP 403 on 2026-10-25. Deadline and full official wording need SPOC confirmation. No real issuer access is authorized. Source handbook interpretation is not regulatory validation.
