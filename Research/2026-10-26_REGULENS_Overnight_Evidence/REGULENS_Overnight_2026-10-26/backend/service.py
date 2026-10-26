import hashlib
import json
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

from backend import db
from backend.issuer import MockIssuer

CATEGORIES = ["EOA_SELF_DISCLOSURE", "INCREASE_IN_INTAKE"]
DOC_TYPES = ["EOA_LETTER", "AFFIDAVIT", "NOC", "ACCREDITATION_CERTIFICATE", "FLOOR_PLAN", "OTHER"]

def load_pack():
    pack = db.get("rulepacks", "APH_DEMO_V1")
    if not pack:
        pack = json.loads((db.ROOT / "policies/demo_rules.json").read_text())
        pack["revision_hash"] = hashlib.sha256(json.dumps(pack,sort_keys=True).encode()).hexdigest()
        db.put("rulepacks", pack)
    return pack

def active_rules(app, pack=None):
    pack = pack or load_pack()
    when = app["reference_date"]
    if pack["status"]!="ACTIVE" or not pack["effective_from"]<=when<=pack["valid_through"]:
        return []
    return [r for r in pack["rules"] if r["status"]=="ACTIVE" and app["category"] in r["categories"]]

def create_application(name, category, intake=120, institution_id=None, id=None, **extra):
    inst_id = institution_id or db.uid("SYN-INST").upper()
    inst = {"id":inst_id,"institution_name":name,"institution_type":"SELF_FINANCING","jurisdiction":"Synthetic / India","is_synthetic":True}
    db.put("institutions", inst)
    app = {"id":id or db.uid("APP"),"institution_id":inst_id,"institution_name":name,"category":category,"academic_year":"2026-27","reference_date":"2026-10-25","declared_fields":{"approved_intake":intake,"programme":"Computer Engineering"},"submission_version":1,"state":"DRAFT","readiness":"NOT_YET_CHECKED","created_at":db.now(),"updated_at":db.now(),"assigned_officer":"Meera Rao · demo identity","source_mode":"valid","registry":{},"record_documents":[],"is_synthetic":True,**extra}
    db.put("applications",app,institution_id=inst_id)
    record = {"id":f"record_{app['id']}","institution_id":inst_id,"source":"MOCK_HISTORICAL_APPROVAL","approved_intake":120,"academic_year":"2025-26","ter_payment_status":"PAID_IN_DEMO_LEDGER","authorization":"SYNTHETIC_LOCAL_ONLY"}
    db.put("records",record,institution_id=inst_id)
    db.audit("demo-applicant","application.created",app["id"],category=category)
    return app

def ingest(app, name, content, kind, actor, replace=False, extraction=None):
    suffix = Path(name).suffix.lower()
    mime = "application/pdf" if content.startswith(b"%PDF-") else "image/png" if content.startswith(b"\x89PNG\r\n\x1a\n") else "image/jpeg" if content.startswith(b"\xff\xd8\xff") else None
    expected = {".pdf":"application/pdf",".png":"image/png",".jpg":"image/jpeg",".jpeg":"image/jpeg"}
    if not mime or expected.get(suffix)!=mime:
        raise ValueError("File extension and PDF/PNG/JPEG magic bytes must agree")
    if not 0<len(content)<=15*1024*1024:
        raise ValueError("File must be nonempty and at most 15 MiB")
    digest = hashlib.sha256(content).hexdigest()
    directory = db.store_dir()/"blobs"
    directory.mkdir(exist_ok=True)
    path = directory/digest
    if not path.exists():
        path.write_bytes(content)
    if extraction is None:
        try:
            completed = subprocess.run([sys.executable,"-m","backend.processing",str(path)],cwd=db.ROOT,capture_output=True,text=True,timeout=75)
            extraction = json.loads(completed.stdout)
            if completed.returncode or "error" in extraction:
                raise ValueError(extraction.get("error","Parser failed"))
        except subprocess.TimeoutExpired:
            raise ValueError("Document parser exceeded the 75-second limit") from None
    if replace:
        for old in db.all_items("documents",application_id=app["id"]):
            if old["type"]==kind and old["active"]:
                old["active"]=False
                db.put("documents",old,application_id=app["id"])
    doc = {"id":db.uid("doc"),"application_id":app["id"],"type":kind,"original_name":Path(name).name[:150],"sha256":digest,"mime":mime,"pages":len(extraction["pages"]),"version":app["submission_version"],"active":True,"uploader":actor,"created_at":db.now(),"extraction":extraction}
    db.put("documents",doc,application_id=app["id"])
    app.update(state="UPLOADED" if app["state"]=="DRAFT" else app["state"],updated_at=db.now())
    db.put("applications",app,institution_id=app["institution_id"])
    db.audit(actor,"document.parsed",app["id"],document_id=doc["id"],sha256=digest,engine=[p["engine"] for p in extraction["pages"]],replace=replace)
    return doc

