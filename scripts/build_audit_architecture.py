"""Editable SVG and Mermaid descriptions of actual local components."""
from pathlib import Path
from html import escape
import math
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs/sih_presentation_assets/architecture';OUT.mkdir(parents=True,exist_ok=True)
def diagram(stem,title,nodes,edges,notes):
 out=['<?xml version="1.0" encoding="UTF-8"?>','<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img">',f'<title>{escape(title)}</title>','<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 Z" fill="#315676"/></marker></defs>','<rect width="1600" height="900" fill="#ffffff"/>',f'<text x="60" y="64" font-family="Arial,sans-serif" font-size="34" font-weight="bold" fill="#142839">{escape(title)}</text>','<text x="60" y="103" font-family="Arial,sans-serif" font-size="20" fill="#596976">REGULENS local prototype | 26 October 2026 | synthetic data and simulation policy</text>']
 lookup={n[0]:n for n in nodes}
 for src,dst,label in edges:
  a=lookup[src];b=lookup[dst];x1,y1=a[1]+a[3]/2,a[2]+a[4]/2;x2,y2=b[1]+b[3]/2,b[2]+b[4]/2
  if abs(x1-x2)>abs(y1-y2):x1+=a[3]/2*(1 if x2>x1 else -1);x2-=b[3]/2*(1 if x2>x1 else -1)
  else:y1+=a[4]/2*(1 if y2>y1 else -1);y2-=b[4]/2*(1 if y2>y1 else -1)
  out.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#315676" stroke-width="2.5" fill="none" marker-end="url(#arrow)"/>')
  length=math.hypot(x2-x1,y2-y1)
  if length:
   ux=(x2-x1)/length;uy=(y2-y1)/length
   out.append(f'<polygon points="{x2},{y2} {x2-11*ux+5*uy},{y2-11*uy-5*ux} {x2-11*ux-5*uy},{y2-11*uy+5*ux}" fill="#315676"/>')
  if label:out.append(f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-10}" text-anchor="middle" font-family="Arial,sans-serif" font-size="16" fill="#315676">{escape(label)}</text>')
 for key,x,y,w,h,heading,lines,kind in nodes:
  color='#A16B22' if kind=='mock' else '#6C7A87' if kind=='planned' else '#315676';dash=' stroke-dasharray="8 5"' if kind in ['mock','planned'] else '';fill='#FFF9ED' if kind=='mock' else '#F4F6F8' if kind=='planned' else '#F6FAFD'
  out.append(f'<g id="{key}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{color}" stroke-width="2"{dash}/><text x="{x+17}" y="{y+31}" font-family="Arial,sans-serif" font-size="23" font-weight="bold" fill="#142839">{escape(heading)}</text>')
  for i,line in enumerate(lines):out.append(f'<text x="{x+17}" y="{y+65+i*27}" font-family="Arial,sans-serif" font-size="19" fill="#304455">{escape(line)}</text>')
  out.append('</g>')
 for i,n in enumerate(notes):out.append(f'<text x="60" y="{810+i*28}" font-family="Arial,sans-serif" font-size="18" fill="#596976">{escape(n)}</text>')
 out.append('</svg>');(OUT/(stem+'.svg')).write_text('\n'.join(out),encoding='utf8')

