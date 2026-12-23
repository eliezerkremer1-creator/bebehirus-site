import json
P='/home/claude/siddur/ae/texts_D2.json'
d=json.load(open(P))
d["korban_pesach"]=[
["note","AE p.359–364 (Otzar p.387–392)"],
["h","סדר קרבן פסח"],
["note","בע\"פ אחר חצות היה אומר פסוקי עשית קרבן פסח שבתנ\"ך (מע\"ר ק\"צ)."],
["note","שמות י\"ב"],["ref","Exodus 12:1-11"],
["note","שם"],["ref","Exodus 12:21-28"],
["note","שם"],["ref","Exodus 12:43-50"],
["note","ויקרא כ\"ג"],["ref","Leviticus 23:4-5"],
["note","במדבר ט'"],["ref","Numbers 9:1-14"],
["note","במדבר כ\"ח"],["ref","Numbers 28:16"],
["note","דברים ט\"ז"],["ref","Deuteronomy 16:1-8"],
["note","יהושע ה'"],["ref","Joshua 5:10-11"],
["note","מלכים ב' כ\"ג"],["ref","II Kings 23:21-23"],
["note","דברי הימים ב' ל'"],["ref","II Chronicles 30:1-20"],
["note","דברי הימים ב' ל\"ה"],["ref","II Chronicles 35:1-19"],
]
d["_status"]["complete"].append("korban_pesach")
d["_status"]["pages_read"]+= [387,388,389,390,391,392]
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
