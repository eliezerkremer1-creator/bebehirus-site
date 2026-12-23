#!/bin/bash
# usage: view.sh name key  -> resize preview
python3 -c "
from PIL import Image
im=Image.open('/mnt/user-data/uploads/Downloads/$1.png').convert('RGB')
im.resize((768,512)).save('/tmp/claude-0/-home-claude/280f6d56-6dd8-5341-bbff-468d9ec9cbed/scratchpad/prev_$2.jpg')"
