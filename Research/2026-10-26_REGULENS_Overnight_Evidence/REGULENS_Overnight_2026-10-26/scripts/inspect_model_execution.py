from pathlib import Path
import json,hashlib,onnxruntime,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
phase=['module_import'];records=[];original=onnxruntime.InferenceSession
class TracedSession(original):
 def __init__(self,path_or_bytes,*args,**kwargs):
  super().__init__(path_or_bytes,*args,**kwargs)
  p=Path(path_or_bytes) if isinstance(path_or_bytes,(str,Path)) else None
  self.trace={'model':str(p) if p else 'bytes','sha256':hashlib.sha256(p.read_bytes()).hexdigest() if p and p.exists() else None,'providers':self.get_providers(),'run_calls':0,'calls_by_phase':{},'inference_ms':0};records.append(self.trace)
 def run(self,*args,**kwargs):
  t=time.perf_counter();result=super().run(*args,**kwargs);self.trace['run_calls']+=1;self.trace['calls_by_phase'][phase[0]]=self.trace['calls_by_phase'].get(phase[0],0)+1;self.trace['inference_ms']+=(time.perf_counter()-t)*1000;return result
onnxruntime.InferenceSession=TracedSession
from backend import processing
root=Path('data/benchmark_v2_20261026');docs=[json.loads(x) for x in (root/'documents.jsonl').read_text().splitlines()];d=next(d for d in docs if d['split']=='train' and d['transform']=='clean_scan');phase[0]='document_extract';result=processing.extract(root/d['path'])
report={'scope':'Instrumented actual single development scan extraction; no final-test data','document_id':d['id'],'initialized_model_sessions':records,'executed_model_sessions':[r for r in records if r['run_calls']>0],'document_inference_sessions':[r for r in records if r['calls_by_phase'].get('document_extract',0)>0],'ocr_engine':type(processing._ocr).__name__,'configured_use_det':processing._ocr.use_det,'configured_use_cls':processing._ocr.use_cls,'configured_use_rec':processing._ocr.use_rec,'recognized_segments':len(result['segments']),'trained_by_regulens':False}
Path('.runtime/overnight-20261026/MODEL_EXECUTION.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
