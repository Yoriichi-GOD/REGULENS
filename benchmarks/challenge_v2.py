"""Evidence-preserving v2 measurement. Baseline/candidate use identical frozen inputs."""
import argparse,csv,hashlib,importlib.metadata,json,math,os,platform,statistics,sys,threading,time
from collections import Counter,defaultdict
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rows(p):return [json.loads(x) for x in Path(p).read_text(encoding='utf8').splitlines()]
def div(a,b):return a/b if b else None
def score(tp,fp,fn,tn=None):return {'tp':tp,'fp':fp,'fn':fn,'tn':tn,'precision':div(tp,tp+fp),'recall':div(tp,tp+fn),'f1':div(2*tp,2*tp+fp+fn),'false_positive_rate':div(fp,fp+tn) if tn is not None else None}
def edits(a,b):
 prev=list(range(len(b)+1))
 for i,x in enumerate(a):
  curr=[i+1]
  for j,y in enumerate(b):curr.append(min(curr[-1]+1,prev[j+1]+1,prev[j]+(x!=y)))
  prev=curr
 return prev[-1]
def norm(t):return ' '.join(str(t).lower().split())
def wilson(k,n):
 if not n:return None
 z=1.96;p=k/n;c=(p+z*z/(2*n))/(1+z*z/n);h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n);return [max(0,c-h),min(1,c+h)]
def values(stats):
 n=len(stats);return {'n':n,'median_ms':statistics.median(stats) if n else None,'p95_ms':sorted(stats)[math.ceil(n*.95)-1] if n else None,'max_ms':max(stats) if n else None}
