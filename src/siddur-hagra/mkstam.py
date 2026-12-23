from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
K=TTFont('fonts/KeterYG-Medium.ttf'); S=TTFont('fonts/StamAshkenazCLM.ttf')
kg=K.getGlyphSet(); sg=S.getGlyphSet(); kc=K.getBestCmap(); sc=S.getBestCmap()
G=K['glyf']; H=K['hmtx']
def bb(gs,n):
    b=BoundsPen(gs); gs[n].draw(b); return b.bounds
# uniform scale from the letter he (body height, without tagin)
kh=bb(kg,kc[ord('ה')]); sh=bb(sg,sc[ord('ה')])
s=(kh[3]-kh[1])/(sh[3]-sh[1])*1.0
SB=int(110*K['head'].unitsPerEm/2048)
orig={}
letters=[chr(c) for c in range(0x5D0,0x5EB)]
for ch in letters:
    kn=kc.get(ord(ch)); sn=sc.get(ord(ch))
    if not kn or not sn: continue
    orig[kn]=bb(kg,kn)
    b=bb(sg,sn)
    pen=TTGlyphPen(None)
    dx=SB-b[0]*s
    sg[sn].draw(TransformPen(pen,(s,0,0,s,dx,0)))
    G[kn]=pen.glyph(); G[kn].recalcBounds(G)
    H[kn]=(int((b[2]-b[0])*s+2*SB), G[kn].xMin)
# alternate forms (ayin.alt, *.wide) = same Stam letter
import copy
for alt in [n for n in K.getGlyphOrder() if n.endswith('.alt') or n.endswith('.wide')]:
    base=alt.split('.')[0]
    if base in orig:
        G[alt]=copy.deepcopy(G[base]); H[alt]=H[base]; orig[alt]=orig[base]
# no hair-space inserted after ayin
for lk in K['GSUB'].table.LookupList.Lookup:
    if lk.LookupType==2:
        for st in lk.SubTable:
            st.mapping={k:[x for x in v if x!='hairspace'] or [k] for k,v in st.mapping.items()}
# lamed: let the flag overhang (reduce advance)
FX={}
for n,o in orig.items():
    w=bb(K.getGlyphSet(),n)
    r=(w[2]-w[0])/(o[2]-o[0]) if o[2]>o[0] else 1
    FX[n]=(lambda o,w,r:(lambda x: w[0]+(x-o[0])*r))(o,w,r)
gs=K.getGlyphSet()
# composites (letter+dagesh etc.): move marks with the letter
for gn in K.getGlyphOrder():
    g=G[gn]
    if not g.isComposite(): continue
    base=[c for c in g.components if c.glyphName in FX]
    if len(base)!=1: continue
    f=FX[base[0].glyphName]
    for c in g.components:
        if c is base[0]: continue
        mb=bb(gs,c.glyphName)
        if not mb: continue
        mc=(mb[0]+mb[2])/2
        if c.glyphName in ('dagesh','uni05BC') or 'dagesh' in c.glyphName.lower():
            nb=bb(gs,base[0].glyphName); c.x=round((nb[0]+nb[2])/2-mc)
        else: c.x=round(f(c.x+mc)-mc)
    # advance follows the base letter
    H[gn]=(H[base[0].glyphName][0],H[gn][1])
CB={}
for gn in K.getGlyphOrder():
    g=G[gn]
    if g.isComposite():
        bs=[c.glyphName for c in g.components if c.glyphName in FX]
        if len(bs)==1: CB[gn]=bs[0]
# GPOS base anchors: centered for the central marks, proportional for the side marks
CENTER={2:'all',3:'all',5:'all',7:'all',9:'all',11:'all',18:{0},27:{0},29:{0},38:'all'}
gsn=K.getGlyphSet()
for li,lk in enumerate(K['GPOS'].table.LookupList.Lookup):
    for st in lk.SubTable:
        if lk.LookupType==9: st=st.ExtSubTable
        if getattr(st,'BaseCoverage',None) is None: continue
        for i,gn in enumerate(st.BaseCoverage.glyphs):
            if gn not in FX: continue
            nb=bb(gsn,gn); cx=(nb[0]+nb[2])/2
            for ci,a in enumerate(st.BaseArray.BaseRecord[i].BaseAnchor):
                if a is None: continue
                c=CENTER.get(li)
                if c=='all' or (c and ci in c): a.XCoordinate=round(cx)
                else: a.XCoordinate=round(FX[gn](a.XCoordinate))
