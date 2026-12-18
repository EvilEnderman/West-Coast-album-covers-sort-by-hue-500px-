import glob, os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))   # folder this script lives in
masters = os.path.join(here, 'masters')
covers = os.path.join(here, 'covers')
os.makedirs(covers, exist_ok=True)

files = glob.glob(os.path.join(masters, '*'))
print(f'Looking in {masters}: {len(files)} files')

for f in files:
    name = os.path.splitext(os.path.basename(f))[0]
    out = os.path.join(covers, name + '.jpg')
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(f):
        print('up to date ', name)
        continue
    im = Image.open(f).convert('RGB')
    im.thumbnail((500, 500), Image.LANCZOS)
    im.save(out, quality=85, optimize=True, progressive=True)
    print('converted  ', name)