diagram('A_system_architecture','A  End-to-end system architecture',[
 ('ui',60,160,310,145,'Submission interface',['React / TypeScript / Vite','Synthetic identity and category','Upload; explicit Run checks'],'actual'),
 ('api',445,160,310,145,'Secure API ingestion',['FastAPI; resource authorization','Extension, magic, size guards','15 MiB; parser timeout 75 s'],'actual'),
 ('parser',830,160,310,145,'Document worker',['Subprocess, page/pixel budgets','PyMuPDF text or RapidOCR','Segments and source boxes'],'actual'),
 ('fields',1210,160,330,145,'Structured evidence',['Heading-region class matching','Source-line field interpretation','Explicit extraction uncertainty'],'actual'),
 ('store',445,415,310,145,'Persisted evidence',['SQLite records and run snapshots','SHA-256 addressed originals','History; application audit chain'],'actual'),
 ('rules',830,415,310,145,'Simulation validation',['Category/date simulation rules','Document and history comparison','Findings retain evidence links'],'actual'),
 ('issuer',1210,415,330,145,'Fictional issuer adapter',['MOCK local registry only','HMAC response integrity','No authorized source network'],'mock'),
 ('report',60,660,310,125,'Preliminary report',['ReportLab PDF and JSON','No approval or authenticity claim'],'actual'),
 ('review',445,660,310,125,'Human review',['Actor, reason, disposition','Rectification and resubmission'],'actual'),
 ('evidence',830,660,310,125,'Review workbench',['Selected finding and original','Checklist and priority rationale'],'actual')],
 [('ui','api',''),('api','parser',''),('parser','fields',''),('api','store','retain'),('fields','rules',''),('store','rules','history'),('rules','issuer',''),('issuer','rules',''),('rules','evidence',''),('evidence','review',''),('review','report','export')],
 ['Solid nodes: implemented local functions. Dashed amber node: local mock integration, not a government service.', 'Production identity, real issuer adapters and PDF certificate trust remain outside the verified implementation.'])
(OUT/'A_system_architecture.mmd').write_text('''flowchart LR
 UI[React and TypeScript submission] --> API[FastAPI authentication and upload guards]
 API --> Store[(SQLite and SHA256 original blobs)]
 API --> Worker[Parser subprocess with timeout]
 Worker --> Text[PyMuPDF embedded text or RapidOCR ONNX CPU]
 Text --> Fields[Heading class and field source boxes]
 Fields --> Rules[Category and date selected simulation rules]
 Store --> Rules
 Rules --> Mock[MOCK local issuer registry and response HMAC]
 Mock --> Rules
 Rules --> Evidence[Evidence linked findings and readable checklist]
 Evidence --> Human[Human disposition and rectification]
 Human --> Export[Preliminary PDF and JSON report]
 Human --> Rerun[New evidence and explicit rerun]
 Rerun --> API
 classDef mocked fill:#fff9ed,stroke:#a16b22,stroke-dasharray:8 5
 class Mock mocked
''',encoding='utf8')
diagram('B_document_intelligence','B  Document intelligence pipeline',[
 ('input',60,165,310,145,'Original bytes',['PDF, PNG or JPEG','No document-directed tools','Reject active/encrypted PDFs'],'actual'),
 ('page',445,165,310,145,'Page preparation',['Embedded PDF line geometry','Low-text PDF rasterization','Raster image loaded as RGB'],'actual'),
 ('ocr',830,165,310,145,'Text route',['Embedded text preferred','RapidOCR when raster / low text','Detection, angle and recognition'],'actual'),
 ('segments',1210,165,330,145,'Source segments',['Text, page, normalized boxes','OCR score is uncalibrated','No authenticity confidence'],'actual'),
 ('classfields',830,435,710,145,'Classification and field extraction',[
 'Heading source-region match; UNKNOWN remains explicit',
 'Seven field labels; slope-aware rows; explicit date and numeric forms',
 'Original recognized text, field values and source regions are retained'],'actual'),
 ('checks',445,435,310,145,'Validation and leads',['ID / year / intake / expiry checks','SHA256 duplicate bytes','Explicit revision wording only'],'actual'),
 ('output',60,435,310,145,'Evidence and review',['Missing critical fields: review','Unavailable issuer: unresolved','Human checks original evidence'],'actual'),
 ('planned',445,670,695,110,'Outside implemented baseline',['No trained forgery model, PDF signature trust or authorized issuer','Geometric preprocessing must demonstrate validation benefit first'],'planned')],
 [('input','page',''),('page','ocr',''),('ocr','segments',''),('segments','classfields',''),('classfields','checks',''),('checks','output','')],
 ['The OCR route uses pretrained bundled models; no REGULENS model training or fine-tuning is performed.', 'Candidate interpretation aligns source rows and explicit values; it does not guess OCR characters or establish authenticity.'])
