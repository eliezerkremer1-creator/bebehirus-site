import json,html,sys
S=json.load(open('isa9.json')); e=html.escape
out=sys.argv[1] if len(sys.argv)>1 else 'isa9.html'
pages=[]
pages.append('''<section class="pg cover"><img src="img/i_cover.jpg"><div class="ct">
<div class="c1">נְבִיאִים לַיְלָדִים</div><div class="c2">סֵפֶר יְשַׁעְיָהוּ · פֶּרֶק א</div>
<div class="c3">סִפּוּרֵי הַנְּבוּאָה בִּלְשׁוֹן פְּשׁוּטָה, עִם הַפְּסוּקִים, עַל פִּי "נְבִיאִים בִּבְהִירוּת"</div></div></section>''')
toc=''.join(f'<div class="ti"><span class="tn">{i+1}</span><span class="tt">{e(s["title"])}</span><span class="tr">{e(s["ref"])}</span></div>' for i,s in enumerate(S))
pages.append(f'''<section class="pg"><div class="ribbon"><h1>לַמְּלַמֵּד וְלַהוֹרִים</h1></div>
<div class="intro">בַּחוֹבֶרֶת זוֹ מְסֻפֶּרֶת הַנְּבוּאָה הָרִאשׁוֹנָה שֶׁבְּסֵפֶר יְשַׁעְיָהוּ, פֶּרֶק א, כְּסִפּוּר רָצוּף לַיְלָדִים, עַל פִּי פְּשַׁט הַמִּקְרָא וּפֵרוּשֵׁי רַשִׁ"י, רַד"ק וְהַמְּצוּדוֹת, כְּפִי שֶׁהֵם מְסֻדָּרִים בְּ"נְבִיאִים בִּבְהִירוּת".<br>הַדֶּרֶךְ הַמֻּמְלֶצֶת: קוֹדֶם מְסַפְּרִים לַיְלָדִים אֶת הַסִּפּוּר, וְאַחַר כָּךְ לוֹמְדִים אִתָּם אֶת הַפְּסוּקִים בִּפְנִים. בְּכָל פֶּרֶק מוּבָא פָּסוּק מֶרְכָּזִי בְּמִסְגֶּרֶת "מִן הַפָּסוּק".</div>
<div class="ribbon"><h1>תּוֹכֶן הָעִנְיָנִים</h1></div><div class="toc">{toc}</div></section>''')
n=1
for s in S:
    st=s['story']; a,b=st[:2],st[2:]
    pages.append(f'''<section class="pg"><div class="ribbon"><h1>{e(s["title"])}</h1></div><div class="ref">{e(s["ref"])}</div>
<div class="pic"><img src="img/{s["img"]}.jpg"></div>
<div class="story"><p class="first">{e(s["first"])}</p>{"".join(f"<p>{e(t)}</p>" for t in a)}</div><div class="num">{n}</div></section>''');n+=1
    pages.append(f'''<section class="pg"><div class="story">{"".join(f"<p>{e(t)}</p>" for t in b)}</div>
<figure class="pic small"><img src="img/{s["img2"]}.jpg"><figcaption>{e(s["cap2"])}</figcaption></figure>
<div class="box quote"><b>מִן הַפָּסוּק</b><div class="qt">{e(s["quote"])}</div><div class="qr">({e(s["ref"].split(",")[0])} {e(s["ref"].split(",")[1].strip().split("–")[0])})</div></div>
<div class="row"><div class="box dyk"><b>הֲיָדַעְתָּ?</b><br>{e(s["didyouknow"])}</div>
<div class="box les"><b>מָה לָמַדְנוּ?</b><br>{e(s["lesson"])}</div></div>
<div class="box qq"><b>שְׁאֵלָה לְשֻׁלְחַן שַׁבָּת</b><br>{e(s["question"])}</div><div class="num">{n}</div></section>''');n+=1
css='''@font-face{font-family:F;src:url(fonts/frank-ruhl-libre-hebrew-500-normal.woff2)}
@font-face{font-family:FB;src:url(fonts/frank-ruhl-libre-hebrew-700-normal.woff2)}
@font-face{font-family:N;src:url(fonts/noto-sans-hebrew-hebrew-800-normal.woff2)}
@font-face{font-family:A;src:url(fonts/alef-hebrew-700-normal.woff2)}
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:F;background:#ccc}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;padding:13mm 15mm 18mm;background:#FFFDF6;
border:4mm double #1F4E8C;display:flex;flex-direction:column;align-items:center;gap:4mm;margin:0 auto}
.ribbon{background:#1F4E8C;color:#fff;border-radius:30px;padding:1.5mm 12mm;box-shadow:0 1.5mm 0 #C9A227}
h1{font-family:N;font-size:24pt;margin:0;line-height:1.5}
.ref{font-family:A;font-size:12pt;color:#8a6d1f;margin-top:-2mm}
.pic{flex:none;width:100%;margin:0;border-radius:6mm;overflow:hidden;border:2mm solid #fff;box-shadow:0 1.5mm 5mm rgba(0,0,0,.25);background:#fff}
.pic img{display:block;width:100%}.pic.small{width:72%}
figcaption{font-family:A;font-size:11.5pt;text-align:center;color:#555;padding:1.5mm 3mm 1mm}
.story{width:100%;font-size:calc(15.5pt*var(--k,1));line-height:1.75;text-align:justify;color:#222}
.story p{margin:0 0 2mm;text-indent:0}
.first::first-letter{font-family:FB;font-size:300%;float:right;line-height:.9;margin-left:2mm;color:#1F4E8C}
.box{width:100%;border-radius:5mm;padding:2.5mm 6mm;font-size:calc(13pt*var(--k,1));line-height:1.6}
.box b{font-family:N;font-size:13pt}
.quote{background:#EAF1FB;border:1mm solid #1F4E8C;text-align:center}.quote b{color:#1F4E8C}
.qt{font-family:FB;font-size:calc(18pt*var(--k,1));line-height:1.6;color:#13315a}.qr{font-family:A;font-size:10.5pt;color:#555}
.row{width:100%;display:flex;gap:4mm}.row .box{flex:1}
.dyk{background:#FFF4D6;border:.8mm solid #E0B23B}.dyk b{color:#9a6b00}
.les{background:#E6F4E3;border:.8mm solid #6BAA5F}.les b{color:#2E6B26}
.qq{background:#F3ECFA;border:.8mm solid #9C7CC4}.qq b{color:#5E3D8C}
.num{position:absolute;bottom:5mm;left:50%;transform:translateX(-50%);font-family:N;font-size:12pt;color:#1F4E8C}
.cover{padding:0;border:none}.cover>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ct{position:absolute;top:10mm;left:10mm;right:10mm;text-align:center;color:#fff;text-shadow:0 0 4mm rgba(10,30,70,.9),0 .6mm 1mm rgba(0,0,0,.6)}
.c1{font-family:N;font-size:46pt;line-height:1.3}.c2{font-family:N;font-size:26pt;color:#FFE08A}.c3{font-family:A;font-size:14pt;margin-top:3mm;padding:0 14mm}
.intro{font-size:15pt;line-height:1.8;text-align:justify;background:#fff;border:.8mm solid #C9A227;border-radius:5mm;padding:5mm 7mm;margin-bottom:6mm}
.toc{width:100%;font-size:17pt}.ti{display:flex;align-items:center;gap:4mm;padding:2.5mm 2mm;border-bottom:.4mm dotted #bbb}
.tn{flex:none;width:9mm;height:9mm;border-radius:50%;background:#1F4E8C;color:#fff;font-family:N;font-size:11pt;display:flex;align-items:center;justify-content:center}
.tt{flex:1;font-family:FB}.tr{font-family:A;font-size:12pt;color:#8a6d1f}
@media print{body{background:none}}'''
JS='''document.fonts.ready.then(()=>{document.querySelectorAll('.pg:not(.cover)').forEach(pg=>{
 const pic=pg.querySelector('.pic'); if(!pic) return; let w=pic.classList.contains('small')?72:100,k=1;
 const over=()=>pg.scrollHeight>pg.clientHeight+1; const set=()=>{pic.style.width=w+'%';pg.style.setProperty('--k',k);};
 while(over()&&(w>45||k>0.8)){ if(w>(pic.classList.contains('small')?50:70)) w-=2; else k-=0.02; set();}
});document.body.dataset.done=1;});'''
open(out,'w').write('<!doctype html><html dir="rtl" lang="he"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>נביאים לילדים – ישעיהו א</title><style>'+css+'</style><body>'+''.join(pages)+'<script>'+JS+'</script></body></html>')
