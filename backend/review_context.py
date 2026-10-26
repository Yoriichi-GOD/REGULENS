"""Read-only explanations of an existing scrutiny run; no new regulatory decisions."""


def build_context(application, documents, findings, runs, fallback_pack, select_rules):
    run = next((r for r in runs if r["id"] == application.get("current_run")), None)
    pack = run["rule_pack"] if run else fallback_pack
    rules = select_rules(application, pack)
    active = [d for d in documents if d["active"]]
    required = [r for r in rules if r["predicate"] == "required_document"]
    checklist = []
    for rule in required:
        kind = rule["document_type"]
        submitted = [d for d in active if d["type"] == kind]
        recorded = kind in application.get("record_documents", [])
        checklist.append({
            "document_type": kind, "required_by": rule["id"],
            "state": "SUBMITTED" if submitted else "MOCK_RECORD" if recorded else "MISSING",
            "document_ids": [d["id"] for d in submitted],
            "basis": "Active category-specific simulation checklist; official applicability is unvalidated",
            "category": application["category"], "policy_revision": pack["revision_hash"],
            "authority": pack["label"],
        })
    order = {"MISSING_DOCUMENT": 0, "MISMATCH_DETECTED": 1, "EXPIRED": 1, "YEAR_REVIEW_REQUIRED": 1,
             "RULE_SOURCE_REVIEW_REQUIRED": 2, "EXTRACTION_INCONCLUSIVE": 2,
             "SOURCE_UNAVAILABLE": 2, "SOURCE_NOT_AUTHORIZED": 2, "POTENTIAL_ANOMALY": 2}
    ranked = sorted(enumerate(findings), key=lambda pair: (order.get(pair[1]["outcome"], 3), pair[0]))
    priorities = []
    for _, finding in ranked:
        outcome = finding["outcome"]
        if outcome == "MISSING_DOCUMENT":
            reason = "Missing evidence blocks preliminary completeness under the selected simulation checklist. Inspect the checklist before requesting it."
            action = "Request the missing evidence"; tone = "missing"
        elif outcome in {"EXPIRED", "MISMATCH_DETECTED", "YEAR_REVIEW_REQUIRED"}:
            reason = "A submitted value conflicts with the reference date or available record. Compare both sources before recording an interpretation."
            action = "Compare the source values"; tone = "discrepancy"
        else:
            reason = "The available evidence does not resolve this check. Inspect its limits and record what still requires confirmation."
            action = "Inspect the unresolved check"; tone = "uncertain"
        priorities.append({"finding_id": finding["id"], "reason": reason, "action": action, "tone": tone})
    uncertain = [f for f in findings if f["outcome"] in {
        "SOURCE_UNAVAILABLE", "SOURCE_NOT_AUTHORIZED", "NOT_VERIFIABLE_WITH_AVAILABLE_EVIDENCE", "SIGNATURE_INVALID", "EXTRACTION_INCONCLUSIVE",
        "MANUAL_REVIEW_REQUIRED", "POTENTIAL_ANOMALY", "RULE_SOURCE_REVIEW_REQUIRED",
        "PHYSICAL_INSPECTION_REQUIRED", "DOCUMENT_TYPE_REVIEW_REQUIRED"}]
    changed = bool(run and set(run.get("document_ids", [])) != {d["id"] for d in active})
    return {"checklist": checklist, "priorities": priorities,
            "uncertainties": [{"finding_id": f["id"], "outcome": f["outcome"], "message": f["message"]} for f in uncertain],
            "ranking_basis": "Workflow order: missing checklist evidence, conflicting values, then unresolved verification. This is not a legal severity or fraud ranking.",
            "policy_revision": pack["revision_hash"], "checklist_available": bool(rules),
            "run_id": run["id"] if run else None, "run_at": run.get("at") if run else None,
            "evidence_changed_since_run": changed,
            "review_notice": "Recording a finding review preserves its evidence and does not resolve the finding or grant approval. A rectification request asks for missing or corrected evidence in the local workflow."}
