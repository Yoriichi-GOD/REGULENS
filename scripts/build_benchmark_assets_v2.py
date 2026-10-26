"""Derive presentation metrics and figures from immutable final-test raw predictions."""
from pathlib import Path
from collections import Counter,defaultdict
import json,csv,math,statistics,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
R=Path(__file__).resolve().parents[1];OUT=R/'docs/sih_presentation_assets';RAW=OUT/'raw';FIG=OUT/'charts';RAW.mkdir(exist_ok=True);FIG.mkdir(exist_ok=True)
def read(p):return json.loads(Path(p).read_text())
def rows(p):return [json.loads(x) for x in Path(p).read_text().splitlines()]
def ratio(a,b):return a/b if b else None
def score(tp,fp,fn,tn=None):return {'tp':tp,'fp':fp,'fn':fn,'tn':tn,'precision':ratio(tp,tp+fp),'recall':ratio(tp,tp+fn),'f1':ratio(2*tp,2*tp+fp+fn),'false_positive_rate':ratio(fp,fp+tn) if tn is not None else None}
def stats(v):return {'n':len(v),'median_ms':statistics.median(v),'p95_ms':sorted(v)[math.ceil(.95*len(v))-1],'max_ms':max(v)}
engines={}
for name,folder in [('baseline','baseline-test'),('candidate','candidate2-test')]:
 path=R/'benchmarks/v2_results'/folder;s=read(path/'summary.json');ds=rows(path/'document_predictions.jsonl');cs=rows(path/'application_predictions.jsonl');ss=rows(path/'source_attempts.jsonl')
 assert len(ds)==s['documents']==384 and len(cs)==s['applications']==96
 fields=defaultdict(Counter);matrix=defaultdict(Counter)
 for d in ds:
  matrix[d['expected_class']][d['predicted_class']]+=1
  for k in set(d['expected_fields'])|set(d['predicted_fields']):
   g=d['expected_fields'];p=d['predicted_fields'];c=fields[k];c['expected']+=k in g;c['predicted']+=k in p
   if k in g and p.get(k)==g[k]:c['tp']+=1
   else:c['fp']+=k in p;c['fn']+=k in g
 assert sum(x['tp'] for x in fields.values())==s['fields']['correct']
 assert sum(matrix[k][k] for k in matrix)==s['classification']['correct']
 assert sum(c['expected_readiness']==c['predicted_readiness'] for c in cs)==s['readiness']['correct']
 perready={}
 for label in ['PRELIMINARY_COMPLETE','INCOMPLETE','REQUIRES_REVIEW']:
  tp=sum(c['expected_readiness']==label and c['predicted_readiness']==label for c in cs);fp=sum(c['expected_readiness']!=label and c['predicted_readiness']==label for c in cs);fn=sum(c['expected_readiness']==label and c['predicted_readiness']!=label for c in cs);tn=len(cs)-tp-fp-fn;perready[label]={**score(tp,fp,fn,tn),'support':tp+fn}
 ocr={}
 for group,qualities in [('all',list(s['quality_strata'])),('clean_scan',['clean_scan']),('degraded_scan',['rotated_scan','blurred_scan','low_resolution','low_contrast','jpeg_scan','unreadable_scan'])]:
  q=[s['quality_strata'][x] for x in qualities];z={k:sum(x.get(k,0) for x in q) for k in ['documents','field_right','field_total','field_char_edits','field_chars','field_word_edits','field_words','page_char_edits','page_chars','page_word_edits','page_words']};z.update({'full_page_cer':ratio(z['page_char_edits'],z['page_chars']),'full_page_wer':ratio(z['page_word_edits'],z['page_words']),'field_value_cer':ratio(z['field_char_edits'],z['field_chars']),'field_value_wer':ratio(z['field_word_edits'],z['field_words'])});ocr[group]=z
 critical=['institution_id','academic_year','approved_intake','valid_through','reference'];crit={k:sum(fields[x][k] for x in critical) for k in ['tp','fp','fn','expected']};crit.update(score(crit['tp'],crit['fp'],crit['fn']));crit['strict_exact']=ratio(crit['tp'],crit['expected'])
 scenarios={x:{'cases':sum(c['scenario']==x for c in cs),'correct_readiness':sum(c['scenario']==x and c['expected_readiness']==c['predicted_readiness'] for c in cs),'unexpected_findings':sum(len(c['unexpected']) for c in cs if c['scenario']==x),'missed_findings':sum(len(c['missed']) for c in cs if c['scenario']==x)} for x in sorted({c['scenario'] for c in cs})}
 offline=[v for v in ss if v['application_id'] in {c['case_id'] for c in cs if c['scenario']=='issuer_offline'}]
 benign=[c for c in cs if c['scenario']=='benign_revision_quotation'];benign_fps=sum('integrity:POTENTIAL_ANOMALY' in c['predicted_findings'] for c in benign)
 derived={'readiness_per_class':perready,'readiness_macro_f1':statistics.mean(x['f1'] for x in perready.values()),'readiness_micro':score(sum(c['expected_readiness']==c['predicted_readiness'] for c in cs),sum(c['expected_readiness']!=c['predicted_readiness'] for c in cs),sum(c['expected_readiness']!=c['predicted_readiness'] for c in cs)),'oracle_readiness':dict(Counter(c['expected_readiness'] for c in cs)),'predicted_readiness':dict(Counter(c['predicted_readiness'] for c in cs)),'incorrect_complete':sum(c['expected_readiness']!='PRELIMINARY_COMPLETE' and c['predicted_readiness']=='PRELIMINARY_COMPLETE' for c in cs),'missed_critical_missing_document':s['case_binary_tasks']['missing_document']['fn'],'ocr':ocr,'critical_fields':crit,'scenarios':scenarios,'offline_source_attempts':len(offline),'offline_not_unavailable':sum(v['status']!='SOURCE_UNAVAILABLE' for v in offline),'benign_revision_cases':len(benign),'benign_revision_false_leads':benign_fps,'incorrect_rule_activations':sum(len(set(c['applied_rules'])-set(c['expected_rules'])) for c in cs),'missed_rule_activations':sum(len(set(c['expected_rules'])-set(c['applied_rules'])) for c in cs),'correct_review_routes':sum(c['expected_readiness']=='REQUIRES_REVIEW' and c['predicted_readiness']=='REQUIRES_REVIEW' for c in cs),'document_latency_by_class':{k:stats([d['latency_ms'] for d in ds if d['expected_class']==k]) for k in sorted(matrix)},'failures':[{'case_id':c['case_id'],'scenario':c['scenario'],'expected':c['expected_readiness'],'actual':c['predicted_readiness'],'missed':c['missed'],'unexpected':c['unexpected']} for c in cs if c['missed'] or c['unexpected'] or c['expected_readiness']!=c['predicted_readiness']]}
 engines[name]={'summary':s,'derived':derived,'raw_folder':str(path.relative_to(R))}
