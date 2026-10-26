import io
import json
import os
import secrets
import time
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

import pymupdf as fitz
from fastapi import Depends, FastAPI, File, Form, HTTPException, Request, Response, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel, Field
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from xml.sax.saxutils import escape

from backend import db, service

db.init()
service.load_pack()
app=FastAPI(title="REGULENS · Synthetic scrutiny API",version="0.1.0")
app.add_middleware(TrustedHostMiddleware,allowed_hosts=["127.0.0.1","localhost","testserver"])
ROLES={"officer","policy_admin","auditor","applicant","demo"}

@app.middleware("http")
async def security_headers(request,call_next):
    origin=request.headers.get("origin")
    if request.method not in {"GET","HEAD","OPTIONS"} and origin and urlparse(origin).hostname not in {"127.0.0.1","localhost"}:
        return JSONResponse({"code":"ORIGIN_DENIED","detail":"Local demo accepts same-device requests only"},status_code=403)
    response=await call_next(request)
    response.headers.update({"X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer","X-Frame-Options":"SAMEORIGIN","Cache-Control":"no-store"})
    return response

@app.exception_handler(HTTPException)
async def problem(request,exc):
    return JSONResponse({"type":"about:blank","code":f"HTTP_{exc.status_code}","detail":exc.detail,"status":exc.status_code,"request_id":db.uid("req"),"retryable":exc.status_code>=500},status_code=exc.status_code)

def identity(request: Request):
    token=request.headers.get("authorization","").removeprefix("Bearer ") or request.cookies.get("regulens_session","")
    user=db.get("sessions",token) if token else None
    if not user or user.get("expires_at",0)<time.time():
        raise HTTPException(401,"Choose a local synthetic demo identity first")
    return user

def require(user,*roles):
    if user["role"] not in roles:
        raise HTTPException(403,"This identity does not have permission for that operation")

def get_app(id,user):
    a=db.get("applications",id)
    if not a:
        raise HTTPException(404,"Application not found")
    if user["role"]=="applicant" and a["institution_id"]!=user.get("institution_id"):
        raise HTTPException(403,"Application belongs to another institution")
    return a

def get_doc(id,user):
    d=db.get("documents",id)
    if not d:
        raise HTTPException(404,"Document not found")
    get_app(d["application_id"],user)
    return d

class Login(BaseModel):
    role: str="officer"
    institution_id: str|None=None

@app.post("/api/v1/demo/session")
def session(data:Login,response:Response):
    if data.role not in ROLES:
        raise HTTPException(422,"Unknown demo role")
    if data.role=="applicant" and not data.institution_id:
        apps=db.all_items("applications")
        data.institution_id=apps[0]["institution_id"] if apps else "SYN-NEW-APPLICANT"
    token=secrets.token_urlsafe(32)
    user={"id":token,"role":data.role,"name":{"officer":"Meera Rao","policy_admin":"Dev Shah","auditor":"Asha Sen","applicant":"Institution applicant","demo":"Demo visitor"}[data.role],"institution_id":data.institution_id,"mode":"SYNTHETIC_LOCAL_DEMO","expires_at":time.time()+8*3600}
    db.put("sessions",user)
    response.set_cookie("regulens_session",token,httponly=True,samesite="strict",max_age=8*3600)
    db.audit(user["name"],"demo.identity.selected",role=data.role)
    return {"token":token,**user}

@app.get("/health/live")
@app.get("/api/v1/health/live")
def live(): return {"status":"ok"}

@app.get("/health/ready")
@app.get("/api/v1/health/ready")
def ready():
    db.all_items("applications")
    return {"status":"ready","storage":"sqlite","mode":"SYNTHETIC_LOCAL_DEMO"}

@app.get("/api/v1/version")
def version(): return {"version":"0.1.0","problem":"SIH26261","mode":"SYNTHETIC_LOCAL_DEMO"}

@app.get("/api/v1/capabilities")
def capabilities(): return {"embedded_text":True,"scan_ocr":"RapidOCR / ONNX CPU","live_issuer":False,"pdf_signature_validation":False,"mock_response_hmac":True,"official_approval":False,"max_upload_mib":15,"max_pages":25,"parser_timeout_seconds":75,"roles":sorted(ROLES),"human_time_saved":"NOT_MEASURED","cloud_processing":False}

@app.get("/api/v1/me")
def me(user=Depends(identity)): return user

