# ניווט בין השערים והפרקים של חובות הלבבות בבהירות
import html
SHAARIM=[('הקדמה','https://claude.ai/artifact/TX2bfDPfurRAq35Ft8NzEs','hakdama'),
         ('שער הייחוד','https://claude.ai/artifact/XYUyRXWe6yQ2UzQ1nVCfzH','yichud'),
         ('שער ההתבוננות','https://claude.ai/artifact/VA1N6KA2gHrRQkytu2FLC1','bechina')]
CSS='''
#nav{position:sticky;top:0;z-index:8;background:var(--bg);border-bottom:1px solid var(--line);padding:6px 10px;font:15px Arial,sans-serif;text-align:center}
#nav .row{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:3px 0}
#nav a{color:var(--acc);text-decoration:none;border:1px solid var(--line);border-radius:14px;padding:3px 11px;white-space:nowrap}
#nav a.cur{background:var(--acc);color:var(--bg);border-color:var(--acc)}
#nav .pk a{font-size:14px;padding:2px 9px}
h2,h3.fs{scroll-margin-top:90px}
'''
def nav(cur,perakim=()):
    r='<nav id="nav"><div class="row">'
    for name,url,key in SHAARIM:
        if key==cur: r+=f'<a class="cur" href="#top">{name}</a>'
        else: r+=f'<a href="{url}" target="_top">{name}</a>'
    r+='</div>'
    if perakim:
        r+='<div class="row pk">'+''.join(f'<a href="#{i}">{html.escape(l)}</a>' for l,i in perakim)+'</div>'
    return r+'</nav>'
def apply(page,cur,perakim=()):
    page=page.replace('</style>',CSS+'</style>',1)
    return page.replace('<body><main>','<body>'+nav(cur,perakim)+'<main id="top">',1)
