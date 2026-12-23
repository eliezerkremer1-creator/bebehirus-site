import re,sys,json
N=lambda t: re.sub(r'[^\u05d0-\u05ea]','',re.sub(r'[\u0591-\u05c7]','',re.sub(r'<[^>]+>','',t)))
def Nw(t): return ' '.join(re.sub(r'[^\u05d0-\u05ea ]','',re.sub(r'[\u0591-\u05c7]','',t.replace('־',' '))).split())
def run(k,srcdir,pfx):
    book_r=N(open(pfx+'rashi.txt').read())
    rif=open(pfx+'rif.txt').read(); rif=re.sub(r'@@\d+|\[שו"ע[^\]]*\]|\[רמב"ם[^\]]*\]|\d+','',rif)
    # segments by daf marker
    parts=re.split(r'\(דף ([א-ת]{1,3})[.:]?\)',rif); segs={}
    for i in range(1,len(parts),2): segs.setdefault(parts[i],'') ; segs[parts[i]]+=' '+Nw(parts[i+1])
    allrif=Nw(rif)
    daf=None; out=[]
    for line in open(srcdir+'rashi_m.txt'):
        m=re.match(r'<h2>דף ([א-ת]{1,3})[.:]',line)
        if m: daf=m.group(1); continue
        if line.startswith('<') or ' - ' not in line: continue
        dh,body=line.split(' - ',1); dh=re.sub(r"<[^>]+>|מתני'|גמ'|וכו'|כו'|ה\"ג",'',dh); dhw=Nw(dh)
        if len(dhw.replace(' ',''))<5 or len(dhw.split())<2: continue
        seg=segs.get(daf,'')
        if not seg or (' '+dhw+' ') not in (' '+seg+' '): continue
        nb=N(body)[:60]
        if len(nb)<6 or nb in book_r: continue
        out.append((daf,dh.strip(),body.strip()[:110]))
    return out,len(segs)
if __name__=='__main__':
    for k,srcdir,pfx in [('er','src/',''),('pes','src_pes/','pes_'),('rh','src_rh/','rh_'),('yo','src_yo/','yo_'),('su','src_su/','su_'),('be','src_be/','be_'),('ta','src_ta/','ta_'),('mg','src_mg/','mg_'),('mk','src_mk/','mk_')]:
        o,n=run(k,srcdir,pfx); print('####',k,'dafim',n,'candidates',len(o)); json.dump(o,open(f'{k}_rmiss.json','w'),ensure_ascii=False)
