import fitz,unicodedata,json,re
d=fitz.open("orig.pdf")
def ismark(c): return unicodedata.category(c)=="Mn"
ORD={'\u05bc':0,'\u05c1':1,'\u05c2':1}
def word_text(chs):
    bases=[c for c in chs if not ismark(c[0])]
    if not bases: return "",0
    mn=min(b[1] for b in bases)
    out=[];pend=[];kaf=[]
    for c in chs:
        if ismark(c[0]):
            if c[1]<mn-0.5: kaf.append(c[0])
            else: pend.append(c[0])
        else:
            out.append(c[0]+"".join(sorted(pend,key=lambda m:ORD.get(m,2))));pend=[]
    if pend: out[-1]+="".join(pend)
    s="".join(out)
    if kaf: s+="ך"+"".join(kaf)
    return s,max(b[2] for b in bases)
res=[]
for pn,p in enumerate(d):
    for b in p.get_text("rawdict")["blocks"]:
        if b["type"]!=0: continue
        for l in b["lines"]:
            chars=[(ch["c"],ch["bbox"][0],ch["bbox"][2],s["size"],s["font"],s["color"]) for s in l["spans"] for ch in s["chars"]]
            if not "".join(c[0] for c in chars).strip(): continue
            words=[];cur=[]
            for i,c in enumerate(chars):
                if c[0]==" ":
                    nxt=chars[i+1] if i+1<len(chars) else None
                    if nxt and nxt[0]!=" " and (abs(nxt[1]-c[1])<0.3 or abs(nxt[2]-c[1])<0.3): continue
                    if cur: words.append(cur);cur=[]
                else: cur.append(c)
            if cur: words.append(cur)
            heb=any('\u05d0'<=c[0]<='\u05ea' for c in chars)
            ws=[word_text(w) for w in words]
            ws=[w for w in ws if w[0]]
            ws.sort(key=lambda w:-w[1] if heb else w[1])
            t=unicodedata.normalize("NFC"," ".join(w[0] for w in ws))
            t=re.sub(r"(^| )([.,:;!?)\]]+)([^ ]+)",lambda m:m.group(1)+m.group(3)+m.group(2),t) if heb else t
            res.append(dict(p=pn+1,y=round(l["bbox"][1]),x0=round(l["bbox"][0]),x1=round(l["bbox"][2]),s=round(max(c[3] for c in chars)),f=chars[0][4][:18],col=chars[0][5],t=t))
json.dump(res,open("lines.json","w"),ensure_ascii=False,indent=0)
with open("lines.txt","w") as f:
    for r in res: f.write(f"[{r['p']} y{r['y']} x{r['x0']}-{r['x1']} s{r['s']} {r['f']} c{r['col']:06x}] {r['t']}\n")
