"""Resource-bounded document worker. Input text is never executed or used as instructions."""
import io
import json
import re
import sys
import warnings
from pathlib import Path

import pymupdf as fitz
from PIL import Image

MAX_PAGES = 25
MAX_PIXELS = 24_000_000
HEADINGS = {"EOA_LETTER":"EXTENSION OF APPROVAL", "AFFIDAVIT":"AFFIDAVIT", "NOC":"NO OBJECTION CERTIFICATE", "ACCREDITATION_CERTIFICATE":"ACCREDITATION CERTIFICATE", "FLOOR_PLAN":"FLOOR PLAN"}
PATTERNS = {
    "institution_id": r"(?:Institution\s*ID|Permanent\s*ID)\s*[:=]\s*([A-Z0-9]+(?:\s*-\s*[A-Z0-9]+)+)",
    "institution_name": r"(?:Institution\s*name|Institution)\s*[:=]\s*([^\n]+)",
    "academic_year": r"(?:Academic\s*year|Approval\s*year)\s*[:=]\s*(20\d{2}\s*-\s*\d{2})",
    "approved_intake": r"(?:Approved\s*intake|Sanctioned\s*intake)\s*[:=]\s*(\d[\d,]*)\s*$",
    "valid_through": r"(?:Valid\s*through|Valid\s*until|Expiry\s*date)\s*[:=]\s*(\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{4}|\d{1,2}\s*[A-Za-z]{3,9}\s*\d{4})",
    "reference": r"(?:Reference|Certificate\s*ref)\s*[:=]\s*([A-Z0-9]+(?:\s*-\s*[A-Z0-9]+)*)",
    "programme": r"Programme\s*[:=]\s*([^\n]+)",
}
_ocr = None

def ocr_segments(image):
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr = RapidOCR(intra_op_num_threads=2, inter_op_num_threads=2)
    import numpy as np
    result, _ = _ocr(np.array(image.convert("RGB")))
    width, height = image.size
    return [{"text":r[1], "bbox_norm":[min(x[0] for x in r[0])/width, min(x[1] for x in r[0])/height, max(x[0] for x in r[0])/width, max(x[1] for x in r[0])/height], "quad_norm":[[point[0]/width,point[1]/height] for point in r[0]], "confidence":round(float(r[2]),4)} for r in (result or [])]


def grouped_lines(segments):
    """Join columns only within a physical source line and page; preserve source geometry."""
    import statistics
    slopes = {}
    for page in {s["page"] for s in segments}:
        measured=[]
        for item in segments:
            q=item.get("quad_norm");b=item["bbox_norm"]
            if item["page"]!=page or not q or b[2]-b[0]<.15:continue
            dx=(q[1][0]+q[2][0]-q[0][0]-q[3][0])/2
            dy=(q[1][1]+q[2][1]-q[0][1]-q[3][1])/2
            if dx and abs(dy/dx)<.1:measured.append(dy/dx)
        slopes[page]=statistics.median(measured) if measured else 0
    def row_y(item):
        b=item["bbox_norm"];return (b[1]+b[3])/2-slopes[item["page"]]*(b[0]+b[2])/2
    groups = []
    for segment in sorted(segments, key=lambda s: (s["page"],row_y(s),s["bbox_norm"][0])):
        b=segment["bbox_norm"];cy=row_y(segment);height=b[3]-b[1]
        group=next((g for g in reversed(groups) if g["page"]==segment["page"] and abs(g["cy"]-cy)<=.45*min(g["height"],height)),None)
        if group is None:groups.append({"page":segment["page"],"cy":cy,"height":height,"parts":[segment]})
        else:group["parts"].append(segment)
    result=[]
    for group in groups:
        parts=sorted(group["parts"],key=lambda s:s["bbox_norm"][0]);boxes=[s["bbox_norm"] for s in parts]
        result.append({**parts[0],"text":" ".join(s["text"] for s in parts),"bbox_norm":[min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes)],"parts":parts})
    return result


def canonical_value(key,value):
    if key=="approved_intake":
        if not re.fullmatch(r"(?:\d+|\d{1,3}(?:,\d{3})+)",value):raise ValueError("Ambiguous numeric grouping")
        return int(value.replace(",",""))
    if key in {"institution_id","reference","academic_year"}:return re.sub(r"\s*-\s*","-",value)
    if key=="valid_through":
        from datetime import datetime
        compact=re.sub(r"\s+","",value)
        for fmt in ["%Y-%m-%d","%d/%m/%Y","%d-%m-%Y","%d%b%Y","%d%B%Y"]:
            try:return datetime.strptime(compact,fmt).date().isoformat()
            except ValueError:pass
        return value  # invalid values remain inspectable and the validity check must abstain
    return value


