# move punctuation / dash that precedes a Rashi note to after the note(s), so the note sits right after the DH word
import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
note=r'(?:<<[^<>]*?\|[^<>]*?>>)+'
for _ in range(3):
    s=re.sub(r'([,;.:?!]+)('+note+')',r'\2\1',s)
    s=re.sub(r'( -)('+note+')',r'\2\1',s)
    s=re.sub(r'(["״])('+note+')',r'\1\2',s)  # keep closing quote before note (quote belongs to word)
open(sys.argv[2],'w',encoding='utf-8').write(s)
