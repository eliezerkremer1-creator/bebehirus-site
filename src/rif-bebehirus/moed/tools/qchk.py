import re
def N(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[\u0591-\u05c7]','',t)
    return re.sub(r'[^\u05d0-\u05ea]','',t)
def N2(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\([^)]{0,160}\)',' ',t);t=re.sub(r'[\u0591-\u05c7]','',t)
    return re.sub(r'[^\u05d0-\u05ea]','',t)
raw=open('src/rmb_all.txt').read()+open('src/hal_all.txt').read()+open('src/rosh.txt').read()
src=N(raw)+'#'+N2(raw)
t=open('hag.txt').read()
t=re.sub(r'^.*רי״ף .* עירובין.*$','',t,flags=re.M)
t=re.sub(r'\n\d+\s*(?=\n@@)','',t)
flat=' '.join(t.split())
flat=re.sub(r'\.\.\. (@@\d+ )+\([א-ת]{1,2}\) המשך: \.\.\.',' ',flat)
hdr=r'(@@\d+|\([א-ת]{1,2}\) (?:מחלוקת|תוספת דין)|(?:ו?ה?רמב"ם (?:פוסק )?\(?הל\'[^:]{3,40}:\)?)|(?:ו?ה?רא"ש (?:פוסק )?\(?פ"[^:]{2,25}:\)?)|(?:טור [^:]{4,25}:)|(?:ולהלכה – [^:]{5,60}:)|(?:ובסי\' [^:]{1,8}:)|(?:ובסעי\' [^:]{1,8}:)|(?:ובפ"[^:]{2,14}:)|(?:ובהלכה [^:]{1,8}:)|(?:ו?רמ"א (?:או"ח )?סי\'[^:]{3,25}:)|(?:סעי\' [^:]{1,6}:)|וכו\')'
parts=re.split(hdr,flat)
pg='?';bad=[];tot=0;last=''
for p in parts:
    if p is None: continue
    m=re.fullmatch(r'@@(\d+)',p)
    if m: pg=m.group(1); continue
    if re.fullmatch(hdr,p): last=p; continue
    q=p.replace('"',' ').strip()
    q=re.sub(r'\((?:הגהת )?(?:ה?רמ"א|שו"ע)[^)]*\)\.?\'?$','',q).strip()
    n=N(q)
    if len(n)<10: continue
    tot+=1
    if n in src or N2(q) in src: continue
    k=12; idx=range(0,max(1,len(n)-k),6); r=sum(1 for i in idx if n[i:i+k] in src)/len(idx)
    bad.append((pg,round(r,2),last,q[:260]))
print(tot,len(bad))
for b in bad: print(b)