@app.get("/api/v1/applications")
def applications(q:str="",category:str="",status:str="",year:str="",page:int=1,limit:int=25,user=Depends(identity)):
    rows=[a for a in db.all_items("applications") if user["role"]!="applicant" or a["institution_id"]==user["institution_id"]]
    rows=[a for a in rows if q.lower() in (a["id"]+a["institution_name"]).lower() and (not category or a["category"]==category) and (not status or a["readiness"]==status) and (not year or a["academic_year"]==year)]
    rows.sort(key=lambda a:a["updated_at"],reverse=True)
    limit=max(1,min(limit,100));page=max(1,page)
    return {"items":rows[(page-1)*limit:page*limit],"total":len(rows),"page":page,"limit":limit}

@app.get("/api/v1/summary")
def summary(user=Depends(identity)):
    rows=[a for a in db.all_items("applications") if user["role"]!="applicant" or a["institution_id"]==user["institution_id"]]
    counts={s:sum(a["readiness"]==s for a in rows) for s in ["PRELIMINARY_COMPLETE","INCOMPLETE","REQUIRES_REVIEW","NOT_YET_CHECKED"]}
    findings=[f for a in rows for f in service.detail(a)["findings"]]
    return {"applications":len(rows),"counts":counts,"findings":len(findings),"unreviewed":sum(not f["reviewer_disposition"] for f in findings),"source_unavailable":sum(f["outcome"]=="SOURCE_UNAVAILABLE" for f in findings),"by_category":{c:sum(a["category"]==c for a in rows) for c in service.CATEGORIES},"by_finding":{k:sum(f["check_key"]==k for f in findings) for k in sorted({f["check_key"] for f in findings})}}

class NewApplication(BaseModel):
    institution_name:str=Field(min_length=3,max_length=120)
    category:str="EOA_SELF_DISCLOSURE"
    approved_intake:int=Field(default=120,ge=1,le=10000)

@app.post("/api/v1/applications")
def create(data:NewApplication,user=Depends(identity)):
    require(user,"officer","policy_admin","applicant")
    if data.category not in service.CATEGORIES: raise HTTPException(422,"Unsupported category")
    return service.create_application(data.institution_name,data.category,data.approved_intake,institution_id=user.get("institution_id") if user["role"]=="applicant" else None)

@app.get("/api/v1/applications/{id}")
def application(id:str,user=Depends(identity)): return service.detail(get_app(id,user))

@app.post("/api/v1/applications/{id}/documents")
async def upload(id:str,file:UploadFile=File(...),document_type:str=Form(...),replace:bool=Form(False),user=Depends(identity)):
    a=get_app(id,user);require(user,"officer","policy_admin","applicant")
    if document_type not in service.DOC_TYPES: raise HTTPException(422,"Unknown document type")
    content=await file.read(15*1024*1024+1)
    try: return service.ingest(a,file.filename or "upload",content,document_type,user["name"],replace)
    except ValueError as e: raise HTTPException(422,str(e)) from None

@app.get("/api/v1/applications/{id}/documents")
def documents(id:str,user=Depends(identity)):
    get_app(id,user);return db.all_items("documents",application_id=id)

@app.get("/api/v1/documents/{id}/download")
def download(id:str,user=Depends(identity)):
    d=get_doc(id,user)
    return FileResponse(db.store_dir()/"blobs"/d["sha256"],media_type=d["mime"],filename=d["original_name"])

@app.get("/api/v1/documents/{id}/pages/{page}/preview")
def preview(id:str,page:int,user=Depends(identity)):
    d=get_doc(id,user)
    if page<1 or page>d["pages"]: raise HTTPException(404,"Page not found")
    blob=db.store_dir()/"blobs"/d["sha256"]
    if d["mime"]!="application/pdf": return FileResponse(blob,media_type=d["mime"])
    with fitz.open(blob) as pdf:
        pix=pdf[page-1].get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False)
        return Response(pix.tobytes("png"),media_type="image/png")

@app.get("/api/v1/documents/{id}/extractions")
def extraction(id:str,user=Depends(identity)): return get_doc(id,user)["extraction"]

class Correction(BaseModel):
    field_key:str
    value:str=Field(min_length=1,max_length=160)
    reason:str=Field(min_length=10,max_length=2000)

