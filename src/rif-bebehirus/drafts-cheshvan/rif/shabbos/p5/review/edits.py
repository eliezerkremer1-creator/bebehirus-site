F='/home/claude/rif/shabbos/p5/rif5.txt'; s=open(F).read()
E=[("בכל העולם כולו ואינו מוחה - הוא נתפש על כל העולם כולו.","בכל העולם כולו ואינו מוחה - הוא נתפש על כל העולם כולו.^^רמב\"ם דעות ו,ז"),
("אשכחיה לר' בנימין בר יפת דיתיב","אשכחיה ל**ר' בנימין בר יפת** דיתיב")]  # bold fix 1
for o,n in E:
    assert s.count(o)==1,o; s=s.replace(o,n)
open(F,'w').write(s);print('ok')