def run(args):
 root=Path(args.dataset).resolve();src=Path(args.source_root).resolve();out=Path(args.out).resolve()
 if out.exists():raise FileExistsError('Raw results are immutable; choose a new --out directory')
 if args.split=='test':
  freeze=ROOT/'docs/CANDIDATE_V2_FREEZE.json'
  if not freeze.exists():raise RuntimeError('Freeze candidate before any final-test evaluation')
  frozen=json.loads(freeze.read_text());assert frozen['dataset_manifest_sha256']==sha(root/'manifest.json')
  if src==ROOT:
   for n,digest in frozen['source_hashes'].items():assert sha(src/n)==digest,n
 sys.path.insert(0,str(src))
 from backend import db,service
 from backend.processing import extract
 import psutil
 docs=rows(root/'documents.jsonl');apps=rows(root/'applications.jsonl');trans={r['document_id']:r['text'] for r in rows(root/'transcripts.jsonl')};manifest=json.loads((root/'manifest.json').read_text())
 for name,digest in manifest['metadata_hashes'].items():assert sha(root/name)==digest,name
 for d in docs:assert sha(root/d['path'])==d['sha256'],d['id']
 for split in ['train','validation','test']:
  selected=[a for a in apps if a['split']==split];other=[a for a in apps if a['split']!=split]
  for key in ['institution_id','template_id']:assert not ({a[key] for a in selected}&{a[key] for a in other}),key
  assert not ({d['sha256'] for d in docs if d['split']==split}&{d['sha256'] for d in docs if d['split']!=split})
  assert not ({k for a in selected for k in a['registry']}&{k for a in other for k in a['registry']})
 docs=[d for d in docs if d['split']==args.split];apps=[a for a in apps if a['split']==args.split]
 out.mkdir(parents=True);started=datetime.now(timezone.utc).isoformat();source_hashes={str(p.relative_to(src)):sha(p) for folder in ['backend','policies'] for p in (src/folder).rglob('*') if p.is_file() and p.suffix in ['.py','.json'] and '__pycache__' not in p.parts}
 peak=[0];stop=threading.Event();process=psutil.Process()
 def sample():
  while not stop.is_set():
   try:peak[0]=max(peak[0],sum(p.memory_info().rss for p in [process]+process.children(recursive=True) if p.is_running()))
   except psutil.Error:pass
   stop.wait(.05)
 sampler=threading.Thread(target=sample,daemon=True);sampler.start();extracted={};docrows=[];perfield=defaultdict(lambda:Counter());byquality=defaultdict(lambda:Counter());classmatrix=defaultdict(Counter);latencies=[];first_ocr=True;allstart=time.perf_counter()
 try:
  with (out/'document_predictions.jsonl').open('w',encoding='utf8') as file:
   for i,d in enumerate(docs):
    t=time.perf_counter();error=None
    try:e=extract(root/d['path'])
    except Exception as exc:error=str(exc);e={'pages':[{'page':1,'engine':'FAILED','width':620,'height':850}],'segments':[],'text':'','fields':[],'classification':'UNKNOWN','signals':[],'quality':'MANUAL_REVIEW_REQUIRED'}
    ms=(time.perf_counter()-t)*1000;latencies.append(ms);extracted[d['id']]=e;pred={f['field_key']:str(f['normalized_value']) for f in e['fields']};gold={k:str(v) for k,v in d['expected_fields'].items()};q=byquality[d['transform']];q['documents']+=1;classmatrix[d['type']][e['classification']]+=1
    for k in set(pred)|set(gold):
     c=perfield[k];c['expected']+=k in gold;c['predicted']+=k in pred
     if k in gold and pred.get(k)==gold[k]:c['tp']+=1;q['field_right']+=1
     else:c['fp']+=k in pred;c['fn']+=k in gold
     if k in gold:q['field_total']+=1;q['field_char_edits']+=edits(str(pred.get(k,'')).lower(),gold[k].lower());q['field_chars']+=len(gold[k]);q['field_word_edits']+=edits(str(pred.get(k,'')).lower().split(),gold[k].lower().split());q['field_words']+=len(gold[k].split())
    gt=norm(trans[d['id']]);actual=norm(e['text']);q['page_char_edits']+=edits(actual,gt);q['page_chars']+=len(gt);q['page_word_edits']+=edits(actual.split(),gt.split());q['page_words']+=len(gt.split())
    isocr=any(p['engine']=='RAPIDOCR_ONNX' for p in e['pages']);row={'document_id':d['id'],'application_id':d['application_id'],'type':d['type'],'quality':d['transform'],'expected_fields':gold,'predicted_fields':pred,'expected_class':d['type'],'predicted_class':e['classification'],'latency_ms':ms,'first_ocr_call':isocr and first_ocr,'error':error,'extraction':e};first_ocr=first_ocr and not isocr;file.write(json.dumps(row)+'\n');file.flush();docrows.append({k:v for k,v in row.items() if k!='extraction'})
    if i%10==0:print(f'{args.engine}/{args.split}: extracted {i+1}/{len(docs)}',flush=True)
  os.environ['REGULENS_DATA']=str(out/'synthetic-store');db.init();service.load_pack();caserows=[];classreadiness=defaultdict(Counter);alltp=allfp=allfn=links=validlinks=0;sourcecounts=Counter();source_ms=[];rulescorrect=0;casetiming=[];tasks={k:Counter() for k in ['missing_document','identity','year','intake','duplicate_input','revision_indicator','all_discrepancies','all_integrity']};source_attempts=[]
  expected_rules={'DEMO_REQUIRED_EOA','DEMO_AFFIDAVIT','DEMO_VALIDITY','DEMO_IDENTITY','DEMO_YEAR','DEMO_INTAKE','DEMO_ISSUER','DEMO_INTEGRITY'}
  with (out/'application_predictions.jsonl').open('w',encoding='utf8') as file:
   for i,g in enumerate(apps):
    t=time.perf_counter();a=service.create_application(g['institution_name'],g['category'],g['declared_fields']['approved_intake'],institution_id=g['institution_id'],id=g['id'],source_mode=g['source_mode'],registry=g['registry'],record_documents=g['record_documents'],reference_date=g['reference_date']);stored={}
    for d in [d for d in docs if d['application_id']==g['id']]:
     st=service.ingest(a,Path(d['path']).name,(root/d['path']).read_bytes(),d['type'],'v2-benchmark',extraction=extracted[d['id']]);stored[st['id']]=st
    result=service.validate(a,'v2-benchmark');elapsed=(time.perf_counter()-t)*1000;casetiming.append(elapsed);pred={f['check_key']+':'+f['outcome'] for f in result['findings']};gold=set(g['expected_findings']);alltp+=len(pred&gold);allfp+=len(pred-gold);allfn+=len(gold-pred);classreadiness[g['expected_readiness']][result['application']['readiness']]+=1
    for key,c in tasks.items():
     def matches(v):
      return v.startswith('required_document:') if key=='missing_document' else v=='integrity:DUPLICATE_INPUT' if key=='duplicate_input' else v=='integrity:POTENTIAL_ANOMALY' if key=='revision_indicator' else v.startswith(('identity:','year:','intake:')) if key=='all_discrepancies' else v.startswith('integrity:') if key=='all_integrity' else v.startswith(key+':')
     gp=any(matches(x) for x in gold);pp=any(matches(x) for x in pred);c['tp' if gp and pp else 'fn' if gp else 'fp' if pp else 'tn']+=1
    applicable=set() if g['scenario']=='policy_out_of_range' else expected_rules|({'DEMO_NOC','DEMO_PLAN','DEMO_INFRA'} if g['category']=='INCREASE_IN_INTAKE' else set());rulescorrect+=set(result['run']['applied_rules'])==applicable
    for f in result['findings']:
     for ref in f['evidence_refs']:
      links+=1;valid=False
      if ref.get('document_id') in stored:
       doc=stored[ref['document_id']];box=ref.get('bbox_norm',[]);valid=1<=ref.get('page',0)<=doc['pages'] and len(box)==4 and all(0<=x<=1 for x in box) and box[2]>box[0] and box[3]>box[1]
      elif ref['kind']=='APPLICATION':valid=ref['application_id']==a['id']
      elif ref['kind']=='RECORD':valid=bool(db.get('records',ref['record_id']))
      elif ref['kind']=='VERIFICATION':valid=bool(db.get('verifications',ref['attempt_id']))
      validlinks+=valid
    for v in result['verifications']:
     sourcecounts[v['status']]+=1;source_attempts.append(v)
     source_ms.append((datetime.fromisoformat(v['response_at'])-datetime.fromisoformat(v['requested_at'])).total_seconds()*1000)
    row={'case_id':g['id'],'scenario':g['scenario'],'category':g['category'],'expected_readiness':g['expected_readiness'],'predicted_readiness':result['application']['readiness'],'expected_findings':sorted(gold),'predicted_findings':sorted(pred),'missed':sorted(gold-pred),'unexpected':sorted(pred-gold),'findings':result['findings'],'applied_rules':result['run']['applied_rules'],'expected_rules':sorted(applicable),'cached_extraction_ingest_validate_ms':elapsed};caserows.append(row);file.write(json.dumps(row)+'\n');file.flush()
    if i%10==0:print(f'{args.engine}/{args.split}: validated {i+1}/{len(apps)}',flush=True)
  # Class macro excludes UNKNOWN as a true class, while counting its abstentions as false negatives.
  perclass={}
  for k in manifest['classes']:
   tp=classmatrix[k][k];fn=sum(classmatrix[k].values())-tp;fp=sum(v[k] for other,v in classmatrix.items() if other!=k);perclass[k]={**score(tp,fp,fn),'support':sum(classmatrix[k].values())}
  totalfields=Counter()
  for c in perfield.values():totalfields.update(c)
  quality={k:{**c,'strict_field_exact':div(c['field_right'],c['field_total']),'field_value_cer':div(c['field_char_edits'],c['field_chars']),'field_value_wer':div(c['field_word_edits'],c['field_words']),'full_page_cer':div(c['page_char_edits'],c['page_chars']),'full_page_wer':div(c['page_word_edits'],c['page_words']),'latency':values([d['latency_ms'] for d in docrows if d['quality']==k])} for k,c in byquality.items()}
  correct=sum(r['expected_readiness']==r['predicted_readiness'] for r in caserows);summary={'protocol':'docs/BENCHMARK_V2_PROTOCOL.md','engine':args.engine,'split':args.split,'started_at':started,'finished_at':datetime.now(timezone.utc).isoformat(),'source_root':str(src),'source_hashes':source_hashes,'dataset':str(root),'dataset_manifest_sha256':sha(root/'manifest.json'),'git_commit':'NOT AVAILABLE: source folder has no Git repository','applications':len(apps),'documents':len(docs),'readiness':{'correct':correct,'accuracy':div(correct,len(apps)),'wilson_95':wilson(correct,len(apps)),'confusion_matrix':classreadiness},'findings':score(alltp,allfp,allfn),'classification':{'correct':sum(v[k] for k,v in classmatrix.items()),'accuracy':div(sum(v[k] for k,v in classmatrix.items()),len(docs)),'macro_f1':statistics.mean(v['f1'] or 0 for v in perclass.values()),'per_class':perclass,'confusion_matrix':classmatrix},'fields':{**score(totalfields['tp'],totalfields['fp'],totalfields['fn']),'correct':totalfields['tp'],'expected':totalfields['expected'],'strict_exact':div(totalfields['tp'],totalfields['expected']),'per_field':{k:{**score(c['tp'],c['fp'],c['fn']),'expected':c['expected'],'predicted':c['predicted'],'strict_exact':div(c['tp'],c['expected'])} for k,c in perfield.items()}},'quality_strata':quality,'case_binary_tasks':{k:score(c['tp'],c['fp'],c['fn'],c['tn']) for k,c in tasks.items()},'source_verification':{'attempts':sum(sourcecounts.values()),'outcomes':sourcecounts,'average_response_construction_ms':statistics.mean(source_ms) if source_ms else None,'live_authorized_attempts':0,'false_live_verified':sourcecounts['VERIFIED_FROM_AUTHORIZED_SOURCE']},'rules':{'correct_selection_cases':rulescorrect,'selection_accuracy':div(rulescorrect,len(apps)),'official_applicability_verified_rules':0,'source':'Category/date procedural oracle; not verified law'},'evidence_links':{'valid':validlinks,'total':links,'structural_rate':div(validlinks,links)},'timing':{'extraction':values(latencies),'cached_extraction_ingest_validate':values(casetiming),'elapsed_seconds':time.perf_counter()-allstart,'peak_process_tree_rss_bytes':peak[0],'first_ocr_call_ms':next((d['latency_ms'] for d in docrows if d['first_ocr_call']),None),'scope':'Sequential extraction and separate ingestion/validation with cached extraction. Not HTTP or human review. Mixed first OCR initialization and warm calls.'},'environment':{'platform':platform.platform(),'python':platform.python_version(),'logical_cores':os.cpu_count(),'total_ram_bytes':psutil.virtual_memory().total,'packages':{n:importlib.metadata.version(n) for n in ['rapidocr-onnxruntime','onnxruntime','pymupdf','pillow','opencv-python','fastapi','psutil']},'gpu':'not used'},'limitations':['Synthetic procedural labels; not independently adjudicated regulatory outcomes','English generated layouts share rendering mechanisms','Case task metrics are binary presence per package; finding-set metrics collapse repeated outcomes','Full-page CER/WER fold case and whitespace but retain punctuation','No genuine forgery classifier; PR-AUC NOT MEASURED','No live issuer, human time savings or legal accuracy measured']}
  (out/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8');(out/'source_attempts.jsonl').write_text(''.join(json.dumps(v)+'\n' for v in source_attempts),encoding='utf8')
  with (out/'document_metrics.csv').open('w',newline='',encoding='utf8') as f:
   writer=csv.DictWriter(f,fieldnames=['document_id','application_id','type','quality','expected_class','predicted_class','latency_ms','first_ocr_call','error']);writer.writeheader();writer.writerows({k:r[k] for k in writer.fieldnames} for r in docrows)
  print(json.dumps({'engine':args.engine,'split':args.split,'applications':len(apps),'documents':len(docs),'readiness_accuracy':summary['readiness']['accuracy'],'field_exact':summary['fields']['strict_exact'],'out':str(out)},indent=2),flush=True)
 finally:stop.set();sampler.join(timeout=1)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--dataset',default='data/benchmark_v2_20261026');p.add_argument('--split',choices=['train','validation','test'],required=True);p.add_argument('--engine',choices=['baseline','candidate'],required=True);p.add_argument('--source-root',default=str(ROOT));p.add_argument('--out',required=True);run(p.parse_args())
