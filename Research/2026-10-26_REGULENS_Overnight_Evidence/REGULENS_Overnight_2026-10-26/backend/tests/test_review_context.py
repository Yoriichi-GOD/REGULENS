import copy
import pytest
from backend.review_context import build_context
from backend.service import active_rules

@pytest.fixture
def sample():
    pack={"label":"DEMO_INTERPRETATIONS","revision_hash":"frozen-old-hash","status":"ACTIVE","effective_from":"2024-04-01","valid_through":"2027-03-31","rules":[
      {"id":"EOA","predicate":"required_document","document_type":"EOA_LETTER","status":"ACTIVE","categories":["EOA_SELF_DISCLOSURE","INCREASE_IN_INTAKE"]},
      {"id":"AFF","predicate":"required_document","document_type":"AFFIDAVIT","status":"ACTIVE","categories":["EOA_SELF_DISCLOSURE","INCREASE_IN_INTAKE"]},
      {"id":"PLAN","predicate":"required_document","document_type":"FLOOR_PLAN","status":"ACTIVE","categories":["INCREASE_IN_INTAKE"]},
      {"id":"DRAFT","predicate":"required_document","document_type":"ACCREDITATION_CERTIFICATE","status":"DRAFT","categories":["EOA_SELF_DISCLOSURE"]}]}
    app={"id":"APP-TEST","category":"EOA_SELF_DISCLOSURE","reference_date":"2026-10-26","current_run":"RUN-1","record_documents":[]}
    docs=[{"id":"doc-eoa","type":"EOA_LETTER","active":True},{"id":"old-aff","type":"AFFIDAVIT","active":False}]
    run={"id":"RUN-1","at":"2026-10-26T00:00:00Z","rule_pack":copy.deepcopy(pack),"document_ids":["doc-eoa"]}
    findings=[{"id":"expired","outcome":"EXPIRED","message":"Expired NOC"},{"id":"unknown","outcome":"SOURCE_UNAVAILABLE","message":"Source cannot be reached"},{"id":"missing","outcome":"MISSING_DOCUMENT","message":"Affidavit missing"}]
    return app,docs,findings,[run],pack

def context(args):return build_context(*args,active_rules)

def test_missing_priority_is_explained_not_inferred_legal_risk(sample):
    c=context(sample);assert c["priorities"][0]["finding_id"]=="missing"
    assert "blocks preliminary completeness" in c["priorities"][0]["reason"]
    assert "not a legal severity or fraud ranking" in c["ranking_basis"]

def test_only_active_category_requirements_are_listed(sample):
    c=context(sample);assert [x["document_type"] for x in c["checklist"]]==["EOA_LETTER","AFFIDAVIT"]
    assert [x["state"] for x in c["checklist"]]==["SUBMITTED","MISSING"]

def test_historical_record_is_distinct_from_upload(sample):
    sample[0]["record_documents"]=["AFFIDAVIT"];c=context(sample)
    assert c["checklist"][1]["state"]=="MOCK_RECORD"
    assert c["checklist"][1]["document_ids"]==[]

def test_archived_run_retains_its_policy_after_admin_change(sample):
    sample[4]["revision_hash"]="new-policy-hash";sample[4]["rules"][1]["status"]="DRAFT"
    c=context(sample);assert c["policy_revision"]=="frozen-old-hash";assert len(c["checklist"])==2

def test_new_documents_make_old_findings_explicitly_stale(sample):
    sample[1].append({"id":"new-aff","type":"AFFIDAVIT","active":True})
    c=context(sample);assert c["evidence_changed_since_run"] is True;assert c["checklist"][1]["state"]=="SUBMITTED"
    assert len(sample[2])==3

def test_uncertainty_is_summarized_separately(sample):
    c=context(sample);assert c["uncertainties"]==[{"finding_id":"unknown","outcome":"SOURCE_UNAVAILABLE","message":"Source cannot be reached"}]

def test_out_of_range_draft_has_no_required_rule_claim(sample):
    sample[0]["current_run"]=None;sample[0]["reference_date"]="2029-01-01";sample[3].clear()
    c=context(sample);assert not c["checklist_available"];assert c["checklist"]==[]

def test_context_build_does_not_mutate_evidence(sample):
    before=copy.deepcopy(sample);context(sample);assert sample==before
