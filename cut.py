"""Cut objects out of photos: python3 cut.py objects/bag objects/box
Reads objects/bag.jpg, writes objects/bag_cut.png trimmed to the object."""
import sys
from rembg import remove, new_session
from PIL import Image
s = new_session('isnet-general-use')
for n in sys.argv[1:]:
    n = n[:-4] if n.endswith('.jpg') else n
    o = remove(Image.open(n + '.jpg').convert('RGB'), session=s)
    box = o.split()[3].point(lambda v: 255 if v > 60 else 0).getbbox()
    o = o.crop(box); o.save(n + '_cut.png'); print(n, o.size)
