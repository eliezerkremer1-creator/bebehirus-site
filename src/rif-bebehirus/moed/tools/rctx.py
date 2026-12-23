import re,sys,json
N=lambda t: re.sub(r'[^\u05d0-\u05ea]','',re.sub(r'[\u0591-\u05c7]','',re.sub(r'<[^>]+>','',t)))
CFG={'er':('src/',''),'pes':('src_pes/','pes_'),'rh':('src_rh/','rh_'),'su':('src_su/','su_'),'be':('src_be/','be_'),'mg':('src_mg/','mg_'),'mk':('src_mk/','mk_')}
def load(k):
    srcdir,pfx=CFG[k]; book=N(open(pfx+'rashi.txt').read()); L=[];daf=None
    for line in open(srcdir+'rashi_m.txt'):
        m=re.match(r'<h2>דף ([א-ת]{1,3})([.:])',line)
        if m: daf=m.group(1)+m.group(2); continue
        if line.startswith('<') or ' - ' not in line: continue
        dh,body=line.split(' - ',1); dh=re.sub(r'<[^>]+>','',dh).strip(); body=re.sub(r'<[^>]+>','',body).strip()
        L.append((daf,dh,body,N(body)[:50] in book if len(N(body))>5 else None))
    return L
if __name__=='__main__':
    k=sys.argv[1]; L=load(k)
    for want in sys.argv[2:]:
        d,dh=want.split('|')
        for i,(daf,h,b,inb) in enumerate(L):
            if daf[:-1]==d and re.sub(r"מתני'|גמ'|וכו'|כו'",'',h).strip()==dh and not inb:
                print(f'== {k} {daf} [{h}] {b[:200]}')
                for j in (i-2,i-1,i+1,i+2):
                    if 0<=j<len(L): print(f'     {"+" if L[j][3] else "-"} {L[j][0]} {L[j][1]} | {L[j][2][:50]}')
