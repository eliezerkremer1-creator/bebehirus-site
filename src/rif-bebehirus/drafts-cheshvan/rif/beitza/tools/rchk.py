import re,sys,glob
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def clean(t):
    t=re.sub(r'<[^>]+>','',t).replace("''",'"')
    return re.sub(r'\s+',' ',t)
R={}
def rashi(m):
    if m not in R: R[m]=clean(open(S+'rashi_all/'+m+'.txt').read())
    return R[m]
allr=' '.join(rashi(m[len(S)+10:-4]) for m in glob.glob(S+'rashi_all/*.txt'))
t=open(sys.argv[1]).read()
n=0
for dh,tx in re.findall(r'<<(.*?)\|(.*?)>>',t):
    n+=1
    if tx not in rashi(__import__('os').environ.get('MAS','יומא')) and tx not in allr: print('RASHI NOT FOUND:',dh,'|',tx[:80])
print(n,'rashi notes checked')