(RAW/'FINAL_TEST_DERIVED.json').write_text(json.dumps(engines,indent=2))
B=engines['baseline']['summary'];C=engines['candidate']['summary'];BD=engines['baseline']['derived'];CD=engines['candidate']['derived'];table=[]
def add(group,metric,b,c,n,unit,limit='',evidence='summary.json'):
 table.append({'benchmark':group,'metric':metric,'baseline':b,'REGULENS':c,'sample_size':n,'unit':unit,'dataset':'v2 frozen test','evidence':f'benchmarks/v2_results/{{baseline-test,candidate2-test}}/{evidence}','limits':limit})
for q in ['all','clean_scan','degraded_scan']:
 for m in ['full_page_cer','full_page_wer','field_value_cer','field_value_wer']:add('A',q+' '+m,BD['ocr'][q][m],CD['ocr'][q][m],CD['ocr'][q]['documents'],'error rate','Full-page and normalized field value populations differ; lower is better; degraded includes unreadable.')
add('B','document class accuracy',B['classification']['accuracy'],C['classification']['accuracy'],384,'proportion','Five truth classes; UNKNOWN is abstention.')
add('B','document class macro F1',B['classification']['macro_f1'],C['classification']['macro_f1'],384,'F1')
for k,v in C['classification']['per_class'].items():
 for m in ['precision','recall','f1']:add('B',k+' '+m,B['classification']['per_class'][k][m],v[m],v['support'],'proportion')
