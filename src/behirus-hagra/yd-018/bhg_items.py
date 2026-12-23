# פריטי הבאר הגולה (אות, דיבור, טקסט) מתוך קופסאות השולחן ערוך ב-PDF הסופי
import fitz,re,json
from recon import page_lines
def get_bhg(pdf='old18.pdf'):
    d=fitz.open(pdf); items={}; order=[]
    for pn in range(1,len(d)):
        cur=None
        for bb,s,sz,f,sp in page_lines(d[pn]):
            cols=[c for _,_,c in sp]
            if 10.4<sz<10.6 and 0x5b4a3a in cols:
                if 0xffffff in cols or s.startswith('°'):
                    lab=s.split()[0]; cur=lab
                    if lab not in items or lab=='°':
                        key=lab if lab!='°' else '°'+s[:12]
                        if key not in items: items[key]=s; order.append((pn+1,key)); cur=key
                        else: cur=None
                    else: cur=None
                elif cur: items[cur]+=' '+s
            elif sz>10.7: cur=None
    return [(p,k,items[k]) for p,k in order]
if __name__=='__main__':
    for x in get_bhg(): print(x)
