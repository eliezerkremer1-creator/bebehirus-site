import json
D=json.load(open("alt.json",encoding="utf-8"));ev=D["ev"];CH=D["chords"];NB=D["nb"];R3=D["r3"];END=D["end"];secs={int(k):v for k,v in D["secs"].items()}
SH=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"];FL=["C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"]
TY={1:"eighth",2:"quarter",3:"quarter",4:"half",6:"half",8:"whole"}
def up(b): return b>=R3
def pitch(m,flats):
    n=(FL if flats else SH)[m%12];o=m//12-1
    alt=1 if "#" in n else -1 if "b" in n else 0
    return f"<pitch><step>{n[0]}</step>{f'<alter>{alt}</alter>' if alt else ''}<octave>{o}</octave></pitch>"
def note(m,d,flats,extra="",chord=False,staff=None,voice=1):
    dot="<dot/>" if d in(3,6) else ""
    if m is None: return f"<note><rest/><duration>{d}</duration><voice>{voice}</voice><type>{TY[d]}</type>{dot}{f'<staff>{staff}</staff>' if staff else ''}</note>"
    return f"<note>{'<chord/>' if chord else ''}{pitch(m,flats)}<duration>{d}</duration><voice>{voice}</voice><type>{TY[d]}</type>{dot}{f'<staff>{staff}</staff>' if staff else ''}{extra}</note>"
def dyn(x): return f'<direction placement="below"><direction-type><dynamics><{x}/></dynamics></direction-type><sound dynamics="{ {"f":100,"mf":80,"mp":62,"p":48,"pp":36}[x]}"/></direction>'
def words(t): return f'<direction placement="above"><direction-type><words font-weight="bold">{t}</words></direction-type></direction>'
def key(f): return f"<attributes><key><fifths>{f}</fifths><mode>minor</mode></key></attributes>"
def tempo(q): return f'<direction placement="above"><direction-type><metronome><beat-unit>quarter</beat-unit><per-minute>{q}</per-minute></metronome></direction-type><sound tempo="{q}"/></direction>'
byb={}
for e in ev: byb.setdefault(e["bar"],[]).append(e)
NAME={"cl":"קלרינט","vn":"כינור"}
def lead(k,shift,trans):
    out=[];last=None
    for b in range(NB):
        x=""
        if b==R3: x+=key(-4 if trans==0 else -2) if True else ""
        if b==0 and k=="vn": x+=tempo(63)
        if b==END+2 and k=="vn": x+=tempo(56)
        if b in secs and k=="vn": x+=words(secs[b])
        playing=[e for e in byb[b] if e["inst"]==k]
        if playing and last!=b-1: x+=dyn("mf")
        if playing: last=b
        fl=up(b) or (b==R3-1)
        for e in byb[b]:
            mine=e["inst"]==k and e["p"] is not None
            m=e["p"]+shift+trans if mine else None
            ly=""
            if mine and e.get("sy"): ly=f'<lyric number="1"><syllabic>{e["sy"]}</syllabic><text>{e["s"]}</text></lyric>'
            x+=note(m,e["d"],e["up"]==1 if trans==0 else e["up"]==1,ly)
        out.append(x)
    return out
CHS={"Em":(4,[4,7,11]),"Am":(9,[9,0,4]),"B7":(11,[11,3,6,9]),"C":(0,[0,4,7]),"G":(7,[7,11,2]),"D":(2,[2,6,9])}
def piano():
    out=[]
    for b in range(NB):
        u=1 if up(b) else 0;fl=u==1
        rh=(dyn("p") if b==0 else "")+(key(-4) if b==R3 else "")
        lh="";bk=f"<backup><duration>8</duration></backup>"
        for h in range(2):
            c=CH[2*b+h];root,pcs=CHS[c]
            # RH broken chord eighths in octave 4 (C4..B4 region)
            tones=sorted(((p-60)%12)+60+u for p in pcs[:3])
            pat=[tones[0],tones[1],tones[2],tones[1]]
            if b==NB-1: rh+=note(None,4,fl,staff=1) ;continue
            for m in pat: rh+=note(m,1,fl,staff=1)
        for h in range(2):
            c=CH[2*b+h];root,_=CHS[c];r=36+root+u
            if r<40: r+=12
            lh+=note(r,4,fl,staff=2,voice=5) if b<NB-1 else (note(r,4,fl,staff=2,voice=5) if h==0 else note(None,4,fl,staff=2,voice=5))
        out.append(rh+bk+lh)
    return out
TS='<time><beats>4</beats><beat-type>4</beat-type></time>'
first={"P1":f'<attributes><divisions>2</divisions><key><fifths>3</fifths><mode>minor</mode></key>{TS}<clef><sign>G</sign><line>2</line></clef><transpose><diatonic>-1</diatonic><chromatic>-2</chromatic></transpose></attributes>',
"P2":f'<attributes><divisions>2</divisions><key><fifths>1</fifths><mode>minor</mode></key>{TS}<clef><sign>G</sign><line>2</line></clef></attributes>',
"P3":f'<attributes><divisions>2</divisions><key><fifths>1</fifths><mode>minor</mode></key>{TS}<staves>2</staves><clef number="1"><sign>G</sign><line>2</line></clef><clef number="2"><sign>F</sign><line>4</line></clef></attributes>'}
P={"P1":lead("cl",12,2),"P2":lead("vn",12,0),"P3":piano()}
# fix clarinet key at R3: written G minor (-2); violin/piano F minor (-4)
P["P1"][R3]=P["P1"][R3].replace(key(-2),key(-2))
def part(pid): return f'<part id="{pid}">'+"".join(f'<measure number="{i+1}">'+(first[pid] if i==0 else "")+m+'</measure>' for i,m in enumerate(P[pid]))+'</part>'
def sp(pid,n,mid,prog,snd): return f'<score-part id="{pid}"><part-name>{n}</part-name><score-instrument id="{pid}-I1"><instrument-name>{n}</instrument-name><instrument-sound>{snd}</instrument-sound></score-instrument><midi-instrument id="{pid}-I1"><midi-channel>{mid}</midi-channel><midi-program>{prog}</midi-program></midi-instrument></score-part>'
xml=f'''<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="3.1"><work><work-title>אַל תַּשְׁלִיכֵנִי</work-title></work><identification><creator type="composer">ניגון מקורי – תהלים נא, יג</creator></identification>
<part-list>{sp("P1","קלרינט",1,72,"wind.reed.clarinet.bflat")}{sp("P2","כינור",2,41,"strings.violin")}{sp("P3","פסנתר",3,1,"keyboard.piano")}</part-list>
{part("P1")}{part("P2")}{part("P3")}</score-partwise>'''
open("al-tashlicheni.musicxml","w",encoding="utf-8").write(xml)