@app.post("/api/v1/documents/{id}/corrections")
def correct_field(id:str,data:Correction,user=Depends(identity)):
    require(user,"officer","policy_admin")
    d=get_doc(id,user);a=get_app(d["application_id"],user)
    f=next((f for f in d["extraction"]["fields"] if f["field_key"]==data.field_key),None)
    if not f: raise HTTPException(404,"Only an existing extracted field can be corrected; inspect the original")
    value=data.value
    if data.field_key=="approved_intake":
        try:
            value=int(value)
            if not 1<=value<=10000:raise ValueError()
        except ValueError:raise HTTPException(422,"Intake must be an integer from 1 through 10000") from None
    prior=json.loads(json.dumps(d["extraction"]))
    d.setdefault("extraction_versions",[]).append({"snapshot":prior,"at":db.now(),"actor":user["name"],"reason":data.reason})
    f.update(raw_value=f.get("raw_value",f["value"]),value=str(value),normalized_value=value,review_status="OFFICER_OVERRIDE",override_reason=data.reason,override_actor=user["name"],override_at=db.now())
    db.put("documents",d,application_id=a["id"])
    db.audit(user["name"],"extraction.corrected",a["id"],document_id=id,field_key=data.field_key,previous=prior,current=d["extraction"],reason=data.reason)
    return service.validate(a,user["name"])

class Validation(BaseModel):
    source_mode:str|None=None

@app.post("/api/v1/applications/{id}/validate")
def validate(id:str,data:Validation,user=Depends(identity)):
    a=get_app(id,user);require(user,"officer","policy_admin")
    if data.source_mode not in {None,"valid","offline","timeout","mismatch","revoked","unauthorized","malformed"}: raise HTTPException(422,"Unknown mock mode")
    return service.validate(a,user["name"],data.source_mode)

@app.get("/api/v1/applications/{id}/findings")
def findings(id:str,user=Depends(identity)): return service.detail(get_app(id,user))["findings"]

class Review(BaseModel):
    disposition:str
    reason:str=Field(min_length=5,max_length=2000)

@app.post("/api/v1/findings/{id}/review")
def review(id:str,data:Review,user=Depends(identity)):
    require(user,"officer","policy_admin")
    f=db.get("findings",id)
    if not f: raise HTTPException(404,"Finding not found")
    get_app(f["application_id"],user)
    if data.disposition not in {"ACKNOWLEDGED","REQUEST_CLARIFICATION","DISMISSED_WITH_REASON"}: raise HTTPException(422,"No statutory decisions are supported")
    action={"id":db.uid("review"),"application_id":f["application_id"],"finding_id":id,"actor":user["name"],"at":db.now(),"previous":f["reviewer_disposition"],**data.model_dump()}
    db.put("reviews",action,application_id=f["application_id"])
    f["reviewer_disposition"]=action;db.put("findings",f,application_id=f["application_id"])
    db.audit(user["name"],"reviewer.action",f["application_id"],review=action)
    return f

class Rectification(BaseModel):
    reason:str=Field(min_length=5,max_length=2000)

@app.post("/api/v1/applications/{id}/rectification-request")
def rectify(id:str,data:Rectification,user=Depends(identity)):
    a=get_app(id,user);require(user,"officer","policy_admin")
    a["state"]="RECTIFICATION_REQUESTED";a["rectification_reason"]=data.reason
    db.put("applications",a,institution_id=a["institution_id"]);db.audit(user["name"],"rectification.requested",id,reason=data.reason)
    return a

@app.post("/api/v1/applications/{id}/resubmit")
def resubmit(id:str,user=Depends(identity)):
    a=get_app(id,user);require(user,"applicant","officer","policy_admin")
    if a["state"]!="RECTIFICATION_REQUESTED": raise HTTPException(409,"Request rectification before opening a new submission version")
    a.update(state="RESUBMITTED",submission_version=a["submission_version"]+1)
    db.put("applications",a,institution_id=a["institution_id"]);db.audit(user["name"],"application.resubmitted",id,version=a["submission_version"])
    return a

@app.get("/api/v1/verification/attempts")
def attempts(user=Depends(identity)):
    require(user,"officer","policy_admin","auditor","demo")
    return db.all_items("verifications")[-150:][::-1]

@app.get("/api/v1/verification/attempts/{id}")
def attempt(id:str,user=Depends(identity)):
    v=db.get("verifications",id)
    if not v: raise HTTPException(404,"Attempt not found")
    get_app(v["application_id"],user);return v

@app.get("/api/v1/rulepacks")
def packs(user=Depends(identity)): return [service.load_pack()]

class RuleChange(BaseModel):
    rule_id:str
    status:str
    reason:str=Field(min_length=10)

