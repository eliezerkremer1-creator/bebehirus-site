import sys
F='/home/claude/rif/shabbos/p3/rif3.txt'; s=open(F).read()
E=[("והא דאמר רב\n@טז:\nששת אמר רבי יוחנן:","והא דאמר **רב**\n@טז:\n**ששת אמר רבי יוחנן**:"),
("\nתנא: מים מבפנים","\n**תנא**: מים מבפנים"),
("תנא רבי חייא: מלח","תנא **רבי חייא**: מלח"),
("תני רבי חייא: מלח","תני **רבי חייא**: מלח")]
for o,n in E:
    assert s.count(o)==1,o; s=s.replace(o,n)
open(F,'w').write(s);print('bold fixes',len(E))
# also: 'דברי ר' יהודה;' -> 'דברי **ר' יהודה**;' (5th fix, applied separately)
