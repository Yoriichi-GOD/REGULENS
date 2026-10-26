"""Reproduce first-pass nine *manually bounded* alpha crops from a flattened collage.
Requires Pillow. Review/correct masks manually before production use.
Run from anywhere: python path/to/tools/split_decorative_sheet.py
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'assets' / 'decorative-objects-sheet.png'
DEST = ROOT / 'assets' / 'sprites'
DEST.mkdir(parents=True, exist_ok=True)

# 5 top clusters, 4 bottom clusters; deliberately *not* a 3x3 sheet.
CROPS = {
    '01-ivy-book-stack.png': (0, 0, 505, 360),
    '02-standing-rulebooks.png': (500, 0, 990, 370),
    '03-ink-quill-and-letters.png': (945, 0, 1325, 380),
    '04-wax-sealed-dossier.png': (1295, 0, 1765, 375),
    '05-archive-trunk-and-flowers.png': (1740, 0, 2172, 360),
    '06-lantern-and-open-book.png': (0, 350, 840, 724),
    '07-filebox-clock-and-ink.png': (835, 350, 1335, 724),
    '08-hot-drink-and-papers.png': (1290, 350, 1810, 724),
    '09-globe-and-books.png': (1720, 345, 2172, 724),
}

def clear(im, box):
    im.paste((0, 0, 0, 0), box)

im = Image.open(SOURCE).convert('RGBA')
if im.size != (2172, 724):
    raise ValueError(f'Unexpected original sheet size {im.size}, check cropping bounds')
for name, bounds in CROPS.items():
    out = im.crop(bounds)
    w, h = out.size
    # First-pass removal of known adjacent fragments; review edges by eye.
    if name.startswith('01'): clear(out, (w-32, h-85, w, h))
    if name.startswith('03'): clear(out, (0, 0, 50, 235))
    if name.startswith('04'):
        clear(out, (0, 0, 58, 139)); clear(out, (w-35, 180, w, h))
    if name.startswith('05'): clear(out, (0, 230, 52, h))
    if name.startswith('07'):
        clear(out, (0, 0, 88, 138)); clear(out, (0, 0, w, 42))
    if name.startswith('08'):
        clear(out, (0, 0, w, 58)); clear(out, (0, 155, 67, h))
    if name.startswith('09'): clear(out, (0, 0, 130, h))
    bbox = out.getchannel('A').point(lambda p: 255 if p > 8 else 0).getbbox()
    if bbox: out = out.crop(bbox)
    out.save(DEST / name, optimize=True)
    print(name, out.size)
print('Initial crops created. Review all boundaries on transparent and dark checkerboards.')
