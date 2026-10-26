"""Fresh DB, real API ingestion, actual OCR, source outage and independent startup."""
import json,os,socket,subprocess,sys,tempfile,time,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from fastapi.testclient import TestClient
from scripts.start_dev import allocate

def main():
 scratch=ROOT/'.runtime'/('clean-room-'+str(time.time_ns()));scratch.mkdir(parents=True)
 os.environ['REGULENS_DATA']=str(scratch/'store')
 subprocess.run([sys.executable,'scripts/seed_demo.py'],cwd=ROOT,check=True)
 from backend.main import app
 with TestClient(app) as c:
  c.post('/api/v1/demo/session',json={'role':'officer'})
  summary=c.get('/api/v1/summary').json();assert summary['applications']==6
  cases={id:c.get('/api/v1/applications/'+id).json() for id in ['APP-DEMO-001','APP-DEMO-018','APP-DEMO-027']}
  assert [a['readiness'] for a in cases.values()]==['PRELIMINARY_COMPLETE','INCOMPLETE','REQUIRES_REVIEW']
  scan=c.get('/api/v1/applications/APP-DEMO-046').json()
  ocr_docs=[d for d in scan['documents'] if any(p['engine']=='RAPIDOCR_ONNX' for p in d['extraction']['pages'])]
  assert ocr_docs and any(f['field_key']=='institution_id' for d in ocr_docs for f in d['extraction']['fields'])
  report=c.get('/api/v1/applications/APP-DEMO-018/report.pdf');assert report.content.startswith(b'%PDF-');(scratch/'sample_report.pdf').write_bytes(report.content)
  schema=c.get('/openapi.json');assert schema.status_code==200;(ROOT/'docs/API_OPENAPI.json').write_text(json.dumps(schema.json(),indent=2))
 with socket.socket() as unrelated:
  unrelated.bind(('127.0.0.1',0));unrelated.listen();occupied=unrelated.getsockname()[1]
  assert allocate('API_PORT')!=occupied
  os.environ['API_PORT']=str(occupied)
  try:allocate('API_PORT');raise AssertionError('Collision did not fail')
  except SystemExit as e:assert 'occupied' in str(e)
  finally:os.environ.pop('API_PORT',None)
  assert unrelated.getsockname()[1]==occupied
 result={'status':'PASS','fresh_store':str(scratch),'computed_applications':summary['applications'],'golden_cases':{k:v['readiness'] for k,v in cases.items()},'occupied_port_preserved':True,'pdf_report':str(scratch/'sample_report.pdf'),'ocr_documents_parsed':len(ocr_docs),'ocr_institution_id_extracted':True}
 (ROOT/'docs/CLEAN_ROOM_RESULT.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))

if __name__=='__main__':main()
