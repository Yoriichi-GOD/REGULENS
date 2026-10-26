import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend import db,service
from backend.processing import extract
from scripts.generate_benchmark import document_bytes,generate

def seed():
    db.init();service.load_pack();root=db.ROOT/"data/generated"
    if not (root/"manifest.json").exists(): generate(root)
    apps=[json.loads(x) for x in (root/"applications.jsonl").read_text().splitlines()]
    docs=[json.loads(x) for x in (root/"documents.jsonl").read_text().splitlines()]
    selected=[(0,"APP-DEMO-001"),(3,"APP-DEMO-018"),(15,"APP-DEMO-027"),(9,"APP-DEMO-032"),(1,"APP-DEMO-041"),(12,"APP-DEMO-046")]
    for index,id in selected:
        if db.get("applications",id): continue
        a=apps[index];app=service.create_application(a["institution_name"],a["category"],a["declared_fields"]["approved_intake"],institution_id=a["institution_id"],id=id,source_mode=a["source_mode"],registry=a["registry"],record_documents=a["record_documents"])
        if index==3:
            app["declared_fields"]["approved_intake"]=180;db.put("applications",app,institution_id=app["institution_id"])
        for d in [d for d in docs if d["application_id"]==a["id"]]:
            if index==3 and d["type"]=="AFFIDAVIT": continue
            path=root/d["path"]
            service.ingest(app,path.name,path.read_bytes(),d["type"],"dataset-seeder",extraction=extract(path))
        if index==3:
            f={"institution_id":a["institution_id"],"institution_name":a["institution_name"],"academic_year":"2026-27","approved_intake":120,"valid_through":"2027-08-31","reference":"SYN-REVISION-018","programme":"Computer Engineering"}
            data,_,_=document_bytes("ACCREDITATION_CERTIFICATE",f,2,"CORRECTION PENDING - issuer confirmation requested.")
            p=db.ROOT/".runtime/revision.pdf";p.parent.mkdir(exist_ok=True);p.write_bytes(data)
            app["registry"][f["reference"]]=f;db.put("applications",app,institution_id=app["institution_id"])
            service.ingest(app,"revision-certificate.pdf",data,"ACCREDITATION_CERTIFICATE","dataset-seeder",replace=True,extraction=extract(p))
        result=service.validate(app,"dataset-seeder")
        print(id,result["application"]["readiness"],len(result["findings"]))

if __name__=="__main__": seed()
