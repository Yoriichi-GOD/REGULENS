import json,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def plot(root):
 root=Path(root);s=json.loads((root/'summary.json').read_text());plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#f8faf5','axes.facecolor':'#f8faf5'})
 labels=['PRELIMINARY_COMPLETE','INCOMPLETE','REQUIRES_REVIEW'];matrix=np.array([[s['confusion_matrix'].get(a,{}).get(b,0) for b in labels] for a in labels]);fig,ax=plt.subplots(figsize=(9,6));im=ax.imshow(matrix,cmap='Greens');ax.set_xticks(range(3),['Complete','Incomplete','Requires review']);ax.set_yticks(range(3),['Complete','Incomplete','Requires review']);ax.set_xlabel('Predicted preliminary status');ax.set_ylabel('Procedural oracle');ax.set_title(f'Synthetic holdout confusion matrix (n={s["test_cases"]})',pad=20)
 for i in range(3):
  for j in range(3):ax.text(j,i,str(matrix[i,j]),ha='center',va='center',color='white' if matrix[i,j]>matrix.max()/2 else '#23432c',fontsize=20)
 fig.colorbar(im,ax=ax,label='Cases');fig.tight_layout();fig.savefig(root/'confusion_matrix.png',dpi=180);plt.close(fig)
 fig,ax=plt.subplots(figsize=(10,5));names=[x['name'].replace('Ablation: ','') for x in s['comparisons']];values=[x['status_accuracy']*100 for x in s['comparisons']];bars=ax.barh(names,values,color=['#a7b9a0','#345f48','#ccba92','#b1bac3']);ax.set_xlim(0,110);ax.set_xlabel('Preliminary status accuracy (%)');ax.set_title(f'Same {s["test_cases"]} held-out synthetic cases');ax.invert_yaxis()
 for bar,v in zip(bars,values):ax.text(v+1,bar.get_y()+bar.get_height()/2,f'{v:.1f}%',va='center')
 fig.tight_layout();fig.savefig(root/'pipeline_comparison.png',dpi=180);plt.close(fig)
 samples=s.get('latency_samples_ms',[])
 if samples:
  fig,ax=plt.subplots(figsize=(9,5));ax.hist(samples,bins=35,color='#65876a');ax.set_yscale('log');ax.set_xlabel('Measured extraction time per document (ms), cold and warm mixed');ax.set_ylabel('Documents (log count)');ax.set_title('Actual extraction latency, synthetic mixed digital/scan corpus');fig.tight_layout();fig.savefig(root/'latency_distribution.png',dpi=180);plt.close(fig)
 fig,ax=plt.subplots(figsize=(9,5));m=s['metrics'];ax.bar(['Field exact match','Document class','Evidence reference structure'],[m['field_exact_match']*100,m['class_accuracy']*100,m['evidence_link_rate']*100],color=['#6f9273','#9daf8c','#b7c7a5']);ax.set_ylim(0,110);ax.set_ylabel('Measured percentage');ax.set_title(f'Synthetic evidence checks: {s["documents"]} documents');fig.tight_layout();fig.savefig(root/'field_accuracy.png',dpi=180);plt.close(fig)
 print(root)

if __name__=='__main__':plot(sys.argv[1])
