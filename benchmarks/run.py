"""Offline measurement against frozen procedural oracles, including real OCR."""
import argparse,csv,hashlib,html,json,math,os,platform,statistics,sys,time
from datetime import datetime,timezone
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import psutil
from PIL import Image,ImageDraw,ImageFont
from backend import db,service
from backend.processing import extract
from scripts.validate_generated_data import validate as validate_dataset

def ratio(a,b):return a/b if b else None
def f1(tp,fp,fn):return 2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None
def distance(a,b):
    previous=list(range(len(b)+1))
    for i,x in enumerate(a):
        current=[i+1]
        for j,y in enumerate(b):current.append(min(current[-1]+1,previous[j+1]+1,previous[j]+(x!=y)))
        previous=current
    return previous[-1]

def wilson(success,n):
    if not n:return None
    z=1.96;p=success/n;center=(p+z*z/(2*n))/(1+z*z/n);half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return [max(0,center-half),min(1,center+half)]

def run(dataset,split,out=None):
    started=time.time();root=Path(dataset).resolve();integrity=validate_dataset(root)
    manifest=(root/'manifest.json').read_bytes();run_id=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+hashlib.sha256(manifest).hexdigest()[:7]
    output=Path(out) if out else db.ROOT/'benchmarks/results'/run_id;output.mkdir(parents=True,exist_ok=False)
    cases=[json.loads(x) for x in (root/'applications.jsonl').read_text().splitlines() if json.loads(x)['split']==split]
    docs=[json.loads(x) for x in (root/'documents.jsonl').read_text().splitlines() if json.loads(x)['split']==split]
    extracted={};base={};latencies=[];field_errors=[];class_right=field_right=field_total=0;class_matrix={};char_edits=char_count=word_edits=word_count=0;ocr_docs=0
    for i,d in enumerate(docs):
        p=root/d['path'];before=time.perf_counter();e=extract(p);latencies.append((time.perf_counter()-before)*1000);extracted[d['id']]=e
        base[d['id']]=extract(p,use_ocr=False) if d['transform']!='digital' else e
        class_right+=e['classification']==d['type'];class_matrix.setdefault(d['type'],{}).setdefault(e['classification'],0);class_matrix[d['type']][e['classification']]+=1
        if d['transform']!='digital':ocr_docs+=1
        predicted={f['field_key']:str(f['normalized_value']) for f in e['fields']}
        for k,v in d['expected_fields'].items():
            field_total+=1;observed=predicted.get(k,'');correct=observed==str(v);field_right+=correct
            if not correct:field_errors.append({'document_id':d['id'],'case_id':d['application_id'],'field':k,'expected':str(v),'predicted':observed,'transform':d['transform']})
            if d['transform']!='digital':
                expected=str(v).lower();actual=observed.lower();char_edits+=distance(actual,expected);char_count+=len(expected);word_edits+=distance(actual.split(),expected.split());word_count+=len(expected.split())
        if i%25==0:print(f'Extracted {i+1}/{len(docs)} documents',flush=True)
    comparisons=[];all_predictions=[];errors=[];matrix={};link_total=link_good=false_live=0
    for name,extractions,no_source,no_policy in [('Embedded-text baseline',base,False,False),('OCR + evidence checks',extracted,False,False),('Ablation: no issuer source',extracted,True,False),('Ablation: no category filter',extracted,False,True)]:
        os.environ['REGULENS_DATA']=str(db.ROOT/'.runtime'/run_id/name.replace(':','').replace(' ','_'))
        db.init();service.load_pack();correct=tp=fp=fn=0;rows=[]
        for gold in cases:
            a=service.create_application(gold['institution_name'],gold['category'],gold['declared_fields']['approved_intake'],institution_id=gold['institution_id'],id=gold['id'],source_mode=gold['source_mode'],registry=gold['registry'],record_documents=gold['record_documents'])
            doc_map={}
            for d in [d for d in docs if d['application_id']==gold['id']]:
                stored=service.ingest(a,Path(d['path']).name,(root/d['path']).read_bytes(),d['type'],'benchmark',extraction=extractions[d['id']]);doc_map[stored['id']]=stored
            result=service.validate(a,'benchmark',no_source=no_source,no_policy_filter=no_policy)
            predicted=result['application']['readiness'];expected=gold['expected_readiness'];correct+=predicted==expected
            predicted_set={f['check_key']+':'+f['outcome'] for f in result['findings']};expected_set=set(gold['expected_findings']);tp+=len(predicted_set&expected_set);fp+=len(predicted_set-expected_set);fn+=len(expected_set-predicted_set)
            row={'case_id':gold['id'],'scenario':gold['scenario'],'expected':expected,'predicted':predicted,'expected_findings':sorted(expected_set),'predicted_findings':sorted(predicted_set),'pipeline':name};rows.append(row)
            if name=='OCR + evidence checks':
                matrix.setdefault(expected,{}).setdefault(predicted,0);matrix[expected][predicted]+=1
                if predicted!=expected:errors.append(row)
                for f in result['findings']:
                    for ref in f['evidence_refs']:
                        link_total+=1;valid=False
                        if ref.get('document_id') in doc_map:
                            doc=doc_map[ref['document_id']];box=ref.get('bbox_norm',[])
                            valid=1<=ref.get('page',0)<=doc['pages'] and len(box)==4 and all(0<=x<=1 for x in box) and box[2]>box[0] and box[3]>box[1]
                        elif ref['kind']=='APPLICATION':valid=ref['application_id']==a['id']
                        elif ref['kind']=='RECORD':valid=bool(db.get('records',ref['record_id']))
                        elif ref['kind']=='VERIFICATION':valid=bool(db.get('verifications',ref['attempt_id']))
                        link_good+=valid
                false_live+=sum(v['status']=='VERIFIED_FROM_AUTHORIZED_SOURCE' for v in result['verifications'])
        comparisons.append({'name':name,'status_accuracy':correct/len(cases),'correct_cases':correct,'finding_precision':ratio(tp,tp+fp),'finding_recall':ratio(tp,tp+fn),'finding_f1':f1(tp,fp,fn),'tp':tp,'fp':fp,'fn':fn,'status_wilson_95':wilson(correct,len(cases))})
        all_predictions+=rows
    current=comparisons[1];per_class=[]
    for k in matrix:
        tp_k=matrix.get(k,{}).get(k,0);fp_k=sum(v.get(k,0) for j,v in matrix.items() if j!=k);fn_k=sum(v for j,v in matrix[k].items() if j!=k);per_class.append(f1(tp_k,fp_k,fn_k) or 0)
    summary={'run_id':run_id,'started_at':datetime.fromtimestamp(started,timezone.utc).isoformat(),'finished_at':db.now(),'dataset_hash':hashlib.sha256(manifest).hexdigest(),'split':split,'test_cases':len(cases),'documents':len(docs),'ocr_documents':ocr_docs,'metrics':{'status_accuracy':current['status_accuracy'],'status_macro_f1':statistics.mean(per_class),'finding_precision':current['finding_precision'],'finding_recall':current['finding_recall'],'finding_f1':current['finding_f1'],'field_exact_match':field_right/field_total,'field_right':field_right,'field_total':field_total,'class_accuracy':class_right/len(docs),'field_value_cer_on_scans':ratio(char_edits,char_count),'field_value_wer_on_scans':ratio(word_edits,word_count),'evidence_link_rate':ratio(link_good,link_total),'evidence_refs':link_total,'false_live_verified':false_live},'latency':{'median_ms':statistics.median(latencies),'p95_ms':sorted(latencies)[math.ceil(.95*len(latencies))-1],'n':len(latencies),'first_document_ms':latencies[0]},'comparisons':comparisons,'confusion_matrix':matrix,'class_confusion_matrix':class_matrix,'errors':errors,'field_errors':field_errors,'environment':{'platform':platform.platform(),'python':platform.python_version(),'cpu':platform.processor(),'logical_cores':os.cpu_count(),'ram_gib':round(psutil.virtual_memory().total/2**30,2),'engine':'RapidOCR ONNX CPU / heading+regex v1','dependency_lock_sha256':hashlib.sha256((db.ROOT/'requirements.lock').read_bytes()).hexdigest() if (db.ROOT/'requirements.lock').exists() else None},'integrity':integrity,'elapsed_seconds':time.time()-started,'limitati ons':'','limitations':'Synthetic procedural oracles; two held-out layouts, no human gold-label review, no real institution documents. CER/WER measure extracted field values on six scan fixtures, not full-page transcription. Evidence-link metric checks structure, not legal sufficiency. No model training or real-world compliance accuracy claim.'}
    summary.pop('limitati ons',None)
    summary['latency_samples_ms']=latencies
    source_files=sorted([p for folder in ['backend','scripts','policies','frontend/src'] for p in (db.ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix in {'.py','.json','.tsx','.ts','.css'}]+[db.ROOT/'benchmarks/run.py'])
    source_manifest={str(p.relative_to(db.ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in source_files}
    summary['source_manifest_sha256']=hashlib.sha256(json.dumps(source_manifest,sort_keys=True).encode()).hexdigest()
    (output/'source_manifest.json').write_text(json.dumps(source_manifest,indent=2))
    summary['scan_field_coverage']=ratio(sum(len(extracted[d['id']]['fields']) for d in docs if d['transform']!='digital'),sum(len(d['expected_fields']) for d in docs if d['transform']!='digital'))
    (output/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');(output/'environment.json').write_text(json.dumps(summary['environment'],indent=2));(output/'predictions.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in all_predictions));(output/'metrics.md').write_text('# Actual synthetic measurements\n\n'+json.dumps(summary['metrics'],indent=2)+'\n\n'+summary['limitations']);(output/'config.json').write_text(json.dumps({'dataset':str(root),'split':split,'seed':26261,'dataset_hash':summary['dataset_hash'],'pipeline':'v1'},indent=2))
    for name,rows in [('metrics.csv',comparisons),('failures.csv',field_errors)]:
        with (output/name).open('w',newline='') as f:
            if rows:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    gallery=output/'error_gallery';gallery.mkdir();(gallery/'index.html').write_text('<!doctype html><html><meta charset="utf-8"><title>REGULENS synthetic error gallery</title><style>body{font:16px system-ui;max-width:1000px;margin:50px auto;color:#263f34}pre{padding:20px;background:#f3f6ef;white-space:pre-wrap}article{border-bottom:1px solid #ccd6c4;padding:15px}</style><h1>Actual extraction errors · synthetic only</h1><p>'+html.escape(summary['limitations'])+'</p>'+''.join('<article><h3>'+html.escape(e['document_id'])+'</h3><pre>'+html.escape(json.dumps(e,indent=2))+'</pre></article>' for e in field_errors))
    image=Image.new('RGB',(1100,640),'#f7f9f3');draw=ImageDraw.Draw(image);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20) if os.name=='nt' else ImageFont.load_default(size=20);draw.text((40,25),'Preliminary status confusion matrix - held-out synthetic cases',fill='#284b37',font=font);labels=['PRELIMINARY_COMPLETE','INCOMPLETE','REQUIRES_REVIEW']
    for i,t in enumerate(labels):
        draw.text((40,140+i*140),t,fill='#3b5641',font=font)
        for j,p in enumerate(labels):
            x=350+j*230;y=100+i*140;v=matrix.get(t,{}).get(p,0);draw.rectangle((x,y,x+205,y+110),fill='#d7e6cf' if i==j else '#eee5d5');draw.text((x+90,y+42),str(v),fill='#284a34',font=font)
    for j,p in enumerate(labels):draw.text((350+j*230,560),p.replace('_',' ')[:18],fill='#3b5641',font=font)
    image.save(output/'confusion_matrix.png')
    return summary,output

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dataset',default='data/generated');p.add_argument('--split',default='test',choices=['train','validation','test']);p.add_argument('--suite',default='core',choices=['core','e2e']);p.add_argument('--out');p.add_argument('--unlock',action='store_true');args=p.parse_args()
    try:
        summary,path=run(args.dataset,args.split,args.out);print(json.dumps({'run_id':summary['run_id'],'metrics':summary['metrics'],'output':str(path)},indent=2))
    finally:
        if args.unlock:(db.ROOT/'.runtime/benchmark.lock').unlink(missing_ok=True)
