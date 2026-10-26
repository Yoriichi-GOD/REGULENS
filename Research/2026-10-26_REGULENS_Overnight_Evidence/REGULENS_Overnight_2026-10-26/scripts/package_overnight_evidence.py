"""Build/verify one private evidence archive without temporary stores or credentials."""
from pathlib import Path
import json,hashlib,zipfile
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1];OUT=R/'Research/2026-10-26_REGULENS_Overnight_Evidence';ZIP=OUT/'REGULENS_Overnight_All_Deliverables.zip';ROOT='REGULENS_Overnight_2026-10-26/';files={}
def add(p,name=None):
 p=Path(p)
 if p.is_file():files[name or p.relative_to(R).as_posix()]=p
for name in ['SIH26261_QUESTION_ANSWERS.md','SIH26261_PRESENTATION_EVIDENCE_PACK.md','SIH26261_BENCHMARK_SCORECARD.md','OVERNIGHT_2026-10-26_HANDOFF.md','OVERNIGHT_2026-10-26_STATUS.md','OVERNIGHT_2026-10-26_VERIFICATION.json','BENCHMARK_V2_PROTOCOL.md','CANDIDATE_V2_FREEZE.json','POLICY_PROVENANCE.md','THIRD_PARTY_NOTICES.md','THIRD_PARTY_METADATA.json']:add(R/'docs'/name)
for folder in ['docs/sih_presentation_assets','docs/sources','data/generated','data/benchmark_v2_20261026','backend','policies','.runtime/overnight-20261026/baseline-source','.runtime/overnight-20261026/candidate2-frozen-source']:
 for p in (R/folder).rglob('*'):
  if p.is_file() and '__pycache__' not in p.parts:add(p)
for p in (R/'benchmarks/v2_results').rglob('*'):
 if p.is_file() and 'synthetic-store' not in p.parts and p.suffix in ['.json','.jsonl','.csv','.md','.png','.log']:add(p)
for p in (R/'scripts').glob('*'):
 if p.is_file() and p.suffix in ['.py','.mjs','.md']:add(p)
for p in (R/'benchmarks').glob('*.py'):add(p)
for name in ['requirements.lock','requirements.txt','frontend/package.json','frontend/package-lock.json']:add(R/name)
for p in (R/'frontend/src').glob('*'):
 if p.is_file():add(p)
for name in ['AGENTS.md','AUDIT_REQUEST.md','BASELINE_SHA256.json','HISTORICAL_PRESERVATION_SHA256.json','ORIGINAL_STORE_BEFORE_ACTIVATION.json','PRESERVATION_AFTER_ACTIVATION.json','DEVELOPMENT_DIAGNOSIS.md','MEASUREMENT_SANITY.txt','REPRODUCIBILITY.json','SOURCE_SEMANTIC_AUDIT.json','QUESTION_COVERAGE.json','CHANGE_INVENTORY.json','baseline-backend.xml','final-backend.xml','regression-workflows.json','baseline-workflows.json','final-build.log','http-performance.log','http-performance-r1.log','http-performance-failed-harness.py','capture-evidence-verified.log']:
 add(R/'.runtime/overnight-20261026'/name)
for folder in ['review-flow','pixel-regression','normal-runtime']:
 for name in ['RESULTS.json']:add(R/'.runtime/overnight-20261026'/folder/name)
old=R/'Research/2026-10-25_REGULENS_Report_Package'
for p in (old/'deliverables').glob('*'):add(p,'historical_report_package/deliverables/'+p.name)
for name in ['README.md','SHA256.json','VERIFICATION.json']:add(old/name,'historical_report_package/'+name)
add(OUT/'README.md','README.md');add(R/'README.md','source/PROJECT_README.md')
assert len(list((old/'deliverables').glob('*')))==6
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();manifest={name:sha(p) for name,p in sorted(files.items())}
assert not any(x.endswith(('.sqlite','.key','.env')) or '/sessions/' in x or 'node_modules' in x for x in files)
if ZIP.exists():raise FileExistsError('Archive already exists; choose a new name rather than silently replacing it')
with zipfile.ZipFile(ZIP,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for name,p in sorted(files.items()):z.write(p,ROOT+name)
 z.writestr(ROOT+'BUNDLE_SHA256.json',json.dumps(manifest,indent=2))
with zipfile.ZipFile(ZIP) as z:
 assert z.testzip() is None
 stored=json.loads(z.read(ROOT+'BUNDLE_SHA256.json'));assert stored==manifest
 for name,digest in stored.items():assert hashlib.sha256(z.read(ROOT+name)).hexdigest()==digest,name
 archived_names=z.namelist();assert sum('/historical_report_package/deliverables/' in n for n in archived_names)==6
result={'at':datetime.now(timezone.utc).isoformat(),'status':'PASS','zip':ZIP.name,'archive_sha256':sha(ZIP),'archive_bytes':ZIP.stat().st_size,'file_entries':len(files)+1,'all_payload_sha256_verified':len(files),'zip_crc_test':'PASS','historical_six_deliverables_included':True,'contents':'103answers,17-sectionpack,A-Kscorecard,3diagrams/Mermaid,7SVGcharts/raw,captures/report,corpora,baseline/candidate/backend/scripts/dependency manifests,6historical deliverables','excluded':'Temporary databases/sessions/signing keys,installed runtimes/model binaries,node_modules,large frontend art/build and unrelated projects. Evidence bundle is not a complete app installer.'}
(OUT/'BUNDLE_SHA256.json').write_text(json.dumps(manifest,indent=2));(OUT/'VERIFICATION.json').write_text(json.dumps(result,indent=2));(OUT/'ZIP_SHA256.txt').write_text(result['archive_sha256']+'  '+ZIP.name+'\n');print(json.dumps(result,indent=2))
