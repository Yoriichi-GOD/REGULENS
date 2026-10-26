"""Bounded actual HTTP timing; own temporary server/store, no user records touched."""
import json,os,socket,statistics,subprocess,sys,time,threading,hashlib,platform,math
from datetime import datetime,timezone
from pathlib import Path
import httpx,psutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'benchmarks/v2_results/http-candidate-r1';assert not OUT.exists(),'Immutable result folder exists'
OUT.mkdir(parents=True);env={**os.environ,'REGULENS_DATA':str(OUT/'synthetic-store'),'PYTHONUTF8':'1'}
with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
log=(OUT/'server.log').open('w');t=time.perf_counter();proc=subprocess.Popen([sys.executable,'-m','uvicorn','backend.main:app','--host','127.0.0.1','--port',str(port)],cwd=ROOT,env=env,stdout=log,stderr=log)
stop=threading.Event();peak=[0];samples=[]
def memory():
 while not stop.is_set():
  try:
   p=psutil.Process(proc.pid);value=sum(x.memory_info().rss for x in [p]+p.children(recursive=True) if x.is_running());peak[0]=max(peak[0],value)
  except psutil.Error:pass
  stop.wait(.02)
thread=threading.Thread(target=memory,daemon=True);thread.start();startup=None
try:
 with httpx.Client(base_url=f'http://127.0.0.1:{port}',timeout=100) as c:
  for i in range(180):
   if proc.poll() is not None:raise RuntimeError('Owned benchmark server exited')
   try:
    r=c.get('/health/ready');r.raise_for_status();startup=(time.perf_counter()-t)*1000;break
   except httpx.TransportError:time.sleep(.2)
  assert startup is not None,'Readiness timeout'
  c.post('/api/v1/demo/session',json={'role':'officer'}).raise_for_status()
  all_docs=[json.loads(x) for x in (ROOT/'data/benchmark_v2_20261026/documents.jsonl').read_text().splitlines()]
  # Use development documents only; four classes, actual digital and clean-scan inputs.
  for quality in ['digital','clean_scan']:
   chosen=[]
   for kind in ['EOA_LETTER','AFFIDAVIT','NOC','ACCREDITATION_CERTIFICATE']:
    chosen.append(next(d for d in all_docs if d['split']=='train' and d['type']==kind and d['transform']==quality))
   for rep in range(3):
    start=time.perf_counter();r=c.post('/api/v1/applications',json={'institution_name':f'Synthetic timing {quality} {rep}','category':'EOA_SELF_DISCLOSURE','approved_intake':120});r.raise_for_status();app=r.json();app_id=app['id'];uploads=[]
    for d in chosen:
     p=ROOT/'data/benchmark_v2_20261026'/d['path'];t0=time.perf_counter();r=c.post(f'/api/v1/applications/{app_id}/documents',data={'document_type':d['type']},files={'file':(p.name,p.read_bytes(),'application/pdf' if p.suffix=='.pdf' else 'image/png')});r.raise_for_status();uploads.append({'document_id':d['id'],'type':d['type'],'quality':quality,'sha256':d['sha256'],'elapsed_ms':(time.perf_counter()-t0)*1000,'status_code':r.status_code,'pages':r.json()['pages']})
    t0=time.perf_counter();r=c.post(f'/api/v1/applications/{app_id}/validate',json={});r.raise_for_status();check_ms=(time.perf_counter()-t0)*1000;result=r.json();t0=time.perf_counter();r=c.get(f'/api/v1/applications/{app_id}/report.pdf');r.raise_for_status();assert r.content.startswith(b'%PDF');export_ms=(time.perf_counter()-t0)*1000;total=(time.perf_counter()-start)*1000
    row={'quality':quality,'repeat':rep+1,'application_id':app_id,'upload_documents':uploads,'validate_ms':check_ms,'pdf_export_ms':export_ms,'create_upload_check_export_ms':total,'readiness':result['application']['readiness'],'notice':'Timing fixture mixes source institutions deliberately; outcome is not an accuracy label.'};samples.append(row);print(quality,rep+1,round(total,1),'ms',flush=True)
 def stats(v):return {'n':len(v),'median_ms':statistics.median(v),'p95_ms':sorted(v)[math.ceil(len(v)*.95)-1],'max_ms':max(v)}
 summary={'at':datetime.now(timezone.utc).isoformat(),'startup_to_ready_ms':startup,'server_starts':1,'repeated_packages':len(samples),'documents':sum(len(x['upload_documents']) for x in samples),'create_upload_check_export':stats([x['create_upload_check_export_ms'] for x in samples]),'upload_extract_store_per_document':stats([d['elapsed_ms'] for x in samples for d in x['upload_documents']]),'validate':stats([x['validate_ms'] for x in samples]),'pdf_export':stats([x['pdf_export_ms'] for x in samples]),'by_quality':{q:stats([x['create_upload_check_export_ms'] for x in samples if x['quality']==q]) for q in ['digital','clean_scan']},'peak_server_process_tree_rss_bytes':peak[0],'source_freeze':json.loads((ROOT/'docs/CANDIDATE_V2_FREEZE.json').read_text()),'platform':platform.platform(),'logical_cores':os.cpu_count(),'cpu':platform.processor(),'gpu':'not used','scope':'Actual loopback HTTP creation, four sequential uploads with fresh bounded parser subprocess each, validation and PDF export. Six packages (three repeats per quality),24 documents. First server startup measured once. No warm OCR pool exists; subsequent HTTP requests reuse server but each OCR worker is cold. Shared desktop, no concurrency/load or human timing claim.','baseline':'NOT MEASURED for HTTP route; separate same-file final-test extraction benchmark is the original-parser comparison.'}
 (OUT/'raw.json').write_text(json.dumps(samples,indent=2));(OUT/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)
finally:
 stop.set();thread.join(2)
 if proc.poll() is None:proc.terminate()
 try:proc.wait(timeout=15)
 except subprocess.TimeoutExpired:proc.kill();proc.wait()
 log.close()