(OUT/'B_document_intelligence.mmd').write_text('''flowchart LR
 Bytes[Original PDF PNG JPEG] --> Guards[Magic size page pixel and active-content guards]
 Guards --> Page[PDF lines or RGB raster]
 Page --> Gate{Embedded text sufficient?}
 Gate -->|yes| Embedded[PyMuPDF text and boxes]
 Gate -->|no| OCR[RapidOCR pretrained detection angle recognition on CPU]
 Embedded --> Segments[Text page source boxes]
 OCR --> Segments
 Segments --> Class[Heading classification or UNKNOWN]
 Segments --> Fields[Geometry-aware source rows and explicit date numeric values]
 Class --> Checks[Submitted class and critical-field checks]
 Fields --> Checks
 Checks --> Leads[Duplicate bytes and explicit revision wording]
 Leads --> Human[Unresolved evidence goes to human review]
 Planned[Not implemented: learned forgery and PDF trust-chain verification]
 classDef planned fill:#f4f6f8,stroke:#6c7a87,stroke-dasharray:8 5
 class Planned planned
''',encoding='utf8')
diagram('C_regulatory_decision','C  Preliminary regulatory decision pipeline',[
 ('category',60,165,320,140,'Application context',['User-selected category','Reference date and submission','Category is not AI inferred'],'actual'),
 ('policy',455,165,320,140,'Versioned policy selection',['ACTIVE pack and date range','ACTIVE category-specific rules','DRAFT rules excluded'],'actual'),
 ('checks',850,165,320,140,'Documentary checks',['Required / submitted / mock record','Date, identity, year and intake','Source and infrastructure flags'],'actual'),
 ('findings',1245,165,295,140,'Linked findings',['Original source or record','Rule revision and run snapshot','Unknowns stay unresolved'],'actual'),
 ('outcomes',60,435,1110,140,'Three preliminary readiness outcomes',[
 'Required simulation evidence missing: INCOMPLETE',
 'Other unresolved finding or uncovered policy: REQUIRES_REVIEW',
 'No outstanding applicable simulation findings: PRELIMINARY_COMPLETE'],'actual'),
 ('human',1245,435,295,140,'Demo reviewer',[
 'Inspect linked sources', 'Reason or evidence request', 'No statutory approval'],'actual'),
 ('history',455,675,715,110,'Retained accountability',[
 'Earlier originals, policy snapshots and reviewer actions are retained',
 'New evidence requires a rerun; a review note does not resolve findings'],'actual')],
 [('category','policy',''),('policy','checks',''),('checks','findings',''),('findings','outcomes',''),('outcomes','human',''),('human','history','retain')],
 ['Three readiness outcomes are branches from the stored check result, not official regulatory determinations.', 'Source handbook anchors aid traceability; executable predicates remain DEMO_INTERPRETATIONS until qualified review.'])
(OUT/'C_regulatory_decision.mmd').write_text('''flowchart TD
 Category[Selected category and reference date] --> Pack{Active applicable simulation pack?}
 Pack -->|no| PolicyReview[Policy applicability unresolved]
 Pack -->|yes| Rules[Filter ACTIVE rules by category; retain revision]
 Rules --> Checks[Required documents plus date identity year intake and mock-source checks]
 Checks --> Missing{Required evidence missing?}
 Missing -->|yes| Incomplete[INCOMPLETE]
 Missing -->|no| Uncertain{Any other unresolved finding?}
 Uncertain -->|yes| Review[REQUIRES_REVIEW]
 Uncertain -->|no| Complete[PRELIMINARY_COMPLETE]
 PolicyReview --> Review
 Incomplete --> Human[Human inspects source and records reason]
 Review --> Human
 Complete --> Human
 Human --> Audit[Retained run originals and application audit]
 Human --> Rectify[Local rectification request]
 Rectify --> Resubmit[New submission version and explicit rerun]
 Resubmit --> Category
''',encoding='utf8')
print('Three editable SVG/Mermaid pairs saved')