# keep the nikud and te'amim away from the letters
for lk in K['GPOS'].table.LookupList.Lookup:
    for st in lk.SubTable:
        if lk.LookupType==9: st=st.ExtSubTable
        if getattr(st,'BaseCoverage',None) is None: continue
        for i,gn in enumerate(st.BaseCoverage.glyphs):
            if gn not in FX: continue
            for a in st.BaseArray.BaseRecord[i].BaseAnchor:
                if a is None: continue
                if a.YCoordinate>800: a.YCoordinate+=70
# below marks: keep Keter's offsets relative to its main below anchor, but put that anchor at the letter's center
K0=TTFont('fonts/KeterYG-Medium.ttf')
def anchors(F):
    R={}
    for li,lk in enumerate(F['GPOS'].table.LookupList.Lookup):
        for si,st in enumerate(lk.SubTable):
            if lk.LookupType==9: st=st.ExtSubTable
            if getattr(st,'BaseCoverage',None) is None: continue
            for i,gn in enumerate(st.BaseCoverage.glyphs):
                for ci,an in enumerate(st.BaseArray.BaseRecord[i].BaseAnchor):
                    if an is not None: R[(li,si,gn,ci)]=an
    return R
A0=anchors(K0); A1=anchors(K)
REF={}
for (li,si,gn,ci),an in A0.items():
    if li==3 and gn not in REF: REF[gn]=an.XCoordinate
gsn=K.getGlyphSet()
for key,an in A1.items():
    li,si,gn,ci=key; o=A0[key]
    base=gn if gn in FX else CB.get(gn)
    if not base: continue
    nb=bb(gsn,base); cx=(nb[0]+nb[2])/2
    if o.YCoordinate<300:
        an.YCoordinate=o.YCoordinate-110
        if gn in REF and base!=kc[ord('ך')]: an.XCoordinate=round(cx+(o.XCoordinate-REF[gn]))
    elif gn!=base and o.YCoordinate>800:
        an.YCoordinate=o.YCoordinate+70
# lamed: let the flag overhang the next letter
ln=kc[ord('ל')]; g=G[ln]; adv,_=H[ln]; X=220
import numpy as np
g.coordinates.translate((-X,0)); g.recalcBounds(G); H[ln]=(adv-X,g.xMin)  # shift
for lk in K['GPOS'].table.LookupList.Lookup:
    for st in lk.SubTable:
        if lk.LookupType==9: st=st.ExtSubTable
        if getattr(st,'BaseCoverage',None) is None: continue
        for i,gn in enumerate(st.BaseCoverage.glyphs):
            if gn!=ln and CB.get(gn)!=ln: continue
            for a in st.BaseArray.BaseRecord[i].BaseAnchor:
                if a is not None: a.XCoordinate-=X
for gn in K.getGlyphOrder():
    gg=G[gn]
    if gg.isComposite() and any(c.glyphName==ln for c in gg.components):
        for c in gg.components: c.x-=X
        H[gn]=(H[gn][0]-X,H[gn][1])
# remove kerning
for fr in K['GPOS'].table.FeatureList.FeatureRecord:
    if fr.FeatureTag=='kern': fr.Feature.LookupListIndex=[]; fr.Feature.LookupCount=0
# flatten composites and fix lsb
gs=K.getGlyphSet()
for gn in K.getGlyphOrder():
    g=G[gn]
    if g.isComposite():
        rp=DecomposingRecordingPen(gs); gs[gn].draw(rp); pen=TTGlyphPen(None); rp.replay(pen); G[gn]=pen.glyph()
    G[gn].recalcBounds(G)
    if G[gn].numberOfContours: H[gn]=(H[gn][0],G[gn].xMin)
for r in K['name'].names:
    if r.nameID in (1,4,16): r.string='Stam Taamim'
    if r.nameID==6: r.string='StamTaamim'
K.save('fonts/StamTaamim.ttf'); print('ok scale',s)
