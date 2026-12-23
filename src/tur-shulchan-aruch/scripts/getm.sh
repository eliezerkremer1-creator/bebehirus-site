#!/bin/bash
# usage: getm.sh <masechet> ...
cd /home/claude/tur/sivan
for m in "$@"; do
  p=$(git ls-tree -r -z --name-only HEAD | tr '\0' '\n' | grep "^אוצריא/תלמוד בבלי/.*/$m.txt$" | head -1)
  [ -z "$p" ] && { echo "no $m"; continue; }
  git show "HEAD:$p" | python3 -c "
import sys,re;t=sys.stdin.read();t=re.sub(r'[֑-ׇ]','',t);open('/home/claude/tur/src/plain_$m.txt','w').write(t)"; echo got $m
done
