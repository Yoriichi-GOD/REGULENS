from pathlib import Path
root=Path(__file__).resolve().parents[1];out=root/'assets/diagrams';out.mkdir(parents=True,exist_ok=True)
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="720" viewBox="0 0 1440 720"><defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#6c8d72"/></marker></defs><rect width="1440" height="720" fill="#f6f8f3"/><g font-family="Arial,sans-serif" fill="#294934"><text x="60" y="65" font-size="30">REGULENS / SIH26261</text><text x="60" y="100" font-size="17" fill="#718267">Implemented local evidence flow and trust boundaries</text><rect x="45" y="150" width="1350" height="420" rx="15" fill="none" stroke="#adc0a0" stroke-dasharray="9 6"/><text x="65" y="180" font-size="14">LOOPBACK-ONLY SYNTHETIC DEMONSTRATION</text>'''
nodes=[(70,230,190,'Applicant evidence','PDF / PNG / JPEG'),(310,230,190,'Ingestion defense','Magic / limits / SHA-256'),(550,230,190,'Text acquisition','Embedded text / ONNX OCR'),(790,230,240,'Evidence &amp; rules','Coordinates / category / revision'),(1080,230,260,'Officer workbench','Inspect / correct / review')]
for x,y,w,t,d in nodes:svg+=f'<rect x="{x}" y="{y}" width="{w}" height="100" rx="8" fill="#e9f0e1" stroke="#bdcdb0"/><text x="{x+15}" y="{y+35}" font-size="18">{t}</text><text x="{x+15}" y="{y+65}" font-size="13">{d}</text>'
for x1,x2 in [(260,310),(500,550),(740,790),(1030,1080)]:svg+=f'<path d="M{x1} 280H{x2-8}" stroke="#6c8d72" fill="none" marker-end="url(#a)"/>'
svg+='''<rect x="310" y="410" width="430" height="100" rx="8" fill="#fff" stroke="#bdcdb0"/><text x="330" y="445" font-size="18">Protected SQLite + immutable original blobs</text><text x="330" y="477" font-size="13">Historical runs, interpretations, review actions and hash-linked audit</text><rect x="790" y="410" width="240" height="100" rx="8" fill="#f4ebd9" stroke="#d7c8a7"/><text x="807" y="445" font-size="17">MOCK issuer registry</text><text x="807" y="475" font-size="13">Local HMAC / explicit outage</text><path d="M910 410V338" stroke="#6c8d72" fill="none" marker-end="url(#a)"/><rect x="1080" y="410" width="260" height="100" rx="8" fill="#e9f0e1" stroke="#bdcdb0"/><text x="1100" y="445" font-size="18">Preliminary report</text><text x="1100" y="477" font-size="13">JSON / PDF + evidence + audit</text><path d="M1210 330V400" stroke="#6c8d72" fill="none" marker-end="url(#a)"/><text x="65" y="620" font-size="18">OUTSIDE THE DEMO TRUST BOUNDARY</text><text x="65" y="655" font-size="16" fill="#8c866e">Real AICTE / issuer systems require authorization. Physical inspections and final regulatory decisions remain external.</text></g></svg>'''
(out/'architecture.svg').write_text(svg)
(out/'permissions.mmd').write_text('''flowchart LR
 Applicant[Applicant: own institution] --> Upload[Upload and rectify]
 Officer[Scrutiny officer] --> Review[Checks, corrections, preliminary review]
 Admin[Policy administrator] --> Policy[Version simulation rules]
 Auditor[Auditor and demo visitor] --> Read[Read evidence and audit]
 Upload --> Auth[Server authorization and tenant check]
 Review --> Auth
 Policy --> Auth
 Read --> Auth
 Auth --> Store[Evidence store and history]
''')
print(out)
