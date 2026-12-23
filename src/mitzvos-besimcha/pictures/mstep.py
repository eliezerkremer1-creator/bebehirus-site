# mstep.py dlname nextkey -> js for mikdash tab
import json,sys
mp=json.load(open('mikprompts.json'))
dl,nx=sys.argv[1],sys.argv[2]
t=json.dumps(mp[nx]) if nx!='-' else 'null'
print(f"""const g=document.querySelectorAll('[data-testid="generated-image-gallery"]');let r='';const busy=[...document.querySelectorAll('button')].some(b=>/stop/i.test(b.getAttribute('aria-label')||''));const ims=g.length?g[g.length-1].querySelectorAll('img'):[];const src=ims.length?ims[ims.length-1].src:null;if('{dl}'!='-'&&(!src||busy||src===window.__last)){{r='NOTREADY'}}else{{if('{dl}'!='-'){{const b=await fetch(src).then(r=>r.blob());const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='q_{dl}.png';document.body.appendChild(a);a.click();a.remove();r='dl '+b.size;}}window.__last=src;const t={t};if(t){{const el=document.querySelector('.ProseMirror');el.focus();document.execCommand('insertText',false,t);await new Promise(r=>setTimeout(r,1000));const bt=document.querySelector('button[aria-label="Send"]');r+=bt?(bt.click(),' sent {nx}'):' nobtn'}}}};r""")
