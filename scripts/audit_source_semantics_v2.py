"""Independent checks of source attempt semantics and frozen-data preservation."""
from pathlib import Path
from collections import Counter
import json,sqlite3,hashlib
R=Path(__file__).resolve().parents[1];OUT=R/'.runtime/overnight-20261026'
def rows(p):return [json.loads(s) for s in Path(p).read_text().splitlines()]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
goldapps={a['id']:a for a in rows(R/'data/benchmark_v2_20261026/applications.jsonl')};golddocs={Path(d['path']).name:d for d in rows(R/'data/benchmark_v2_20261026/documents.jsonl')};reports={}
for label,folder in [('baseline','baseline-test'),('candidate','candidate2-test')]:
 path=R/'benchmarks/v2_results'/folder;summary=json.loads((path/'summary.json').read_text());attempts=rows(path/'source_attempts.jsonl');conn=sqlite3.connect((path/'synthetic-store/regulens.sqlite').as_uri()+'?mode=ro',uri=True);docs={d['id']:d for d in [json.loads(x[0]) for x in conn.execute('SELECT body FROM documents')]};conn.close();checks=[]
 for v in attempts:
  app=goldapps[v['application_id']];doc=docs[v['document_id']];gold=golddocs[doc['original_name']];expected=gold['expected_fields'];registry=app['registry'];mode=app['source_mode'];false_matched=False
  # Compare mocked confirmation against independent visible-value oracle for the exact fields adapter claims to compare.
  if v['status']=='MATCHED_IN_DEMO_REGISTRY':
   false_matched=mode in ['offline','timeout','mismatch','unauthorized','malformed'] or v['reference'] not in registry
   if not false_matched:
    record=registry[v['reference']]
    false_matched=any(k not in expected or str(expected[k])!=str(record.get(k)) for k in v['matched_fields'])
  checks.append({'attempt_id':v['id'],'case_id':app['id'],'scenario':app['scenario'],'status':v['status'],'mode':mode,'false_confirmation_for_claimed_fields':false_matched,'partial_match_missing_identity':v['status']=='MATCHED_IN_DEMO_REGISTRY' and 'institution_id' not in v['matched_fields'],'live_claim':v['live_or_mock']!='MOCK' or v['authorization']!='SYNTHETIC_LOCAL_ONLY','offline_wrong_status':mode=='offline' and v['status']!='SOURCE_UNAVAILABLE'})
 reports[label]={'attempts':len(checks),'outcomes':dict(Counter(v['status'] for v in checks)),'false_confirmation_for_claimed_fields':sum(v['false_confirmation_for_claimed_fields'] for v in checks),'partial_mock_matches_missing_identity':sum(v['partial_match_missing_identity'] for v in checks),'live_claims':sum(v['live_claim'] for v in checks),'offline_wrong_status':sum(v['offline_wrong_status'] for v in checks),'checks':checks,'scope':'Independent procedural visible-field comparison for adapter-reported matched fields only. MOCK_MATCHED is partial if identity absent; extraction review remains separate. No genuine authenticity or real-authority verification measured.'}
 assert len(checks)==summary['source_verification']['attempts']
 assert reports[label]['offline_wrong_status']==0 and reports[label]['live_claims']==0
freeze=json.loads((R/'docs/CANDIDATE_V2_FREEZE.json').read_text());assert all(sha(R/k)==v for k,v in freeze['source_hashes'].items());assert sha(R/'data/benchmark_v2_20261026/manifest.json')==freeze['dataset_manifest_sha256'];assert sha(R/'benchmarks/challenge_v2.py')==freeze['evaluation_script_sha256']
(OUT/'SOURCE_SEMANTIC_AUDIT.json').write_text(json.dumps({'status':'PASS_WITH_DISCLOSED_LIMITATIONS','source_freeze_unchanged':True,'engines':reports},indent=2));print(json.dumps({k:{x:y for x,y in v.items() if x!='checks'} for k,v in reports.items()},indent=2))
