# REGULENS review-task walkthrough — 25 October 2026

Method: expert cognitive walkthrough of the live in-app browser, using synthetic case APP-DEMO-018. The evaluator built and already knew this app. This is not a novice user study; no human completion time or success rate was measured. No site implementation change, saved officer review or recorded rectification request was made.

Task: identify the first issue, explain uncertainty, open supporting evidence, and identify the appropriate next action.

| Step | Result | Direct observation |
|---|---|---|
| Identify first listed issue | PASS | The initial card clearly identifies a missing affidavit under the simulation checklist. The screen does not explain why this is the highest-priority issue; first listed and highest priority remain different claims. |
| Explain uncertainty | PASS after inspection | The later anomaly card says a correction is pending and issuer confirmation is needed. The certificate highlights that exact statement. The rule dialog discloses unvalidated official applicability. These distinctions require reading individual cards/dialogs. |
| Open supporting source | PARTIAL | The expiry link opens the correct NOC and highlights 2026-09-30, compared with 2026-10-25. The anomaly opens revision-certificate.pdf. The missing-affidavit Application record instead opens raw JSON without the required/submitted document inventory. Opening a lower finding leaves the original source above the viewport, requiring a manual page scroll. |
| Identify next action | PARTIAL | Request rectification opens the appropriate evidence-request form. Review opens a separate disposition form with raw ACKNOWLEDGED / REQUEST_CLARIFICATION / DISMISSED_WITH_REASON options. The screen does not directly explain the relation between those paths or recommend a finding-specific next step. Both forms were closed without saving. |

Conclusion: the necessary evidence and action mechanisms are present. The current screen does not establish clear priority or make the full task self-evident. The test found content and navigation gaps alongside the uniform colour emphasis.

Recommended sequence, still unimplemented: (1) concise priority/reason and unresolved-check summary, (2) readable checklist evidence for a missing item, (3) visible association between selected finding and source, (4) plain-language action guidance, then (5) restrained semantic colour emphasis. Preserve the Pixel Noir identity and the separation between preliminary checks and official decisions.

The three inspected frontend source files match the preceding delivery archive byte for byte. Exact observations, caveats and source checks are recorded in RESULTS.json. Screens were inspected live through browser screenshots and accessibility snapshots. A first-time reviewer study remains necessary to establish actual discoverability and task completion time.
