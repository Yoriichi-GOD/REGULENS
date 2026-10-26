"""Bounded metadata acquisition. External data never silently accepts terms."""
import argparse,hashlib,json,urllib.request,urllib.parse
from datetime import datetime,timezone
from pathlib import Path

SOURCES={
 'funsd':{'dataset':'nielsr/funsd','card':'https://huggingface.co/datasets/nielsr/funsd/raw/main/README.md','license':'REVIEW_REQUIRED','purpose':'Noisy forms. Does not establish AICTE performance.'},
 'sroie':{'dataset':'jsdnrs/ICDAR2019-SROIE','card':'https://huggingface.co/datasets/jsdnrs/ICDAR2019-SROIE/raw/main/README.md','license':'CC-BY-4.0 (publisher card)','purpose':'Receipt OCR only. Domain differs from institutional documents.'}}

def main():
 p=argparse.ArgumentParser();p.add_argument('--dataset',choices=SOURCES,required=True);p.add_argument('--max-samples',type=int,default=2);p.add_argument('--dry-run',action='store_true');p.add_argument('--accept-license',action='store_true');p.add_argument('--offline',action='store_true');p.add_argument('--output-dir',default='data/external');a=p.parse_args();s=SOURCES[a.dataset];out=Path(a.output_dir)/a.dataset;out.mkdir(parents=True,exist_ok=True)
 report={'source':s,'at':datetime.now(timezone.utc).isoformat(),'requested_samples':min(max(a.max_samples,1),5),'downloaded_samples':0,'redistribution':'Not bundled','mode':'metadata-only' if a.dry_run else 'samples'}
 try:
  if a.offline:raise RuntimeError('OFFLINE: no network attempt')
  request=urllib.request.Request(s['card'],headers={'User-Agent':'REGULENS-research/0.1'})
  with urllib.request.urlopen(request,timeout=25) as response:card=response.read(1_000_001)
  if len(card)>1_000_000:raise ValueError('Metadata exceeds 1 MB cap')
  (out/'DATASET_CARD.md').write_bytes(card);report['card_sha256']=hashlib.sha256(card).hexdigest()
  if a.dry_run:report['status']='METADATA_ACQUIRED_NO_SAMPLES'
  elif not a.accept_license:report['status']='LICENSE_REVIEW_REQUIRED_NO_SAMPLES'
  elif a.dataset=='funsd':raise RuntimeError('FUNSD source license must be reviewed manually before acquisition')
  else:
   query=urllib.parse.urlencode({'dataset':s['dataset'],'config':'default','split':'test','offset':0,'length':report['requested_samples']})
   with urllib.request.urlopen('https://datasets-server.huggingface.co/rows?'+query,timeout=30) as response:rows=response.read(5_000_001)
   if len(rows)>5_000_000:raise ValueError('Response exceeds 5 MB cap')
   (out/'sample_rows.json').write_bytes(rows);data=json.loads(rows)
   for i,r in enumerate(data['rows']):
    url=r['row']['image']['src'];host=urllib.parse.urlparse(url).hostname
    if not host or not (host.endswith('.huggingface.co') or host.endswith('.hf.co')):raise ValueError('Image source outside approved dataset hosts')
    with urllib.request.urlopen(url,timeout=30) as response:image=response.read(15_000_001)
    if len(image)>15_000_000:raise ValueError('Sample exceeds 15 MB cap')
    (out/f'sample_{i}.jpg').write_bytes(image);report.setdefault('samples',[]).append({'file':f'sample_{i}.jpg','sha256':hashlib.sha256(image).hexdigest(),'columns':list(r['row'])});report['downloaded_samples']+=1
   report['status']='SAMPLES_ACQUIRED';report['attribution']='Huang et al., ICDAR2019 SROIE; jsdnrs curated repack, CC-BY-4.0. Preserve publisher NOTICE.'
 except Exception as e:report['status']='ACQUISITION_NOT_COMPLETED';report['error']=str(e)[:400]
 Path('data/acquisition').mkdir(parents=True,exist_ok=True);Path(f'data/acquisition/{a.dataset}.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))

if __name__=='__main__':main()