for m in ['strict_exact','precision','recall','f1']:add('C','all fields '+m,B['fields'][m],C['fields'][m],C['fields']['expected'],'field value proportion','Wrong nonempty field counts FP and FN; missing field FN; significant spaces retained.')
add('C','critical fields exact',BD['critical_fields']['strict_exact'],CD['critical_fields']['strict_exact'],CD['critical_fields']['expected'],'field value proportion','Critical set: institution_id,academic_year,intake,valid_through,reference.')
for k in ['valid_through','approved_intake']:add('C',k+' exact',B['fields']['per_field'][k]['strict_exact'],C['fields']['per_field'][k]['strict_exact'],C['fields']['per_field'][k]['expected'],'field value proportion','Explicit supported forms; grouped-thousands corpus coverage absent.')
for task,group in [('missing_document','D'),('all_discrepancies','E'),('identity','E'),('year','E'),('intake','E'),('all_integrity','G'),('duplicate_input','G'),('revision_indicator','G')]:
 for m in ['tp','fp','tn','fn','precision','recall','f1']+(['false_positive_rate'] if group=='G' else []):add(group,task+' '+m,B['case_binary_tasks'][task][m],C['case_binary_tasks'][task][m],96,'count' if m in ['tp','fp','tn','fn'] else 'proportion','Binary presence per application package, not per altered pixel.')
add('F','implemented ACTIVE rule entries',11,11,12,'rule entries','One additional DRAFT entry; not twelve certified legal requirements.')
add('F','officially approved executable interpretations',0,0,11,'rule entries','One inspected research anchor is not official approval of a complete predicate.')
add('F','category/date rule-selection exact',B['rules']['selection_accuracy'],C['rules']['selection_accuracy'],96,'proportion','Independent procedural oracle, not authoritative legal correctness.')
add('F','incorrect rule activations',BD['incorrect_rule_activations'],CD['incorrect_rule_activations'],96,'rule activations')
add('F','correct manual-review routes',BD['correct_review_routes'],CD['correct_review_routes'],CD['oracle_readiness']['REQUIRES_REVIEW'],'cases','Expected review from procedural labels.')
add('G','benign revision quotation false leads',BD['benign_revision_false_leads'],CD['benign_revision_false_leads'],CD['benign_revision_cases'],'cases','Four held-out benign quotations; small, synthetic negative control.')
add('G','PR-AUC','NOT MEASURED','NOT MEASURED',96,'not measured','No continuous anomaly score and no real-forgery labels.')
for key in sorted(set(B['source_verification']['outcomes'])|set(C['source_verification']['outcomes'])):add('H',key,B['source_verification']['outcomes'].get(key,0),C['source_verification']['outcomes'].get(key,0),C['source_verification']['attempts'],'attempts','Local MOCK records only; baseline and candidate attempt totals may differ.')
for k in ['attempts','average_response_construction_ms','live_authorized_attempts','false_live_verified']:add('H',k,B['source_verification'][k],C['source_verification'][k],C['source_verification']['attempts'],'ms' if k.endswith('_ms') else 'attempts','Construction timestamp precedes HMAC; not HTTP or authorized issuer latency.')
add('H','offline attempts incorrectly confirmed',BD['offline_not_unavailable'],CD['offline_not_unavailable'],CD['offline_source_attempts'],'attempts','All offline attempts must remain SOURCE_UNAVAILABLE.')
add('I','readiness correct',B['readiness']['correct'],C['readiness']['correct'],96,'cases')
add('I','readiness exact',B['readiness']['accuracy'],C['readiness']['accuracy'],96,'proportion','Synthetic readiness, not approval accuracy.')
add('I','readiness macro F1',BD['readiness_macro_f1'],CD['readiness_macro_f1'],96,'F1')
for m in ['precision','recall','f1']:add('I','readiness micro '+m,BD['readiness_micro'][m],CD['readiness_micro'][m],96,'proportion')
add('I','incorrect preliminary complete',BD['incorrect_complete'],CD['incorrect_complete'],96,'cases','Only checks this procedural oracle; no real critical-deficiency guarantee.')
add('I','missing-document false negatives',BD['missed_critical_missing_document'],CD['missed_critical_missing_document'],96,'cases')
add('I','structural evidence-reference validity',B['evidence_links']['structural_rate'],C['evidence_links']['structural_rate'],C['evidence_links']['total'],'proportion','Different predicted findings yield different reference counts. Not legal sufficiency or semantic correctness.')
for m in ['median_ms','p95_ms','max_ms']:add('J','extraction '+m,B['timing']['extraction'][m],C['timing']['extraction'][m],384,'ms','Direct extract, mixed first OCR initialization/warm calls on shared desktop.')
for k in ['first_ocr_call_ms','peak_process_tree_rss_bytes','elapsed_seconds']:add('J',k,B['timing'][k],C['timing'][k],1,'bytes' if k.endswith('bytes') else 'seconds' if k.endswith('seconds') else 'ms','One process per engine,20/50ms sampling as documented; no server isolation guarantee.')
for m in ['median_ms','p95_ms']:add('J','cached ingest/check '+m,B['timing']['cached_extraction_ingest_validate'][m],C['timing']['cached_extraction_ingest_validate'][m],96,'ms','Extraction already cached; NOT end-to-end upload latency.')
add('K','same-file readiness change percentage points',0,100*(C['readiness']['accuracy']-B['readiness']['accuracy']),96,'percentage points','Original parser/validator is the baseline; same pretrained OCR, no SOTA claim.')
with (RAW/'BENCHMARK_A_K.csv').open('w',newline='',encoding='utf8') as f:w=csv.DictWriter(f,fieldnames=list(table[0]));w.writeheader();w.writerows(table)
(RAW/'BENCHMARK_A_K.json').write_text(json.dumps(table,indent=2));print('Independent totals and A-K rows:',len(table))
# All figures use native editable SVG text and zero-based axes; raw data accompany them.
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.labelcolor':'#263d50','text.color':'#193447','axes.edgecolor':'#aab6bf'})
BLUE='#236fa1';GOLD='#bc7b23';RED='#ba4553';GREEN='#367f65';GREY='#aab6bf';captions=[]
def figure():return plt.subplots(figsize=(16,9),dpi=100)
def finish(fig,ax,stem,title,caption,raw):
 fig.suptitle(title,x=.07,ha='left',fontsize=23,fontweight='bold');fig.text(.07,.895,'REGULENS | frozen synthetic holdout | 96 packages / 384 document records',fontsize=14,color='#536875');fig.text(.07,.035,caption,fontsize=12,color='#425868',wrap=True);fig.subplots_adjust(left=.11,right=.94,bottom=.2,top=.82);fig.savefig(FIG/(stem+'.svg'));fig.savefig(R/'.runtime/overnight-20261026'/('chart-'+stem+'.png'));plt.close(fig)
 (RAW/(stem+'.json')).write_text(json.dumps(raw,indent=2));captions.append({'file':'charts/'+stem+'.svg','raw':'raw/'+stem+'.json','title':title,'caption':caption,'evaluation_script':'benchmarks/challenge_v2.py','derivation_script':'scripts/build_benchmark_assets_v2.py','sample':'96 held-out packages;384 documents;field denominators given in raw data','synthetic':True})
