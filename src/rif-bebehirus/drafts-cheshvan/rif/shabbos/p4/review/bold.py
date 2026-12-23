F='/home/claude/rif/shabbos/p4/rif4.txt'; s=open(F).read()
E=[("א\"ל ר' זירא: מאי","א\"ל **ר' זירא**: מאי"),("א\"ל רבי זירא: אמאי","א\"ל **רבי זירא**: אמאי"),("כשמואל - דאמר שמואל:","כשמואל - דאמר **שמואל**:")]
for o,n in E:
    assert s.count(o)==1,o; s=s.replace(o,n)
open(F,'w').write(s);print('bold fixes',len(E))
