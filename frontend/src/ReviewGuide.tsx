import {ArrowRight, CheckCircle2, FileText, Info, TriangleAlert} from 'lucide-react';
type Json=Record<string,any>;
const name=(v:string)=>v?.replaceAll('_',' ').toLowerCase().replace(/^./,c=>c.toUpperCase())||'Unknown';

export function CaseGuide({application,onSelect,onChecklist}:{application:Json,onSelect:(f:Json)=>void,onChecklist:()=>void}){
 const c=application.review_context;if(!c)return null;
 const first=c.priorities[0],finding=application.findings.find((f:Json)=>f.id===first?.finding_id);
 return <section className="case-guide" aria-label="Case review summary">
  <div className="case-guide-main"><span className="eyebrow">REVIEW THIS CASE</span><h2>{finding?first.action:application.current_run?'No outstanding simulation findings':'Run the first checks'}</h2>
   <p>{finding?first.reason:application.current_run?'The active checklist has no outstanding findings. Preliminary completeness does not grant approval.':'Upload the submitted documents, then run checks to establish what requires attention.'}</p>
   {finding&&<button className="text-link" onClick={()=>onSelect(finding)}>Start with this finding <ArrowRight size={14}/></button>}
   <p className="ranking-note">{c.ranking_basis}</p>
  </div>
  <div className="case-guide-facts"><button className="checklist-link" onClick={onChecklist}><FileText size={16}/><span>Document checklist<strong>{c.checklist_available?`${c.checklist.filter((x:Json)=>x.state==='MISSING').length} missing / ${c.checklist.length} required by simulation`:'No applicable checklist — review required'}</strong></span><ArrowRight size={14}/></button>
   <div className="uncertainty-summary"><Info size={16}/><div><strong>{c.uncertainties.length?`${c.uncertainties.length} checks remain uncertain`:application.current_run?'No unresolved verification flags in this run':'Verification has not run yet'}</strong>{c.uncertainties.slice(0,3).map((f:Json)=><button key={f.finding_id} onClick={()=>onSelect(application.findings.find((x:Json)=>x.id===f.finding_id))}>{f.message}</button>)}</div></div>
   {c.evidence_changed_since_run&&<p role="status" className="stale-evidence">Evidence changed after the last checks. Run checks again before acting on the previous findings.</p>}
  </div>
 </section>;
}
export function EvidenceChecklist({application}:{application:Json}){
 const c=application.review_context;
 if(!c)return <p>Checklist context is unavailable. Run checks before interpreting document presence.</p>;
 return <div className="readable-checklist"><p>Required evidence for <strong>{name(application.category)}</strong>, under the recorded simulation rules. Source authentication and official applicability remain separate.</p>
  {!c.checklist_available&&<p className="error">No active checklist covers the reference date. Policy applicability needs review.</p>}
  <div className="table-scroll"><table><thead><tr><th>Document</th><th>Evidence available</th><th>Simulation rule</th></tr></thead><tbody>{c.checklist.map((item:Json)=><tr key={item.required_by}><td>{name(item.document_type)}</td><td><span className={'checklist-state '+item.state.toLowerCase()}>{item.state==='MISSING'?<TriangleAlert size={14}/>:<CheckCircle2 size={14}/>} {item.state==='MOCK_RECORD'?'In fictional historical record':item.state==='SUBMITTED'?'Submitted':'Missing'}</span></td><td className="mono">{item.required_by}</td></tr>)}</tbody></table></div>
  <p className="form-help">Only active uploaded evidence counts as submitted. A fictional record can satisfy a simulation item without a new upload. Optional or draft-rule documents are excluded from this required list.</p>
  <dl><dt>Reference date</dt><dd>{application.reference_date}</dd><dt>Policy revision</dt><dd className="mono hash-wrap">{c.policy_revision}</dd><dt>Authority</dt><dd>DEMO_INTERPRETATIONS — official applicability unvalidated</dd></dl>
  {c.evidence_changed_since_run&&<p className="stale-evidence">Documents changed after the recorded run; rerun the checks to update its findings.</p>}
 </div>;
}