labels=['Readiness exact','Document class','Strict field exact'];bv=[100*B['readiness']['accuracy'],100*B['classification']['accuracy'],100*B['fields']['strict_exact']];cv=[100*C['readiness']['accuracy'],100*C['classification']['accuracy'],100*C['fields']['strict_exact']];fig,ax=figure();x=np.arange(3)
a=ax.bar(x-.18,bv,.36,color=GREY,label='Preserved original');b=ax.bar(x+.18,cv,.36,color=BLUE,label='Selected candidate');ax.bar_label(a,fmt='%.1f%%',padding=5);ax.bar_label(b,fmt='%.1f%%',padding=5);ax.set_xticks(x,labels);ax.set_ylim(0,110);ax.set_yticks(range(0,101,20));ax.set_ylabel('Exact agreement with procedural oracle (%)');ax.legend(frameon=False,loc='lower left',bbox_to_anchor=(0,1.01),ncols=2);ax.grid(axis='y',alpha=.17);ax.set_axisbelow(True)
finish(fig,ax,'01_accuracy_comparison','Same files, better structured interpretation','Same 96 packages and 384 documents per engine. Fields use '+str(C['fields']['expected'])+' expected values. Original parser baseline; no legal or real-document accuracy claim.',{'labels':labels,'baseline_pct':bv,'candidate_pct':cv,'fields_expected':C['fields']['expected']})
classnames={'EOA_LETTER':'EoA','AFFIDAVIT':'Affidavit','NOC':'NOC','ACCREDITATION_CERTIFICATE':'Accreditation','FLOOR_PLAN':'Floor plan'}
lat=CD['document_latency_by_class'];ks=list(lat);fig,ax=figure();x=np.arange(len(ks));a=ax.bar(x-.18,[lat[k]['median_ms']/1000 for k in ks],.36,color=BLUE,label='Median');b=ax.bar(x+.18,[lat[k]['p95_ms']/1000 for k in ks],.36,color=GOLD,label='p95');ax.bar_label(a,fmt='%.2f',padding=4);ax.bar_label(b,fmt='%.2f',padding=4);ax.set_xticks(x,[classnames[k]+'\n(n='+str(lat[k]['n'])+')' for k in ks]);ax.set_ylim(bottom=0);ax.set_ylabel('Direct extraction time (seconds)');ax.legend(frameon=False);ax.grid(axis='y',alpha=.17);ax.set_axisbelow(True)
finish(fig,ax,'02_extraction_latency','Measured extraction latency by document class','Candidate direct extract; quality mixes differ by class. Includes first OCR initialization and warm calls. Shared Windows CPU; not HTTP upload or human time.',lat)
tasks=['missing_document','all_discrepancies','all_integrity'];fig,ax=figure();x=np.arange(3)
for j,(m,color) in enumerate([('precision',BLUE),('recall',GOLD),('f1',GREEN)]):
 bars=ax.bar(x+(j-1)*.24,[C['case_binary_tasks'][k][m] or 0 for k in tasks],.24,label=m.capitalize(),color=color);ax.bar_label(bars,fmt='%.3f',padding=4,fontsize=12)
