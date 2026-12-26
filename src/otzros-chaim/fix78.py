# תיקונים בארבעת השערים האחרונים: אוסף את fixes-*.tsv של ההגהה ועוד החלטות העריכה, מחיל על הקבצים ושומר רשימה אחת (fix78.tsv)
import glob,os
L=[]
for d in('yaakov','rachel','hearot','onaah'):
    for f in sorted(glob.glob(d+'/fixes-*.tsv')):
        for l in open(f,encoding='utf8').read().split('\n'):
            p=l.split('\t')
            if len(p)<4: continue
            new=p[2]
            if '[שיסבול]' in new or '[יש]' in new or "[הנק']" in new: new=new.replace('[','').replace(']',''); p[3]='קרע'
            L.append((d+'/'+p[0],p[1],new,p[3],p[4] if len(p)>4 else ''))
L+=[('hearot/text-2.txt','וזה ויהושע','וז"ש ויהושע','דפוס','ע"ח: וז"ש'),
('yaakov/eifa-print-1.txt','לצד נטייתם פני','לצד נטיית פני','דפוס','לפי הלשון'),
('yaakov/eifa-print-2.txt','וא"ש את"ס','וא"ש את"ם','הגהה','ם עגולה')]
if __name__=='__main__':
    o=[]
    for f,a,b,k,r in L:
        t=open(f,encoding='utf8').read()
        if a in t and t.count(a)==1 and not (b in t and a in b): open(f,'w',encoding='utf8').write(t.replace(a,b))
        elif b not in t: print('!!',f,t.count(a),a)
        o.append('\t'.join((f,a,b,k,r)))
    open('fix78.tsv','w',encoding='utf8').write('\n'.join(o)+'\n'); print(len(o))
