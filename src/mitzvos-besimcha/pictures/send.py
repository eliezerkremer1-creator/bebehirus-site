import json,sys
q=json.load(open('queue.json'));d=dict((k,p) for k,p in q)
k=sys.argv[1]
print("const t="+json.dumps(d[k])+";const el=document.querySelector('.ProseMirror');el.focus();document.execCommand('insertText',false,t);await new Promise(r=>setTimeout(r,1000));const b=document.querySelector('button[aria-label=\"Send\"]');b?(b.click(),'sent'):'nobtn'")