ax.set_xticks(x,[label+'\n('+str(C['case_binary_tasks'][task]['tp']+C['case_binary_tasks'][task]['fn'])+' positive / '+str(C['case_binary_tasks'][task]['tn']+C['case_binary_tasks'][task]['fp'])+' negative)' for label,task in zip(['Missing document','Cross-document discrepancy','Integrity review lead'],tasks)]);ax.set_ylim(0,1.16);ax.set_yticks([0,.2,.4,.6,.8,1]);ax.set_ylabel('Precision / recall / F1');ax.legend(frameon=False,ncols=3,loc='upper left');ax.grid(axis='y',alpha=.17);ax.set_axisbelow(True)
finish(fig,ax,'03_validation_reliability','Validation reliability with explicit uncertainty','Binary task presence across 96 packages. Positive/negative counts in raw. Integrity includes absence/unreadability and lexical/duplicate leads; not genuine forgery detection.',{k:C['case_binary_tasks'][k] for k in tasks})
ks=list(C['classification']['per_class']);pred=ks+['UNKNOWN'];mat=np.array([[C['classification']['confusion_matrix'].get(k,{}).get(p,0) for p in pred] for k in ks]);fig,ax=figure();im=ax.imshow(mat,cmap='Blues',vmin=0,vmax=max(1,int(mat.max())));ax.set_xticks(np.arange(len(pred)),[classnames.get(k,'Unknown') for k in pred],rotation=15,ha='right');ax.set_yticks(np.arange(len(ks)),[classnames[k] for k in ks]);ax.set_xlabel('Predicted class (UNKNOWN is abstention)');ax.set_ylabel('True procedural class')
for i in range(len(ks)):
 for j in range(len(pred)):ax.text(j,i,str(mat[i,j]),ha='center',va='center',color='white' if mat[i,j]>mat.max()*.55 else '#16344b',fontsize=18)
fig.colorbar(im,ax=ax,label='Document records',fraction=.035,pad=.04)
finish(fig,ax,'04_document_confusion_matrix','Document classification confusion matrix','384 synthetic held-out document records across five truth classes. Heading-region matching after OCR; UNKNOWN is retained. No learned document classifier was trained.',{'true_labels':ks,'predicted_labels':pred,'counts':mat.tolist()})
tasks=['identity','year','intake','duplicate_input','revision_indicator'];fig,ax=figure();x=np.arange(len(tasks))
for j,(m,color) in enumerate([('tp',BLUE),('fn',RED),('fp',GOLD)]):
 bars=ax.bar(x+(j-1)*.24,[C['case_binary_tasks'][k][m] for k in tasks],.24,label={'tp':'True positive','fn':'Missed positive','fp':'False positive'}[m],color=color);ax.bar_label(bars,padding=4)
