#!/bin/bash
# save.sh key  -> saves q_key.png to book/img/key.jpg
python3 -c "
from PIL import Image
Image.open('/mnt/user-data/uploads/Downloads/q_$1.png').convert('RGB').save('book/img/$1.jpg',quality=90)"
echo "$1" >> done.txt
