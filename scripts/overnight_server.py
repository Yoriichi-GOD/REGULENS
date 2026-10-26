"""Isolated synthetic server for overnight verification; never uses the user's active store."""
import os,json,socket,subprocess,sys,time,urllib.request
from pathlib import Path
root=Path(__file__).resolve().parents[1];runtime=root/'.runtime/overnight-20261026';runtime.mkdir(exist_ok=True)
store=runtime/'workflow-store';env={**os.environ,'REGULENS_DATA':str(store),'PYTHONUTF8':'1'}
with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
subprocess.run([sys.executable,'scripts/seed_demo.py'],cwd=root,env=env,check=True)
child=subprocess.Popen([sys.executable,'-m','uvicorn','backend.main:app','--host','127.0.0.1','--port',str(port)],cwd=root,env=env)
try:
 for _ in range(160):
  if child.poll() is not None:raise RuntimeError('Server exited before readiness')
  try:urllib.request.urlopen(f'http://127.0.0.1:{port}/health/ready',timeout=1);break
  except Exception:time.sleep(.25)
 else:raise RuntimeError('Readiness timed out')
 (runtime/'ports.json').write_text(json.dumps({'ui_url':f'http://127.0.0.1:{port}','api_url':f'http://127.0.0.1:{port}','pids':[child.pid],'store':str(store),'isolated':True},indent=2))
 print('ISOLATED_URL',f'http://127.0.0.1:{port}',flush=True)
 child.wait()
finally:
 if child.poll() is None:child.terminate();child.wait(timeout=15)
