import pymupdf as f, sys
src,dst=sys.argv[1],sys.argv[2]
d=f.open(src); p=d[27]
arch=f.Archive('/home/claude/vy/pk')
# 1. body
rb=f.Rect(371.6,150.5,435.2,168.4)
p.add_redact_annot(rb,fill=False)
# 2. note 43
rn=f.Rect(306.5,688.0,542.5,740.0)
p.add_redact_annot(rn,fill=False)
p.apply_redactions(images=0,graphics=0,text=0)
css1='@font-face{font-family:FR;src:url(FR.ttf)} div{font-family:FR;font-size:13.395pt;line-height:1;color:#000;direction:rtl;text-align:center;white-space:nowrap}'
sp,sc=p.insert_htmlbox(f.Rect(370.6,150.2,436.2,169.5),'<div>וישגיח עליכם</div>',css=css1,archive=arch,scale_low=0.85)
print('body',sp,sc)
css2='@font-face{font-family:AH;src:url(AsH.ttf)} @font-face{font-family:LS;src:url(LS.ttf)} @font-face{font-family:LSB;src:url(LSB.ttf);font-weight:bold} div{font-family:AH,LS;font-size:8.6pt;line-height:1.52;color:#000;direction:rtl;text-align:justify} b{font-family:LSB;font-weight:bold}'
note='<b>43</b> רמב״ן (לעיל כא, א): "ואין פקידה אלא לשון זכירה והשגחה על הנפקד", כמו שנתבאר שם; וכן "כִּי פָקַד ה׳ אֶת בְּנֵי יִשְׂרָאֵל" (שמות ד, לא), "כִּי פָקַד ה׳ אֶת עַמּוֹ לָתֵת לָהֶם לָחֶם" (רות א, ו). וכך נאמר למשה: "פָּקֹד פָּקַדְתִּי אֶתְכֶם" (שמות ג, טז).'
sp,sc=p.insert_htmlbox(f.Rect(307.6,686.3,541.4,741.5),'<div>'+note+'</div>',css=css2,archive=arch,scale_low=0.9)
print('note',sp,sc)
d.subset_fonts()
d.save(dst,garbage=4,deflate=True)
pix=f.open(dst)[27].get_pixmap(dpi=170); pix.save(dst.replace('.pdf','.png'))
f.open(src)[27].get_pixmap(dpi=170).save('before.png')
