import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
R=open(S+'/rashi_shabbos.txt',encoding='utf-8').read()
R=re.sub(r'<h2>.*?</h2>','',R)
parts=re.split(r'<h3>(.*?)</h3>',R)
D={}
for i in range(1,len(parts),2):
    k=parts[i].strip()
    body=re.sub(r'\{<small>.*?</small>\}','',parts[i+1],flags=re.S)
    D[k]=[(re.sub(r'\s+',' ',a).strip(),re.sub(r'\s+',' ',b).strip(' .')) for a,b in re.findall(r'<b>(.*?)</b>\.?(.*?)(?=<b>|$)',body,re.S)]
def norm(s): return re.sub(r'\s+',' ',s.replace("''",'"')).strip()
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='cand':
        rif=open(sys.argv[2],encoding='utf-8').read()
        rif=re.sub(r'[{}@#:.,;?!\-\[\]()]',' ',rif); rif=' '+re.sub(r'\s+',' ',rif)+' '
        for k in sys.argv[3:]:
            for a,b in D[k]:
                dh=norm(a).replace("מתני'",'').strip(' .:')
                if dh and (' '+dh+' ') in rif:
                    print(k,'|',norm(a),'|',norm(b)[:250])
