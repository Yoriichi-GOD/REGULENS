"""Run existing functional browser suite on an isolated copy, preserving live evidence."""
import hashlib,json,os,shutil,socket,sqlite3,subprocess,sys,time,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];RUN=ROOT/'.runtime/pixel-noir';STORE=ROOT/'.runtime/store';COPY=RUN/('workflow-store-'+str(time.time_ns()));REPORT=ROOT/'assets/pixel-noir'
def hashes(base):return {str(p.relative_to(base)):hashlib.sha256(p.read_bytes()).hexdigest() for p in base.rglob('*') if p.is_file() and p.suffix not in ['.sqlite','.sqlite-wal','.sqlite-shm'] and not p.name.startswith('regulens.sqlite')}
RUN.mkdir(parents=True,exist_ok=True);REPORT.mkdir(parents=True,exist_ok=True)
if not (STORE/'regulens.sqlite').exists():raise SystemExit('Start the app once to seed the local store before this verification.')
before=hashes(STORE)
backend_before={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'backend').rglob('*.py')}
if COPY.exists():raise SystemExit('Existing workflow copy retained. Choose a new run directory.')
shutil.copytree(STORE,COPY,ignore=shutil.ignore_patterns('regulens.sqlite*'))
with sqlite3.connect(STORE/'regulens.sqlite') as src,sqlite3.connect(COPY/'regulens.sqlite') as dst:src.backup(dst)
with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
url=f'http://127.0.0.1:{port}';env={**os.environ,'REGULENS_DATA':str(COPY),'API_ORIGIN':url,'PYTHONUTF8':'1','REGULENS_RUNTIME_FILE':str(RUN/'test-ports.json'),'REGULENS_SCREENSHOT_DIR':'assets/pixel-noir/screenshots/workflows','REGULENS_BROWSER_REPORT':'assets/pixel-noir/WORKFLOW_TEST_RESULTS.json'}
log=(RUN/'test-server.log').open('w');proc=subprocess.Popen([sys.executable,'-m','uvicorn','backend.main:app','--host','127.0.0.1','--port',str(port)],cwd=ROOT,env=env,stdout=log,stderr=log)
try:
    for _ in range(160):
        if proc.poll() is not None:raise RuntimeError('Isolated server failed; inspect test-server.log')
        try:urllib.request.urlopen(url+'/health/ready',timeout=1);break
        except Exception:time.sleep(.25)
    else:raise RuntimeError('Readiness timed out')
    (RUN/'test-ports.json').write_text(json.dumps({'ui_url':url,'api_url':url,'pid':proc.pid,'isolated_store':str(COPY)},indent=2))
    print('Workflow test server ready on isolated evidence copy',flush=True)
    result=subprocess.run(['node','scripts/browser_tests.mjs'],cwd=ROOT,env=env)
    after=hashes(STORE);checkpoint=json.loads((RUN/'before-source-hashes.json').read_text(encoding='utf-8')) if (RUN/'before-source-hashes.json').exists() else backend_before
    backend={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest for name,digest in checkpoint.items() if name.startswith('backend')}
    integrity={'source_evidence_unchanged':before==after,'files_verified':len(before),'backend_unchanged':backend,'test_store':str(COPY),'test_exit_code':result.returncode}
    (REPORT/'INTEGRITY_VERIFICATION.json').write_text(json.dumps(integrity,indent=2));print(json.dumps(integrity,indent=2),flush=True)
    sys.exit(result.returncode if before==after and all(backend.values()) else 1)
finally:
    proc.terminate()
    try:proc.wait(timeout=10)
    except subprocess.TimeoutExpired:proc.kill()
    log.close()
