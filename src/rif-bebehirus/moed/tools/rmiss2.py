import re,sys,json
N=lambda t: re.sub(r'[^\u05d0-\u05ea]','',re.sub(r'[\u0591-\u05c7]','',re.sub(r'<[^>]+>','',t)))
def Nw(t): return ' '.join(re.sub(r'[^\u05d0-\u05ea0-9 ]','',re.sub(r'[\u0591-\u05c7]','',t.replace('־',' '))).split())
def run(k,srcdir,pfx,minw):
    book_r=N(open(pfx+'rashi.txt').read())
    rif=open(pfx+'rif.txt').read(); rif=re.sub(r'\[שו"ע[^\]]*\]|\[רמב"ם[^\]]*\]','',rif)
    rif=re.sub(r'\n.*רי״ף .*\n','\n',rif)
    parts=re.split(r'\(דף ([א-ת]{1,3})[.:]?\)',rif); segs={}
    pg=None
    for i in range(1,len(parts),2):
        segs.setdefault(parts[i],''); segs[parts[i]]+=' '+parts[i+1]
    daf=None; out=[]
    for line in open(srcdir+'rashi_m.txt'):
        m=re.match(r'<h2>דף ([א-ת]{1,3})[.:]',line)
        if m: daf=m.group(1); continue
        if line.startswith('<') or ' - ' not in line: continue
        dh,body=line.split(' - ',1); dh=re.sub(r"<[^>]+>|מתני'|גמ'|וכו'|כו'|ה\"ג",'',dh); dhw=re.sub(r'\d','',Nw(dh))
        nl=len(dhw.replace(' ','')); nwd=len(dhw.split())
        if minw==1:
            if nwd!=1 or nl<4: continue
        elif nl<5 or nwd<2: continue
        seg=segs.get(daf,'')
        if not seg: continue
        segn=Nw(seg)   # keeps digits attached: word12
        # find dh allowing footnote digits after words
        pat=r'(?<![א-ת])'+r'\d*\s+'.join(re.escape(w) for w in dhw.split())+r'(\d*)(?![א-ת])'
        mm=re.search(pat,segn)
        if not mm: continue
        nb=N(body)[:60]
        if len(nb)<6 or nb in book_r: continue
        pgs=re.findall(r'@@(\d+)',seg)
        ctx=segn[max(0,mm.start()-70):mm.end()+50]
        out.append(dict(daf=daf,dh=dh.strip(),body=body.strip(),has=mm.group(1),ctx=ctx))
    return out
if __name__=='__main__':
    minw=int(sys.argv[1])
    for k,srcdir,pfx in [('er','src/',''),('pes','src_pes/','pes_'),('rh','src_rh/','rh_'),('yo','src_yo/','yo_'),('su','src_su/','su_'),('be','src_be/','be_'),('ta','src_ta/','ta_'),('mg','src_mg/','mg_'),('mk','src_mk/','mk_')]:
        o=run(k,srcdir,pfx,minw); print('####',k,len(o)); json.dump(o,open(f'{k}_rm{minw}.json','w'),ensure_ascii=False)
        for x in o: print(f"  {x['daf']} | {x['dh']} [{x['has']}] | {x['body'][:90]} || {x['ctx']}")
