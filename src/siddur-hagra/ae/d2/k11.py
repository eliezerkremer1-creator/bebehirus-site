import json
P='/home/claude/siddur/ae/texts_D2.json'
d=json.load(open(P))
R=["small","שבת היום לה'"]
d["zemiros_shabbos_hayom"]=[
["note","AE p.579–580 (Otzar p.607–608), at the end of זמירות ליום השבת, one running paragraph without heading; after each stanza AE prints the refrain marker \"שבת היום לה'\" in small type (here \"small\" items)."],
["t","שַׁבָּת הַיּוֹם לַיהוָה, מְאֹד צַהֲלוּ בְּרִנּוּנַי, וְגַם הַרְבּוּ מַעֲדָנַי, אוֹתוֹ לִשְׁמֹר כְּמִצְוַת יְהוָה."],R,
["t","מֵעֲבֹר דֶּרֶךְ וּגְבוּלִים, מֵעֲשׂוֹת הַיּוֹם פְּעָלִים, לֶאֱכֹל וְלִשְׁתּוֹת בְּהִלּוּלִים, זֶה הַיּוֹם עָשָׂה יְהוָה."],R,
["t","וְאִם תִּשְׁמְרֶנּוּ יָהּ יִנְצָרְךָ כְּבָבַת, אַתָּה וּבִנְךָ וְגַם הַבַּת, וְקָרָאתָ עֹנֶג לַשַּׁבָּת, אָז תִּתְעַנַּג עַל יְהוָה."],R,
["t","אֱכֹל מַשְׁמַנִּים וּמַעֲדַנִּים, וּמַטְעַמִּים הַרְבֵּה מִינִים, אֱגוֹזֵי פֶרֶךְ וְרִמּוֹנִים, וְאָכַלְתָּ וְשָׂבָעְתָּ וּבֵרַכְתָּ אֶת יְהוָה."],R,
["t","לַעֲרֹךְ בְּשֻׁלְחָן לֶחֶם חֲמוּדוֹת, לַעֲשׂוֹת הַיּוֹם שָׁלֹשׁ סְעוּדוֹת, הַשֵּׁם הַנִּכְבָּד לְבָרֵךְ וּלְהוֹדוֹת, שִׁקְדוּ וְשִׁמְרוּ וַעֲשׂוּ בָנַי."],R,
]
d["_status"]["complete"].append("zemiros_shabbos_hayom")
d["_status"]["pages_read"]+= [607,608]
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in d.items() if k!='_status'})
import re
print(json.dumps(d,ensure_ascii=False).count('[?]'))
for k,v in d.items():
    if k!='_status': print(k, json.dumps(v,ensure_ascii=False).count('[?]'))