def field(doc, key):
    return next((f for f in doc["extraction"]["fields"] if f["field_key"]==key),None)

def document_ref(doc, key=None):
    f = field(doc,key) if key else None
    return {"kind":"DOCUMENT_FIELD" if f else "DOCUMENT","document_id":doc["id"],"page":f["page"] if f else 1,"bbox_norm":f["bbox_norm"] if f else [0.08,0.08,0.92,0.22],"field_key":key,"value":f["normalized_value"] if f else None,"interpretation":f.get("review_status") if f else None,"original_value":f.get("raw_value") if f else None}

def date_value(value):
    if "/" in value:
        return datetime.strptime(value,"%d/%m/%Y").date()
    return date.fromisoformat(value)

def validate(app, actor="system", source_mode=None, no_source=False, no_policy_filter=False):
    docs = [d for d in db.all_items("documents",application_id=app["id"]) if d["active"]]
    pack = load_pack()
    rules = active_rules(app,pack)
    if no_policy_filter:
        rules = [r for r in pack["rules"] if r["status"]=="ACTIVE"]
    run_id = db.uid("run")
    findings, attempts = [], []
    records = db.all_items("records",institution_id=app["institution_id"])
    record = records[0]
    app_ref = {"kind":"APPLICATION","application_id":app["id"],"submission_version":app["submission_version"],"declared_fields":app["declared_fields"],"institution_id":app["institution_id"]}
    def add(rule, outcome, refs, observed=None, expected=None, message=None):
        findings.append({"id":db.uid("finding"),"application_id":app["id"],"run_id":run_id,"check_key":rule["predicate"],"outcome":outcome,"severity":rule["severity"],"message":message or rule["message"],"observed":observed,"expected":expected,"evidence_refs":refs,"rule_ref":{"id":rule["id"],"status":"DEMO_INTERPRETATION","pack_id":pack["id"],"revision_hash":pack["revision_hash"],"source":pack["source"]},"reviewer_disposition":None,"created_at":db.now(),"suggested_action":"Inspect evidence and request clarification; no statutory decision"})
    if not rules:
        add({"id":"POLICY_APPLICABILITY_GUARD","predicate":"policy","severity":"REVIEW_REQUIRED"},"RULE_SOURCE_REVIEW_REQUIRED",[app_ref],app["reference_date"],"Applicable reviewed simulation pack","No applicable active rule pack covers this reference date. An official must resolve policy applicability.")
    for rule in rules:
        pred=rule["predicate"]
        if pred=="required_document":
            kind=rule["document_type"]
            if not any(d["type"]==kind for d in docs) and kind not in app.get("record_documents",[]):
                add(rule,"MISSING_DOCUMENT",[app_ref],observed="Not submitted or in mock record",expected=kind)
        elif pred=="intake" and app["declared_fields"].get("approved_intake")!=record["approved_intake"]:
            eo=next((d for d in docs if d["type"]=="EOA_LETTER"),None)
            refs=[app_ref,{"kind":"RECORD","record_id":record["id"]}]
            if eo:
                refs.insert(0,document_ref(eo,"approved_intake"))
            add(rule,"INTAKE_CHANGE_REQUIRES_REVIEW" if app["category"]=="INCREASE_IN_INTAKE" else "MISMATCH_DETECTED",refs,observed=app["declared_fields"].get("approved_intake"),expected=record["approved_intake"],message="Proposed intake increase needs contextual scrutiny; a change request is not misconduct." if app["category"]=="INCREASE_IN_INTAKE" else None)
        elif pred in ("expiry","identity","year","integrity"):
            for doc in docs:
                if pred=="expiry" and (f:=field(doc,"valid_through")):
                    try:
                        if date_value(str(f["normalized_value"]))<date.fromisoformat(app["reference_date"]):
                            add(rule,"EXPIRED",[document_ref(doc,"valid_through"),app_ref],f["value"],app["reference_date"])
                    except ValueError:
                        add(rule,"MANUAL_REVIEW_REQUIRED",[document_ref(doc,"valid_through")],f["value"],"Unambiguous valid date")
                elif pred=="identity" and (f:=field(doc,"institution_id")) and f["value"]!=app["institution_id"]:
                    add(rule,"MISMATCH_DETECTED",[document_ref(doc,"institution_id"),app_ref],f["value"],app["institution_id"])
                elif pred=="year" and doc["type"]=="EOA_LETTER" and (f:=field(doc,"academic_year")) and f["value"]!=app["academic_year"]:
                    add(rule,"YEAR_REVIEW_REQUIRED",[document_ref(doc,"academic_year"),app_ref],f["value"],app["academic_year"])
                elif pred=="integrity":
                    actual_class=doc["extraction"]["classification"]
                    if actual_class not in {"UNKNOWN",doc["type"]} and doc["type"]!="OTHER":
                        add(rule,"DOCUMENT_TYPE_REVIEW_REQUIRED",[document_ref(doc)],actual_class,doc["type"],"Extracted heading differs from the submitted document class; inspect the original before accepting the checklist item.")
                    for signal in doc["extraction"].get("signals",[]):
                        add(rule,"POTENTIAL_ANOMALY",[{**document_ref(doc),"bbox_norm":signal["evidence"]["bbox_norm"],"page":signal["evidence"]["page"]}],signal, "Issuer confirmation",signal["reason"])
                    if any(other["sha256"]==doc["sha256"] and other["id"]<doc["id"] for other in docs):
                        add(rule,"DUPLICATE_INPUT",[document_ref(doc)],doc["sha256"],"Distinct evidence","Exact duplicate input; reuse alone is not evidence of forgery.")
                    critical={"institution_id","reference"} | ({"academic_year","approved_intake"} if doc["type"]=="EOA_LETTER" else set())
                    missing=critical-{f["field_key"] for f in doc["extraction"]["fields"]}
                    if doc["extraction"]["quality"]!="READABLE" or missing:
                        add(rule,"EXTRACTION_INCONCLUSIVE",[document_ref(doc)],sorted(missing), "Readable critical fields", "Critical fields could not be reliably extracted; officer inspection is required.")
        elif pred=="issuer" and not no_source:
            for doc in docs:
                ref=field(doc,"reference")
                if not ref or doc["type"]=="FLOOR_PLAN":
                    continue
                declared={f["field_key"]:f["normalized_value"] for f in doc["extraction"]["fields"] if f["field_key"] in {"institution_id","approved_intake","valid_through"}}
                result=MockIssuer().verify(reference=ref["value"],declared_fields=declared,mode=source_mode or app.get("source_mode","valid"),registry=app.get("registry",{}))
                result.update(id=db.uid("verify"),application_id=app["id"],document_id=doc["id"],run_id=run_id,request_hash=hashlib.sha256(json.dumps(declared,sort_keys=True).encode()).hexdigest())
                db.put("verifications",result,application_id=app["id"])
                attempts.append(result)
                db.audit(actor,"issuer_verification.completed",app["id"],attempt_id=result["id"],status=result["status"],live_or_mock="MOCK")
                if result["status"]!="MATCHED_IN_DEMO_REGISTRY":
                    add(rule,result["status"],[document_ref(doc,"reference"),{"kind":"VERIFICATION","attempt_id":result["id"]}],result["status"],"MATCHED_IN_DEMO_REGISTRY")
        elif pred=="infrastructure":
            plans=[d for d in docs if d["type"]=="FLOOR_PLAN"]
            if plans:
                add(rule,"PHYSICAL_INSPECTION_REQUIRED",[document_ref(plans[0])],"Submitted floor plan","Independent physical inspection")
    readiness="INCOMPLETE" if any(f["severity"]=="MISSING" for f in findings) else "REQUIRES_REVIEW" if findings else "PRELIMINARY_COMPLETE"
    for f in findings:
        db.put("findings",f,application_id=app["id"])
    run={"id":run_id,"application_id":app["id"],"at":db.now(),"rule_pack":pack,"applied_rules":[r["id"] for r in rules],"document_ids":[d["id"] for d in docs],"submission_version":app["submission_version"],"readiness":readiness,"finding_ids":[f["id"] for f in findings]}
    db.put("runs",run,application_id=app["id"])
    previous={f["check_key"]+":"+f["outcome"] for f in db.all_items("findings",application_id=app["id"]) if f["run_id"]==app.get("current_run")}
    current={f["check_key"]+":"+f["outcome"] for f in findings}
    app.update(readiness=readiness,state="PRELIMINARY_REVIEW_READY",current_run=run_id,findings_count=len(findings),documents_count=len(docs),updated_at=db.now(),delta={"resolved":sorted(previous-current),"added":sorted(current-previous)})
    db.put("applications",app,institution_id=app["institution_id"])
    db.audit(actor,"preliminary_review.completed",app["id"],run_id=run_id,readiness=readiness,findings=len(findings),rules=len(rules),delta=app["delta"])
    return {"application":app,"findings":findings,"verifications":attempts,"run":run}

def detail(app):
    docs=db.all_items("documents",application_id=app["id"])
    findings=[f for f in db.all_items("findings",application_id=app["id"]) if f["run_id"]==app.get("current_run")]
    from backend.review_context import build_context
    runs = db.all_items("runs",application_id=app["id"])
    context = build_context(app, docs, findings, runs, load_pack(), active_rules)
    return {**app,"documents":docs,"findings":findings,"records":db.all_items("records",institution_id=app["institution_id"]),"verifications":[v for v in db.all_items("verifications",application_id=app["id"]) if v["run_id"]==app.get("current_run")],"runs":runs,"review_context":context}
