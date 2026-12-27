# Writes a 480 px wide copy of every larger picture into src/photos/sizes/, for phones and small frames (srcset in build.py).
# Needs Pillow: pip install pillow && python3 tools/make_sizes.py. Run it after adding or renaming a picture in src/photos/.
import os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'photos')
os.makedirs(os.path.join(D, 'sizes'), exist_ok=True)
for f in sorted(os.listdir(D)):
    if not f.endswith('.webp') or f.startswith('abhishek'): continue   # the portrait has its own sizes
    im = Image.open(os.path.join(D, f))
    if im.width < 640: continue
    out = os.path.join(D, 'sizes', f[:-5] + '-480.webp')
    im.convert('RGB').resize((480, round(im.height * 480 / im.width)), Image.LANCZOS).save(out, quality=78, method=6)
    print(f, im.size, os.path.getsize(os.path.join(D, f)) // 1024, '->', os.path.getsize(out) // 1024, 'KB')
