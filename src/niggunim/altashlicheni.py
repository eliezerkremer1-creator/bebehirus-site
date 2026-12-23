import json
def T(s): return [(a,b,int(c)) for a,b,c in (t.split("|") for t in s.split(","))]
# singing pitch (male). R=rest, ~=melisma (no lyric)
L1=T("R|-|2,אַל|B2|2,תַּשְׁ|E3|2,לִי|F#3|2")
L2=T("כֵ|G3|4,נִי|F#3|2,~|E3|2")
L3=T("מִ|G3|1,לְּ|A3|1,פָ|B3|2,נֶ|C4|3,יךָ|B3|1")
L4=T("~|A3|2,~|G3|2,~|F#3|4")
L8a=T("~|A3|2,~|G3|1,~|F#3|1,~|E3|4")
L8b=T("~|A3|2,~|G3|1,~|F#3|1,~|E3|3,וְ|B3|1")
H1=T("רוּ|E4|3,חַ|D4|1,קָדְ|C4|2,שְׁ|B3|2")
H2=T("ךָ|C4|3,~|B3|1,~|A3|2,אַל|B3|1,תִּ|C4|1")
H3=T("קַּח|D4|4,~|E4|2,מִ|D4|1,מֶּ|C4|1")
H4=T("נִּי|B3|4,~|A3|2,~|B3|1,וְ|B3|1")
H7=T("קַּח|E4|4,~|D4|2,מִ|C4|1,מֶּ|B3|1")
H8=T("נִּי|A3|2,~|G3|1,~|F#3|1,~|E3|4")
LOW=[L1,L2,L3,L4,L1,L2,L3,L8b]; HIGH=[H1,H2,H3,H4,H1,H2,H7,H8]
LOWc=[["Em","Em"],["C","Em"],["G","Am"],["Am","B7"]]*1+[["Em","Em"],["C","Em"],["G","Am"],["B7","Em"]]
HIGHc=[["Em","C"],["Am","Am"],["G","C"],["B7","B7"],["Em","C"],["Am","Am"],["C","Am"],["B7","Em"]]
INTRO=[[(("~",)+x[1:]) for x in H7],[(("~",)+x[1:]) for x in H8]]
NR=16
# round1 low ends L8a? low part played twice: L1-L4 then L1-L3+L8b leads into high
bars=[];chords=[];inst=[];sec={}
bars+=INTRO;chords+=[["C","Am"],["B7","Em"]];inst+=["vn","vn"];sec[0]="פתיחה"
LEADS=[("cl","vn"),("vn","cl"),("cl","vn")]
for r in range(3):
    b0=len(bars);sec[b0]="חלק נמוך"+(" · חצי טון למעלה" if r==2 else "");sec[b0+8]="חלק גבוה"
    bars+=LOW+HIGH;chords+=LOWc+HIGHc;inst+=[LEADS[r][0]]*8+[LEADS[r][1]]*8
R3=2+2*NR
# ending: repeat last high line once more (violin), slow
b0=len(bars);sec[b0]="סיום"
bars+=[H1,H2,H7,T("נִּי|A3|2,~|G3|1,~|F#3|1,~|E3|4"),T("R|-|8")]
chords+=[["Em","C"],["Am","Am"],["C","Am"],["B7","Em"],["Em","Em"]];inst+=["vn"]*5
# last bar of round before ending: H8 has no pickup; ending H1 needs וְ pickup -> replace last bar of round3
bars[b0-1]=T("נִּי|A3|2,~|G3|1,~|F#3|1,~|E3|3,וְ|B3|1")
NB=len(bars)
for b in bars: assert sum(x[2] for x in b)==8,b
NM={"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}
def midi(n): a=n[1:-1];return 12*(int(n[-1])+1)+NM[n[0]]+(1 if a=="#" else -1 if a=="b" else 0)
ev=[];pos=0
for bi,b in enumerate(bars):
    bp=0
    for s,p,d in b:
        up=1 if bi>=R3 and bi<b0 else 0
        # pickup וְ at end of bar before round3 belongs to new key
        if bi==R3-1 and bp==7: up=1
        if bi>=b0: up=1
        if bi==b0-1 and bp==7: up=1
        ins=inst[bi]
        if bp==7 and s!="~" and bi+1<NB: ins=inst[bi+1]
        ev.append(dict(bar=bi,pos=pos,d=d,s=s,p=None if s=="R" else midi(p)+up,inst=ins,up=up));pos+=d;bp+=d
WORDS=[["אַל"],["תַּשְׁ","לִי","כֵ","נִי"],["מִ","לְּ","פָ","נֶ","יךָ"],["וְ","רוּ","חַ"],["קָדְ","שְׁ","ךָ"],["תִּ","קַּח"],["מִ","מֶּ","נִּי"]]
sy=[e for e in ev if e["s"] not in("R","~")];i=0
while i<len(sy):
    for w in WORDS:
        if [x["s"] for x in sy[i:i+len(w)]]==w:
            for k in range(len(w)): sy[i+k]["sy"]="single" if len(w)==1 else "begin" if k==0 else "end" if k==len(w)-1 else "middle"
            i+=len(w);break
    else: raise SystemExit(f"no word at {i} {[x['s'] for x in sy[i:i+5]]}")
json.dump(dict(ev=ev,chords=[c for p in chords for c in p],nb=NB,r3=R3,end=b0,nr=NR,secs=sec,tempo=63),open("alt.json","w",encoding="utf-8"),ensure_ascii=False)
print(NB,R3,b0,len(sy))
