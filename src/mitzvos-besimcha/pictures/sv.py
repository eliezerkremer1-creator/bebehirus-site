# sv.py name1 name2 ... -> saves q_name.png to book/img/<key>.jpg (key = name without _vN)
import sys,re
from PIL import Image
for n in sys.argv[1:]:
    k=re.sub(r'_v\d+$','',n)
    Image.open(f'/mnt/user-data/uploads/Downloads/q_{n}.png').convert('RGB').save(f'book/img/{k}.jpg',quality=90)
    open('done.txt','a').write(k+'\n'); print('saved',k)
