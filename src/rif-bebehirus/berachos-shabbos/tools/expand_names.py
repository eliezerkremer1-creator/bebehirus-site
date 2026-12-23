import re,sys,collections
SAFE={'א"ר':'אמר רבי','ר"ש':'רבי שמעון','רשב"ג':'רבן שמעון בן גמליאל','ריב"ל':'רבי יהושע בן לוי','רשב"י':'רבי שמעון בן יוחאי',
 'ר"ג':'רבן גמליאל','ראב"ע':'רבי אלעזר בן עזריה','ר"מ':'רבי מאיר','ר"ע':'רבי עקיבא','ר"נ':'רב נחמן','ב"ש':'בית שמאי','רשב"א':'רבי שמעון בן אלעזר'}
AMB=['ר"א','ר"י','ר"ח','ר"ה','ר"ל','ב"ה','ר"פ','ר"ז']
PRE='(^|[\\s*(\\[,:;\\-"״])([ודלכשמה]{0,2})'
def fix(seg,cnt):
    seg=re.sub(PRE+"ר' ",lambda m:(cnt.__setitem__("ר'",cnt["ר'"]+1) or m.group(1)+m.group(2)+'רבי '),seg)
    for k,v in SAFE.items():
        seg=re.sub(PRE+re.escape(k)+r'(?=[\s*,.:;!?)\]-]|$)',lambda m,k=k,v=v:(cnt.__setitem__(k,cnt[k]+1) or m.group(1)+m.group(2)+v),seg)
    return seg
tot=collections.Counter(); amb=collections.Counter()
for f in sys.argv[1:]:
    out=[]
    for ln in open(f,encoding='utf-8').read().split('\n'):
        if ln[:1] in '%&@':
            out.append(ln); continue
        parts=re.split(r'(<<.*?>>|\^\^[^<]*|\[\[.*?\]\]|\{.*?\})',ln)
        for i in range(0,len(parts),2):
            parts[i]=fix(parts[i],tot)
            for a in AMB:
                amb[a]+=len(re.findall(PRE+re.escape(a)+r'(?=[\s*,.:;!?)\]-]|$)',parts[i]))
        out.append(''.join(parts))
    open(f,'w',encoding='utf-8').write('\n'.join(out))
print('expanded',dict(tot)); print('ambiguous left',dict(amb))
