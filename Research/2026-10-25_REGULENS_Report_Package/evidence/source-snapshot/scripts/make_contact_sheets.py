import io,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pymupdf as fitz
from PIL import Image,ImageDraw,ImageFont
from backend import db

def render(path):
    if path.suffix=='.pdf':
        with fitz.open(path) as d:
            pix=d[-1].get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False);return Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')
    return Image.open(path).convert('RGB')

def main():
    root=db.ROOT/'data/generated';docs=[json.loads(x) for x in (root/'documents.jsonl').read_text().splitlines()];apps={a['id']:a for a in [json.loads(x) for x in (root/'applications.jsonl').read_text().splitlines()]};out=db.ROOT/'assets/contact_sheets';out.mkdir(parents=True,exist_ok=True)
    groups={'clean':[d for d in docs if apps[d['application_id']]['scenario'] in ('clean','name_punctuation','ledger_without_receipt')][:24],'deficiencies':[d for d in docs if apps[d['application_id']]['scenario'] in ('expired_certificate','institution_id_typo','old_approval_year')][:24],'scan_stress':[d for d in docs if d['transform']!='digital'][:18],'floor_plans':[d for d in docs if d['type']=='FLOOR_PLAN'][:12],'revision_and_duplicate_controls':[d for d in docs if apps[d['application_id']]['scenario'] in ('revision_indicator','duplicate_input','clean')][:24]}
    try:font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
    except OSError:font=ImageFont.load_default(size=18);small=ImageFont.load_default(size=12)
    for name,subset in groups.items():
        columns=4;rows=(len(subset)+columns-1)//columns;sheet=Image.new('RGB',(1600,70+rows*550),'#f2f5ee');draw=ImageDraw.Draw(sheet);draw.text((25,22),'REGULENS / SYNTHETIC ONLY / '+name.replace('_',' ').upper(),font=font,fill='#33563e')
        for i,d in enumerate(subset):
            image=render(root/d['path']);image.thumbnail((365,475));x=20+(i%columns)*400;y=78+(i//columns)*550;sheet.paste(image,(x,y));draw.text((x,y+480),d['id'][:41],font=small,fill='#3c593b');draw.text((x,y+499),f"{apps[d['application_id']]['scenario']} / {d['transform']}",font=small,fill='#6a805d');draw.text((x,y+517),'Expected: '+apps[d['application_id']]['expected_readiness'],font=small,fill='#77866d')
        sheet.save(out/(name+'.png'))
    source=db.ROOT/'assets/screenshots/04-source-outage.png'
    if source.exists():(out/'issuer_states.png').write_bytes(source.read_bytes())
    print('Contact sheets:', ', '.join(groups))

if __name__=='__main__':main()
