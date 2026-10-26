"""Start only our services, with free ports and repeatable runtime discovery."""
import argparse,json,os,socket,subprocess,sys,time,urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def allocate(env):
    requested=os.environ.get(env)
    port=int(requested) if requested else 0
    with socket.socket() as s:
        try:s.bind(('127.0.0.1',port))
        except OSError:raise SystemExit(f'{env}={port} is occupied. No process was stopped.')
        return s.getsockname()[1]

def main():
    p=argparse.ArgumentParser();p.add_argument('--production',action='store_true');p.add_argument('--no-seed',action='store_true');a=p.parse_args()
    os.chdir(ROOT)
    if not a.no_seed:
        subprocess.run([sys.executable,'scripts/seed_demo.py'],check=True)
    api_port=allocate('API_PORT');ui_port=api_port if a.production else allocate('FRONTEND_PORT')
    while ui_port==api_port and not a.production:ui_port=allocate('FRONTEND_PORT')
    env={**os.environ,'API_ORIGIN':f'http://127.0.0.1:{api_port}','PYTHONUTF8':'1'}
    children=[]
    try:
        children.append(subprocess.Popen([sys.executable,'-m','uvicorn','backend.main:app','--host','127.0.0.1','--port',str(api_port)],cwd=ROOT,env=env))
        for _ in range(120):
            if children[0].poll() is not None:raise RuntimeError('API exited before readiness')
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{api_port}/health/ready',timeout=1);break
            except Exception:time.sleep(.25)
        else:raise RuntimeError('API readiness timed out')
        if not a.production:
            npm='npm.cmd' if os.name=='nt' else 'npm'
            children.append(subprocess.Popen([npm,'run','dev','--','--port',str(ui_port)],cwd=ROOT/'frontend',env=env,shell=False))
        runtime=ROOT/'.runtime';runtime.mkdir(exist_ok=True)
        ports={'ui_url':f'http://127.0.0.1:{ui_port}','api_url':f'http://127.0.0.1:{api_port}','api_docs':f'http://127.0.0.1:{api_port}/docs','pids':[p.pid for p in children],'mode':'production' if a.production else 'development'}
        (runtime/'ports.json').write_text(json.dumps(ports,indent=2))
        print(f"UI available at: {ports['ui_url']}\nAPI docs at: {ports['api_docs']}\nDiscovery: {runtime/'ports.json'}",flush=True)
        while all(p.poll() is None for p in children):time.sleep(.5)
    except KeyboardInterrupt:pass
    finally:
        for process in children:
            if process.poll() is None:process.terminate()
        for process in children:
            try:process.wait(timeout=10)
            except subprocess.TimeoutExpired:process.kill()

if __name__=='__main__':main()