ax.set_xticks(x,['Identity','Academic year','Intake','Exact duplicate','Revision wording']);ax.set_ylim(bottom=0);ax.set_ylabel('Packages with task outcome');ax.set_ylim(0,max(C['case_binary_tasks'][k]['tp'] for k in tasks)*1.28);ax.legend(frameon=False,ncols=3,loc='upper left');ax.grid(axis='y',alpha=.17);ax.set_axisbelow(True)
finish(fig,ax,'05_anomaly_outcomes','What was detected, missed or flagged incorrectly','96 packages evaluated per binary task. Negative counts and precision/recall are in raw. Duplicate/revision wording is a review lead; no manipulated-image or authenticity score.',{k:C['case_binary_tasks'][k] for k in tasks})
labels=['PRELIMINARY_COMPLETE','INCOMPLETE','REQUIRES_REVIEW'];correct=[CD['readiness_per_class'][k]['tp'] for k in labels];wrong=[CD['readiness_per_class'][k]['fp'] for k in labels];fig,ax=figure();x=np.arange(3);a=ax.bar(x,correct,color=BLUE,label='Correct oracle class');b=ax.bar(x,wrong,bottom=correct,color=GOLD,label='Incorrect oracle class');ax.bar_label(a,label_type='center',color='white');ax.set_ylim(0,max(a+b for a,b in zip(correct,wrong))*1.16);ax.set_xticks(x,['Preliminary complete','Required evidence missing','Officer review required']);ax.set_ylim(bottom=0);ax.set_ylabel('Predicted packages');ax.legend(frameon=False);ax.grid(axis='y',alpha=.17);ax.set_axisbelow(True)
for i,v in enumerate(wrong):
 if v:ax.text(i,correct[i]+v+1,str(v)+' incorrect',ha='center',va='bottom')
finish(fig,ax,'06_review_outcomes','Preliminary review outcomes remain distinct','96 predicted cases. Source-unavailable cases are a subset of officer review, not an extra readiness class. Preliminary complete is not statutory approval.',{'labels':labels,'correct_predictions':correct,'incorrect_predictions':wrong,'oracle_counts':CD['oracle_readiness'],'offline_attempts':CD['offline_source_attempts']})
ks=['institution_id','institution_name','academic_year','approved_intake','valid_through','reference','programme'];fig,ax=figure();y=np.arange(len(ks));a=ax.barh(y+.18,[100*B['fields']['per_field'][k]['strict_exact'] for k in ks],.36,color=GREY,label='Preserved original');b=ax.barh(y-.18,[100*C['fields']['per_field'][k]['strict_exact'] for k in ks],.36,color=BLUE,label='Selected candidate');ax.bar_label(a,fmt='%.1f',padding=4,fontsize=11);ax.bar_label(b,fmt='%.1f',padding=4,fontsize=11);ax.set_yticks(y,[k.replace('_',' ').capitalize() for k in ks]);ax.invert_yaxis();ax.set_xlim(0,112);ax.set_xticks(range(0,101,20));ax.set_xlabel('Strict normalized exact match (%)');ax.legend(frameon=False,loc='lower right');ax.grid(axis='x',alpha=.17);ax.set_axisbelow(True)
finish(fig,ax,'07_field_reliability','Field reliability: strengths and remaining errors','Same 384 records. Significant spaces remain exact-match errors. Name/programme OCR spacing and character confusions persist; identifiers are never guessed. Raw gives field denominators.',{k:{'baseline':B['fields']['per_field'][k],'candidate':C['fields']['per_field'][k]} for k in ks})
(OUT/'CAPTIONS.json').write_text(json.dumps(captions,indent=2));(OUT/'CAPTIONS.md').write_text('# Measured figure captions\n\nRecommended first: 01 same-file improvement, 07 field strengths/limits, 03 validation reliability. All figures are synthetic measured evidence, not real-world regulatory accuracy.\n\n'+'\n\n'.join('## '+c['file']+'\n\n'+c['caption']+'\n\nRaw: `'+c['raw']+'`. Evaluation: `benchmarks/challenge_v2.py`.' for c in captions));print('Seven editable figures with raw JSON and captions saved.')
