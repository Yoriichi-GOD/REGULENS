"""Prepare supplied decorative art; never touches application evidence.

The brief explicitly permits geometric masks/crops. Originals stay in the kit.
"""
from pathlib import Path
import hashlib,json,shutil
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
KIT=ROOT/'REGULENS_Pixel_Noir_Codex_Kit'
OUT=ROOT/'frontend/public/regulens/pixel-noir'
QA=ROOT/'assets/pixel-noir/asset-qa'

def prepare():
    OUT.mkdir(parents=True,exist_ok=True);(OUT/'sprites').mkdir(exist_ok=True);QA.mkdir(parents=True,exist_ok=True)
    # Keep the full user-supplied study unchanged; the browser owns responsive crops.
    shutil.copyfile(KIT/'assets/Moonlit Cherry Blossom Study.png',OUT/'moonlit-cherry-blossom-study.png')
    header=Image.open(KIT/'assets/header-panorama.png')
    # Crop away the entire baked sign (camera + raster brand). Keep one baked cat.
    header.crop((560,0,1983,405)).save(OUT/'header-archive.webp',quality=93,method=6)
    Image.open(KIT/'assets/workspace-background.png').save(OUT/'workspace-background.webp',quality=88,method=6)
    for name,size in [('postal-camera-pixel-variant.png',160),('red-postbox.png',160),('bankers-lamp.png',320)]:
        im=Image.open(KIT/'assets'/name).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((size,size),Image.Resampling.LANCZOS)
        im.save(OUT/name,optimize=True)
    camera=Image.open(OUT/'postal-camera-pixel-variant.png');camera.thumbnail((64,64),Image.Resampling.LANCZOS);canvas=Image.new('RGBA',(64,64));canvas.paste(camera,((64-camera.width)//2,(64-camera.height)//2));canvas.save(OUT/'favicon.png')
    results=[];previews=[]
    for name in sorted((KIT/'assets/sprites').glob('*.png')):
        im=Image.open(name).convert('RGBA');alpha=np.array(im.getchannel('A'));n,labels,stats,_=cv2.connectedComponentsWithStats((alpha>20).astype('uint8'),8)
        main=1+np.argmax(stats[1:,4]);keep=labels==main
        # Keep the complete primary cluster. Remove separate neighboring scraps,
        # clipped foliage and tiny isolated edge fragments from rectangular cuts.
        alpha[~keep]=0
        cleaned=Image.fromarray(np.dstack([np.array(im)[:,:,:3],alpha]).astype('uint8'),'RGBA')
        bounds=cleaned.getbbox()
        if bounds:cleaned=cleaned.crop(bounds)
        # Transparent safety border makes final-display corner alpha explicit.
        padded=Image.new('RGBA',(cleaned.width+8,cleaned.height+8));padded.paste(cleaned,(4,4));cleaned=padded
        # Four flattened clusters have genuinely sliced primary contours. Keep
        # reproducible outputs but omit them from the UI rather than invent art.
        status='OMITTED_PRIMARY_CONTOUR_CLIPPED' if name.name[:2] in ['03','05','08','09'] else 'PASS_REVIEW_AT_DISPLAY_SIZE'
        cleaned.save(OUT/'sprites'/name.name,optimize=True)
        results.append({'file':name.name,'input_size':im.size,'output_size':cleaned.size,'alpha_corners':[cleaned.getpixel(pt)[3] for pt in [(0,0),(cleaned.width-1,0),(0,cleaned.height-1),(cleaned.width-1,cleaned.height-1)]],'removed_separate_fragments':n-2,'qa':status,'method':'Largest primary alpha component; 4px transparent border; originals retained'})
        previews.append((name.name,cleaned,status))
    sheet=Image.new('RGB',(1200,1020),'#080705');draw=ImageDraw.Draw(sheet)
    try:font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
    except OSError:font=ImageFont.load_default(size=14)
    for i,(name,im,status) in enumerate(previews):
        x=i%3*400;y=i//3*340
        for yy in range(y+15,y+290,16):
            for xx in range(x+12,x+388,16):draw.rectangle((xx,yy,xx+15,yy+15),fill='#292118' if (xx//16+yy//16)%2 else '#141310')
        im=im.copy();im.thumbnail((240,220),Image.Resampling.LANCZOS);sheet.paste(im,(x+(400-im.width)//2,y+35+(220-im.height)//2),im)
        draw.text((x+16,y+297),name,font=font,fill='#edc99a');draw.text((x+16,y+317),status,font=font,fill='#b5a089')
    sheet.save(QA/'sprites-after-checkerboard.png')
    data={'source_kit':KIT.name,'active_header':'moonlit-cherry-blossom-study.png','header_source':'assets/Moonlit Cherry Blossom Study.png','header_crop':'Responsive CSS cover crop; original source bytes retained','legacy_header_crop':[560,0,1983,405],'header_reason':'Full-width study fills the header; no baked brand or additional cat overlay','sprites':results,'originals_modified':False,'evidence_files_modified':False,'outputs':[]}
    for p in OUT.rglob('*'):
        if p.is_file():data['outputs'].append({'file':str(p.relative_to(OUT)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    (QA/'asset-manifest.json').write_text(json.dumps(data,indent=2));print(json.dumps({'outputs':len(data['outputs']),'runtime_bytes':sum(p['bytes'] for p in data['outputs']),'qa':str(QA)},indent=2))
if __name__=='__main__':prepare()

