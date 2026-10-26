# Reproducible demo cases

APP-DEMO-001: consistent EoA evidence with fictional source references. Expected and seeded result: PRELIMINARY_COMPLETE, zero findings. The UI explicitly states that this does not grant approval. Run /validate to reproduce.

APP-DEMO-018: three active documents and four current findings: missing affidavit (application pointer), expired NOC (valid_through source box), declared intake 180 vs mock prior 120 (application + PDF + historical record), and a correction-pending certificate phrase (source box). Expected INCOMPLETE because the simulation checklist lacks required evidence. Source matching remains independent. Screenshot: assets/screenshots/03-workbench-expiry.png.

APP-DEMO-027: four documents with offline mock issuer. Expected and seeded result: REQUIRES_REVIEW with four SOURCE_UNAVAILABLE findings, not counterfeit or verified. Browser acceptance retries a separate case through outage/valid modes and records the source attempts.

APP-DEMO-032: proposed increase has a different checklist and inspection referral. A proposed intake increase is contextual follow-up, not misconduct. Submitted floor plan cannot establish actual facilities. Screenshot: assets/screenshots/06-infrastructure.png.

APP-DEMO-046: one affidavit is a real PNG scan. Actual RapidOCR output and coordinates can be inspected through Document intelligence. Original files remain unchanged when an officer records an interpretation correction.

The browser acceptance test creates an additional synthetic application to demonstrate upload/rectification and retains it as audit evidence. Overview totals therefore derive from the current database rather than assuming six forever. Fresh-store seed always starts with six.