@app.post("/api/v1/rulepacks/{id}/activate")
def change_rule(id:str,data:RuleChange,user=Depends(identity)):
    require(user,"policy_admin")
    p=service.load_pack()
    if id!=p["id"]: raise HTTPException(404,"Rule pack not found")
    if data.status not in {"ACTIVE","DRAFT","SUPERSEDED"}: raise HTTPException(422,"Invalid rule status")
    r=next((r for r in p["rules"] if r["id"]==data.rule_id),None)
    if not r: raise HTTPException(404,"Rule not found")
    previous=json.loads(json.dumps(p));r["status"]=data.status;p["version"]+=1
    import hashlib
    p["revision_hash"]=hashlib.sha256(json.dumps(p,sort_keys=True).encode()).hexdigest()
    p["verified_by"]=user["name"]+" · simulation only";p["verified_at"]=db.now()
    db.put("rulepacks",p);db.audit(user["name"],"rulepack.revised",previous=previous,current=p,reason=data.reason)
    return p

@app.get("/api/v1/audit-events")
def audit_events(application_id:str|None=None,user=Depends(identity)):
    if application_id: get_app(application_id,user)
    elif user["role"]=="applicant": raise HTTPException(403,"Choose an owned application")
    return db.events(application_id)

@app.get("/api/v1/applications/{id}/report.json")
def report_json(id:str,user=Depends(identity)):
    a=service.detail(get_app(id,user));db.audit(user["name"],"report.exported",id,format="JSON")
    return JSONResponse({"notice":"Preliminary validation only - no AICTE approval decision.","is_synthetic":True,"generated_at":db.now(),"application":a,"audit":db.events(id)},headers={"Content-Disposition":f'attachment; filename="{id}-audit.json"'})

@app.get("/api/v1/applications/{id}/report.pdf")
def report_pdf(id:str,user=Depends(identity)):
    a=service.detail(get_app(id,user));buffer=io.BytesIO();styles=getSampleStyleSheet()
    story=[Paragraph("REGULENS | SYNTHETIC DEMO",styles["Title"]),Paragraph("Preliminary validation only - no AICTE approval decision.",styles["Heading2"])]
    for line in [a["id"],a["institution_name"],a["category"],a["readiness"],"Generated: "+db.now(),"Rule pack: APH_DEMO_V1 / DEMO_INTERPRETATIONS","PDF cryptographic identity: not verified. Issuer responses: local mock only."]:
        story += [Paragraph(escape(line),styles["BodyText"]),Spacer(1,8)]
    for f in a["findings"]:
        story += [Paragraph(escape(f["outcome"]+" - "+f["message"]),styles["Heading3"]),Paragraph(escape("Rule: "+f["rule_ref"]["id"]+" | Observed: "+str(f["observed"])+" | Expected: "+str(f["expected"])),styles["BodyText"])]
        for ref in f["evidence_refs"]:
            story += [Paragraph(escape(json.dumps(ref)),styles["BodyText"])]
        story += [Paragraph(escape("Policy source: "+f["rule_ref"]["source"]["url"]),styles["BodyText"])]
    SimpleDocTemplate(buffer,title="REGULENS preliminary evidence report",author="REGULENS local demo",leftMargin=42,rightMargin=42).build(story)
    db.audit(user["name"],"report.exported",id,format="PDF")
    return Response(buffer.getvalue(),media_type="application/pdf",headers={"Content-Disposition":f'attachment; filename="{id}-report.pdf"'})

@app.get("/api/v1/benchmarks/runs")
def benchmark_runs(user=Depends(identity)):
    runs=[json.loads(p.read_text()) for p in sorted((db.ROOT/"benchmarks/results").glob("*/summary.json"),reverse=True)]
    return [r for r in runs if r.get("split")=="test"]

@app.post("/api/v1/benchmarks/run")
def benchmark_start(user=Depends(identity)):
    require(user,"policy_admin","officer")
    lock=db.ROOT/".runtime/benchmark.lock"
    lock.parent.mkdir(exist_ok=True)
    try: lock.open("x").close()
    except FileExistsError: raise HTTPException(409,"A benchmark is already running; inspect process/log before clearing stale lock") from None
    log=(db.ROOT/".runtime/benchmark.log").open("w")
    process=subprocess.Popen([sys.executable,"benchmarks/run.py","--suite","core","--dataset","data/generated","--split","test","--unlock"],cwd=db.ROOT,stdout=log,stderr=log)
    db.audit(user["name"],"benchmark.started",pid=process.pid)
    return {"status":"RUNNING","pid":process.pid}

@app.get("/api/v1/handbook")
def handbook(user=Depends(identity)):
    path=db.ROOT/"docs/sources/APH_2024_2027.pdf"
    if not path.exists(): raise HTTPException(404,"Source handbook unavailable locally")
    return FileResponse(path,media_type="application/pdf")

dist=db.ROOT/"frontend/dist"
if dist.exists():
    app.mount("/",StaticFiles(directory=dist,html=True),name="frontend")
