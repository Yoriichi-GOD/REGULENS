"""Package source and synthetic evidence without dependencies, secrets or local sessions."""
import argparse,hashlib,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='submissions/regulens-local-demo.zip');parser.add_argument('--manifest',default='submissions/DELIVERY_MANIFEST.json');parser.add_argument('--include-noir-kit',action='store_true');args=parser.parse_args()
    out=(ROOT/args.output).resolve();manifest_path=(ROOT/args.manifest).resolve()
    if not out.is_relative_to(ROOT/'submissions') or not manifest_path.is_relative_to(ROOT/'submissions'):raise SystemExit('Delivery outputs must remain inside submissions.')
    out.parent.mkdir(parents=True,exist_ok=True)
    paths=[]
    roots=['backend','frontend','scripts','policies','integrations','benchmarks','data','docs','assets','submissions']
    if args.include_noir_kit:roots.append('REGULENS_Pixel_Noir_Codex_Kit')
    for folder in roots:
        for p in (ROOT/folder).rglob('*'):
            if not p.is_file():continue
            if p.resolve()==out or p.resolve()==manifest_path:continue
            rel=p.relative_to(ROOT)
            if rel.as_posix() in {'assets/pixel-noir/CLOSURE.json','submissions/PIXEL_NOIR_PACKAGE_SMOKE_RESULT.json'}:continue
            if any(x in rel.parts for x in ['node_modules','__pycache__','external','.pytest_cache','test-results']):continue
            if p.suffix in {'.zip','.pyc','.key','.sqlite','.db'} or p.name in {'DELIVERY_MANIFEST.json'}:continue
            paths.append(p)
    paths += [ROOT/n for n in ['README.md','AGENTS.md','package.json','requirements.lock','pytest.ini','Dockerfile','compose.yaml','.dockerignore','.gitignore','.env.example']]
    paths=sorted(set(paths));manifest={str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    metadata={'artifact':'REGULENS local synthetic demo','files':len(manifest),'sha256':manifest,'excluded':'Python/Node dependencies, runtime database, local sessions, signing keys and external datasets','reproduce':'See README.md. Install dependencies, build, launch, then run the test and benchmark commands.'}
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in paths:z.write(p,str(p.relative_to(ROOT)))
        z.writestr('DELIVERY_MANIFEST.json',json.dumps(metadata,indent=2))
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        for name,digest in manifest.items():assert hashlib.sha256(z.read(name)).hexdigest()==digest,name
    result={'path':str(out),'size_bytes':out.stat().st_size,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'verified_files':len(manifest),'zip_integrity':'PASS'}
    manifest_path.write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))

if __name__=='__main__':main()