def parse_fields(segments):
    fields=[]
    for line in grouped_lines(segments):
        for key,pattern in PATTERNS.items():
            match=re.match(pattern,line["text"].strip(),re.I)
            if not match or any(f["field_key"]==key for f in fields):continue
            value=match.group(1).strip()
            try:normalized=canonical_value(key,value)
            except ValueError:continue
            source=next((s for s in line["parts"] if value in s["text"]),line)
            fields.append({k:v for k,v in {**source,"field_key":key,"value":value,"normalized_value":normalized,"normalization":"EXPLICIT_DATE_NUMERIC_LABEL_V2","source_offset":match.start(1),"review_status":"MACHINE_EXTRACTED"}.items() if k!="parts"})
    return fields


def heading_class(segments):
    # A matching heading must appear in the upper page region, not merely in quoted body text.
    for segment in segments:
        if segment["bbox_norm"][1]>.30:continue
        folded=re.sub(r"[^A-Z0-9]","",segment["text"].upper())
        for kind,title in HEADINGS.items():
            if folded==re.sub(r"[^A-Z0-9]","",title):return kind
    return "UNKNOWN"


def declared_revision(segment,phrase):
    text=segment["text"].upper();compact=re.sub(r"\s+","",text);target=re.sub(r"\s+","",phrase)
    if target not in compact:return False
    if re.search(r"(?:NOT|NEVER)(?:A|AN)?"+re.escape(target),compact):return False
    if any(marker in compact for marker in ["TRAININGNOTE","EXAMPLEONLY","QUOTEDPHRASE"]):return False
    return True


def extract(path, use_ocr=True):
    data = Path(path).read_bytes()
    pages, segments = [], []
    if data.startswith(b"%PDF-"):
        with fitz.open(stream=data, filetype="pdf") as doc:
            if doc.is_encrypted or len(doc) > MAX_PAGES or not len(doc):
                raise ValueError("Encrypted, empty or over-page-limit PDF")
            if doc.embfile_count() or doc.get_xml_metadata() or doc.pdf_catalog() and "/JavaScript" in doc.xref_object(doc.pdf_catalog()):
                raise ValueError("Embedded content is not accepted in this prototype")
            if doc.xref_length()>40000:
                raise ValueError("PDF object budget exceeded")
            for xref in range(1,doc.xref_length()):
                obj=doc.xref_object(xref)
                if any(token in obj for token in ("/JavaScript","/JS ","/Launch","/OpenAction","/EmbeddedFile")):
                    raise ValueError("Active PDF content is not accepted")
            for index, p in enumerate(doc):
                if p.rect.width * p.rect.height * 4 > MAX_PIXELS:
                    raise ValueError("Page exceeds pixel budget")
                page_segments = []
                blocks = p.get_text("dict")["blocks"]
                for block in blocks:
                    for line in block.get("lines", []):
                        text = "".join(s["text"] for s in line["spans"])
                        box = line["bbox"]
                        if text.strip():
                            page_segments.append({"text":text, "bbox_norm":[box[0]/p.rect.width, box[1]/p.rect.height, box[2]/p.rect.width, box[3]/p.rect.height], "confidence":None})
                engine = "EMBEDDED_TEXT"
                if sum(len(s["text"]) for s in page_segments) < 35 and use_ocr:
                    pix = p.get_pixmap(matrix=fitz.Matrix(1.7,1.7), alpha=False)
                    image = Image.open(io.BytesIO(pix.tobytes("png")))
                    page_segments = ocr_segments(image)
                    engine = "RAPIDOCR_ONNX"
                pages.append({"page":index+1,"engine":engine,"width":p.rect.width,"height":p.rect.height})
                segments.extend([{**s,"page":index+1,"engine":engine} for s in page_segments])
    else:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            image = Image.open(io.BytesIO(data))
            if image.width*image.height > MAX_PIXELS:
                raise ValueError("Image exceeds pixel budget")
            image.load()
        page_segments = ocr_segments(image) if use_ocr else []
        pages = [{"page":1,"engine":"RAPIDOCR_ONNX" if use_ocr else "UNAVAILABLE","width":image.width,"height":image.height}]
        segments = [{**s,"page":1,"engine":pages[0]["engine"]} for s in page_segments]
    text = "\n".join(s["text"] for s in segments)
    kind = heading_class(segments)
    fields = parse_fields(segments)
    signals = []
    # Reproducible lexical indicators are review leads, not image tamper detection.
    for phrase, reason in [("CORRECTION PENDING", "Document explicitly marks a correction pending; issuer confirmation is needed."), ("MODIFIED COPY", "Document describes itself as a modified copy; compare the issuing record.")]:
        source = next((s for s in segments if declared_revision(s,phrase)), None)
        if source:
            signals.append({"type":"DECLARED_REVISION_INDICATOR","reason":reason,"evidence":source,"statistic":1,"config_version":"lexical-v1"})
    return {"pages":pages,"segments":segments,"text":text,"fields":fields,"classification":kind,"classification_method":"HEADING_SOURCE_REGION_V2","signals":signals,"signature_status":"NOT_VERIFIED","quality":"READABLE" if fields else "MANUAL_REVIEW_REQUIRED"}

if __name__ == "__main__":
    try:
        print(json.dumps(extract(sys.argv[1], "--no-ocr" not in sys.argv)))
    except Exception as e:
        print(json.dumps({"error":str(e)[:250]}))
        sys.exit(2)
