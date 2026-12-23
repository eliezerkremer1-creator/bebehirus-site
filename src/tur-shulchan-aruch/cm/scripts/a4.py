import re,sys
s=open(sys.argv[1]).read()
s=s.replace('@page{size:148mm 210mm;margin:0}','@page{size:210mm 297mm;margin:0}')
s=s.replace('.page{width:148mm;height:210mm;','.page{width:210mm;height:297mm;')
s=re.sub(r'@page flow\{.*?\}\}\n','',s,flags=re.S)
a=s.index('<div class="flow">'); b=s.index('<!-- 4: back -->')
flow=s[a:b]
tur=flow[flow.index('<div class="tur">'):flow.index('<!-- 3: Shulchan Aruch -->')]
sa=flow[flow.index('<div class="sabox sa">'):]
sa=sa[:sa.rindex('</div>')]
groups=['א','א','א','א',None,'ב','ג']
parts=tur.split('<div class="unit">')
out=parts[0].rstrip()
units=['<div class="unit">'+x for x in parts[1:]]
# last unit carries closing of .tur div; split it off
last=units[-1]; cut=last.rindex('</div>'); tail=last[cut:]; units[-1]=last[:cut]
i=0
while i<len(units):
    g=groups[i]; j=i
    while j<len(units) and groups[j]==g: j+=1
    body=''.join(units[i:j])
    if g: out+=f'<div class="grp g{g}"><div class="brk"></div><div class="glab">שולחן ערוך<br><b>סעיף {g}</b></div>{body}</div>'
    else: out+=f'<div class="grp nog">{body}</div>'
    i=j
out+=tail
tur=out
page=f'''<div class="page content">
  <div class="runhead"><span>טור שולחן ערוך בבהירות</span><span>הלכות חנוכה · סימן תר״ע</span></div>
  <div class="siman">סימן תר״ע</div>
  <div class="hil">הלכות חנוכה</div>
  <div class="top">
  <div class="sec"><span class="tag">טור</span><span class="rule"></span></div>
  {tur}
  </div>
  <div class="bottom">
  {sa}
  </div>
  <div class="num">ב</div>
</div>

<div class="page"></div>

'''
s=s[:a]+page+s[b:]
css='''
.content{padding:8mm 14mm 9mm;display:flex;flex-direction:column}
.content .bottom{margin-top:auto;border-top:1.4pt double #b8962e;padding-top:3mm}
.content .bottom .sabox{margin-top:0}
.grp{position:relative;padding:1mm 0 .5mm 27mm;margin-bottom:1.2mm;border-radius:1.5mm}.grp[class*=" g"]{background:#f6f1e4}.grp.nog{background:none}.brk{position:absolute;left:21mm;top:1.2mm;bottom:1.2mm;width:3mm;border:1.4pt solid #7a2e1f;border-right:none;border-radius:1.5mm 0 0 1.5mm}.glab{position:absolute;left:0;top:50%;transform:translateY(-50%);width:20mm;text-align:center;font-family:David;font-size:9pt;color:#7a2e1f;line-height:1.25}.glab b{font-size:12pt}.grp .unit:last-child{margin-bottom:0}
.link{position:absolute;left:0;top:1mm;font-family:David;font-size:8.5pt;font-weight:700;color:#7a2e1f;border:.6pt solid #c9a26a;background:#fbf6ec;border-radius:1.2mm;padding:.2mm 1.5mm;white-space:nowrap}
.tur .ln{font-size:11.8pt;line-height:1.27}.tur .unit{margin-bottom:1.1mm}.siman{font-size:14pt;margin:0}.hil{margin-bottom:1.5mm}
.sa .ln{font-size:11.8pt;line-height:1.3}.sa .unit{margin-bottom:.8mm}.sahead{margin-bottom:1mm}.sabox{padding:2mm 3.5mm 1.5mm}
.rema{font-size:10.4pt;line-height:1.3}
.biur{font-size:9.4pt;line-height:1.25;margin-top:.2mm;margin-bottom:.3mm}
.mm{font-size:9pt}
.cover h1{font-size:60pt}.cover .beh{font-size:32pt}.cover .sub{font-size:20pt}.cover .sub2{font-size:15pt}.cover .desc{font-size:13pt;bottom:32mm}.cover .bsd{font-size:20pt;top:22mm}
.back .slogan{font-size:24pt}.back .mail{font-size:14pt}
</style>'''
s=s.replace('</style>',css,1)
open(sys.argv[2],'w').write(s)
