import pymupdf,re,sys,json
from dec import *
MARK=re.compile('^[\u0591-\u05c7]+$')
COLS={0:(309.2,553.2),1:(42.3,286.3)}
def logical(l):
    sp={}
    for g in l['g']: sp.setdefault(g[7],[]).append(g)
    main=[];spec=[]
    for k,gl in sp.items():
        txt=''.join(g[4] for g in gl)
        if (gl[0][2]=='FR-Bold' and gl[0][3]==6.5) or MARK.match(txt): spec.append(gl)
        else: main.append(gl)
    main.sort(key=lambda gl:-max(q[6][2] for q in gl))
    gs=[list(g) for gl in main for g in reversed(gl)]
    callg=[]
    for gl in spec:
        txt=''.join(g[4] for g in gl)
        if MARK.match(txt):
            for g in gl:
                best=None
                for q in gs:
                    if q[4].startswith('ך') and q[6][0]-1<=g[0]<=q[6][2]+1: best=q
                if best is not None: best[4]+=g[4]
        else: callg+=[g for g in gl if g[4] not in '()']
    callg.sort(key=lambda g:-g[6][2]); units=[]
    for g in callg:
        isd=g[4].isdigit()
        if units and units[-1][2]==isd and units[-1][3]-g[6][2]<1.5: units[-1][1]+=g[4]; units[-1][3]=g[6][0]
        else: units.append([g,g[4],isd,g[6][0],g[6][2]])
    for g,t,isd,xl,xr in units:
        if isd: t=t[::-1]
        else: t='('+t+')'
        pos=0
        for i,q in enumerate(gs):
            if q[2]!='CALL' and (q[6][0]+q[6][2])/2>=xr-0.5: pos=i+1
        while pos<len(gs) and gs[pos][2]=='CALL': pos+=1
        call=list(g); call[4]=t; call[2]='CALL'
        gs.insert(pos,call)
    return gs
def mkruns(gs):
    R=[]
    for x,y,fn,sz,t,g,bb,si in gs:
        k=(fn,sz)
        if R and R[-1][0]==k and fn!='CALL': R[-1][1]+=t
        else: R.append([k,t])
    for r in R:
        if r[0][0]!='CALL': r[1]=re.sub(r'[0-9][0-9.\-]*[0-9]',lambda m:m.group(0)[::-1],r[1])
    return R
def first_word_w(gs):
    xs=[]
    for q in gs:
        if q[4]==' ' and xs: break
        if q[4]!=' ': xs.append(q)
    if not xs: return 0
    return max(q[6][2] for q in xs)-min(q[6][0] for q in xs)
def render(R):
    out=''
    for (fn,sz),t in R:
        if fn=='CALL':
            for m in re.finditer(r'\([א-ת]+\)|[0-9]+',t): out+='\x01'+m.group(0)+'\x02'
        elif fn=='ST': out+='\x03'+t.replace('\ufffd','ש')+'\x04'
        elif fn=='FR' and sz==7.5: out+='\x05'+t+'\x06'
        elif fn=='DV' and sz==7.5: out+='‹'+t+'›'
        elif fn=='DV' and sz==7.0: out+='\x07'+t+'\x08'
        elif fn=='FR-Heavy': out+='**'+t+'**'
        else: out+=t
    return out
def convert(path):
    d=pymupdf.open(path); body=[]; hag=[]; var=[]; other=[]
    prev=None
    for pi,p in enumerate(d):
        L=page_lines(p,5.0)
        if not any(g[2]=='FR' and g[3]==13.2 for l in L for g in l['g']):
            for l in L: other.append((pi,render(mkruns(logical(l)))))
            continue
        for col in (0,1):
            mode='body'
            for l in [l for l in L if l['col']==col]:
                gs=logical(l)
                if not gs: continue
                R=mkruns(gs); k0=R[0][0]; txt=''.join(t for _,t in R)
                xs0=min(q[6][0] for q in gs); xs1=max(q[6][2] for q in gs)
                if k0==('FR',10.0) and l['y']>800: continue
                if k0==('FR-Heavy',8.5): mode='var'; continue
                if k0[0].startswith('DV') and k0[1]==8.6:
                    mode='hag'
                    if k0[0]=='DV-Bold': hag.append([R[0][1],''.join(('|' if k==('DV',7.0) else '')+t for k,t in R[1:])])
                    else: hag[-1][1]+=' '+''.join(('|' if k==('DV',7.0) else '')+t for k,t in R)
                    continue
                if k0[1]==7.8 and mode in('var','hag'):
                    mode='var'
                    if k0[0]=='FR-Bold': var.append([R[0][1],''.join(t for _,t in R[1:])])
                    else: var[-1][1]+=' '+txt
                    continue
                cl,cr=COLS[col]; hasST=any(k[0]=='ST' for k,_ in R)
                kind='line'
                if k0==('FR-Bold',20.0): kind='h1'
                elif k0==('FR-Bold',14.0): kind='h2' if (cr-xs1)>15 else 'h3'
                elif k0==('FR',10.0) or k0==('FR-Bold',11.5) or k0==('FR',9.2): kind='c'+str(k0[1])
                import statistics
                item={'kind':kind,'t':render(R),'col':(pi,col),'y':statistics.median([q[1] for q in gs if q[3]>7] or [q[1] for q in gs]),'k0':k0,'x0':xs0,'x1':xs1,'fw':first_word_w(gs),'st':hasST,'cl':cl,'heavy':k0[0]=='FR-Heavy'}
                body.append(item)
    return body,hag,var,other
def assemble(body):
    out=[]; prev=None
    for it in body:
        if it['kind']!='line':
            if prev is not None and prev['kind']==it['kind'] and prev['col']==it['col'] and it['y']-prev['y']<24: out[-1]+=' '+it['t']
            else:
                pre={'h1':'#','h2':'##','h3':'###'}.get(it['kind'],'~' if it['kind']=='c10.0' else '@'+it['kind']+'@')
                out.append(''); out.append(pre+it['t'])
            prev=it; continue
        if prev is None or prev['kind']!='line': out.append(it['t']); prev=it; continue
        same=prev['col']==it['col']
        wrap=(prev['x0']-prev['cl']) < it['fw']+3.0
        pt=re.sub('[\x01-\x08]|\\([א-ת]+\\)|[0-9]+$','',re.sub('\x01.*?\x02|‹.*?›','',prev['t'])).rstrip()
        if wrap and pt[-1:] in '.,:;': wrap=False
        if '\x08' in prev['t'][-3:] or re.search('\x08(\x01.*?\x02)*\\s*$',prev['t']): wrap=False
        if it['k0'][0] in('DV','CALL') or it['k0']==('FR',7.5) or (it['k0'][0]=='ST' and prev['t'].rstrip().endswith('\x04')) or prev['t'].rstrip().endswith('\x06') and it['k0']==('FR',7.5): wrap=True
        if wrap and (not it['heavy'] or it['k0'][0] in('DV','CALL','ST')): out[-1]=out[-1].rstrip()+' '+it['t'].lstrip()
        else:
            gap=it['y']-prev['y'] if same else 0
            thr=27.2 if (prev['st'] or it['st']) else 24.5
            if it['heavy'] or gap>thr: out.append('')
            out.append(it['t'])
        prev=it
    return out
if __name__=='__main__':
    body,hag,var,other=convert(sys.argv[1])
    out=assemble(body)
    json.dump({'lines':out,'hag':hag,'var':var,'other':other},open(sys.argv[2],'w'),ensure_ascii=False)
    print(len(out),len(hag),len(var),len(other))
