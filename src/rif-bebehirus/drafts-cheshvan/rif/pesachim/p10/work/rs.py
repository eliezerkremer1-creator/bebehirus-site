import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
_c={}
def amud(mas,daf):
    if mas not in _c:
        t=open(S+'rashi_all/'+mas+'.txt').read().replace("''",'"')
        d={}
        for m in re.finditer(r'<h3>דף ([^<]*)</h3>\n?(.*?)(?=<h3>|\Z)',t,re.S): d[m.group(1).strip()]=m.group(2)
        _c[mas]=d
    return _c[mas][daf]
def entries(mas,daf):
    a=amud(mas,daf)
    return [(m.group(1),m.group(2)) for m in re.finditer(r'<b>(.*?)</b>\.?\s*(.*?)(?=<b>|\Z)',a,re.S)]
if __name__=='__main__':
    for dh,tx in entries(sys.argv[1],sys.argv[2]): print('**',dh,'::',tx.strip()[:200])
