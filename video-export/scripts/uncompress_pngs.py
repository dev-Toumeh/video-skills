"""Make a render fast: save big PNGs without compression, same name, same pixels. Originals go to <project>/images/originals_compressed/.
python3 uncompress_pngs.py PROJECT_FOLDER          only shows which pictures are slow
python3 uncompress_pngs.py PROJECT_FOLDER --fix    changes them (no render running; restart Resolve afterwards)
Needs Pillow + numpy: python3"""
import sys,os,shutil,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
MIN_MP=.9                                     # smaller pictures cost almost nothing
SKIP={'originals_compressed','exports','node_modules','.venv','icon-venv'}
def slow(root):
    for f in sorted(root.rglob('*.png')):
        if SKIP&set(f.relative_to(root).parts): continue
        try:
            with Image.open(f) as i: w,h=i.size;raw=w*h*len(i.getbands())
        except Exception: continue
        if w*h/1e6>=MIN_MP and f.stat().st_size<.95*raw: yield f,w,h,raw
def fix(root,f):
    keep=root/'images/originals_compressed'/f.relative_to(root);keep.parent.mkdir(parents=True,exist_ok=True)
    if not keep.exists(): shutil.copy2(f,keep)
    new=f.with_name(f.name+'.new')
    with Image.open(f) as i: i.load();i.save(new,format='PNG',compress_level=0,icc_profile=i.info.get('icc_profile'));a=np.asarray(i);m=i.mode
    with Image.open(new) as j: ok=j.mode==m and np.array_equal(np.asarray(j),a)
    if not ok: new.unlink();raise SystemExit(f'pixels differ, nothing changed: {f}')
    os.replace(new,f)
if __name__=='__main__':
    root=Path(sys.argv[1]).expanduser().resolve();L=list(slow(root));go='--fix' in sys.argv
    for f,w,h,raw in L:
        if go: fix(root,f)
        print(('fixed ' if go else 'slow  ')+f'{w*h/1e6:5.1f} MP {f.relative_to(root)}')
    print(len(L),'pictures',('fixed, restart Resolve' if go else '| space needed about %d MB'%(sum(r for *_,r in L)/1e6)))
