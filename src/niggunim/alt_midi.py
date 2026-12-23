import json,mido
D=json.load(open("alt.json",encoding="utf-8"));ev=D["ev"];CH=D["chords"];NB=D["nb"];R3=D["r3"];END=D["end"]
TPB=480;E8=TPB//2
mf=mido.MidiFile(ticks_per_beat=TPB);evs=[]  # (tick,msg)
def add(t,m): evs.append((t,m))
add(0,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(63)))
add((END+2)*8*E8,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(56)))
prog={0:71,1:40,2:0}
for c,p in prog.items():
    add(0,mido.Message('program_change',channel=c,program=p));add(0,mido.Message('control_change',channel=c,control=91,value=70))
add(0,mido.Message('control_change',channel=2,control=7,value=115))
CHN={"cl":0,"vn":1}
for e in ev:
    if e["p"] is None: continue
    c=CHN[e["inst"]];n=e["p"]+12;t=e["pos"]*E8;d=e["d"]*E8
    v=88 if e["s"]!="~" else 80
    add(t,mido.Message('note_on',channel=c,note=n,velocity=v));add(t+d-10,mido.Message('note_off',channel=c,note=n))
CHS={"Em":(4,[4,7,11]),"Am":(9,[9,0,4]),"B7":(11,[11,3,6]),"C":(0,[0,4,7]),"G":(7,[7,11,2]),"D":(2,[2,6,9])}
for b in range(NB):
    u=1 if b>=R3 else 0
    for h in range(2):
        if b==NB-1 and h==1: continue
        root,pcs=CHS[CH[2*b+h]];t0=(b*8+h*4)*E8
        tones=sorted(((p-60)%12)+60+u for p in pcs);pat=[tones[0],tones[1],tones[2],tones[1]]
        r=36+root+u;r=r+12 if r<40 else r
        add(t0,mido.Message('note_on',channel=2,note=r,velocity=75));add(t0+4*E8-10,mido.Message('note_off',channel=2,note=r))
        if b<NB-1:
            for k,m in enumerate(pat):
                add(t0+k*E8,mido.Message('note_on',channel=2,note=m,velocity=60));add(t0+(k+1)*E8-5,mido.Message('note_off',channel=2,note=m))
evs.sort(key=lambda x:(x[0],0 if x[1].type in('note_off','set_tempo','program_change','control_change') else 1))
tr=mido.MidiTrack();mf.tracks.append(tr);last=0
for t,m in evs: tr.append(m.copy(time=t-last));last=t
mf.save("al-tashlicheni.mid")
