import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
t=open(S+'/rashi_shabbos.txt',encoding='utf-8').read()
parts=re.split(r'<h3>(דף [^<]*)</h3>',t)
want=sys.argv[1:]
for i in range(1,len(parts),2):
    d=parts[i].replace('דף ','').strip()
    if d in want:
        print('=== '+d)
        body=parts[i+1]
        body=re.sub(r'<h2>[^<]*</h2>','',body)
        for m in re.finditer(r'<b>(.*?)</b>\.?(.*?)(?=<b>|$)',body,re.S):
            print('* '+m.group(1).strip()+' | '+m.group(2).strip().replace("''",'"'))
