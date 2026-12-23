import re,sys
# flag lines that look like they open with a speaker but lack bold
pat=re.compile(r'^(?:\{[^}]*\} )?(?:ו)?(?:אמר|א"ר|א"ל|אמר ליה|תני|תניא|ת"ר|תנו רבנן|תנא|דרש|מתיב|איתיביה|כי אתא|אמרי|רב|רבי|ר\'|רבן|אביי|רבא)\b')
for i,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    l=l.rstrip('\n'); b=re.sub(r'<<.*?>>','',l)
    if b.startswith(('@','#','%','&')): continue
    if pat.match(b) and '**' not in b[:60]:
        print(i,b[:90])
    # name + אומר/אמר not bolded
    for m in re.finditer(r'((?:רבי|ר\'|רב|רבן|ר"[א-ת])\s?\S+)\s(?:אומר|אמר|אומרים|אמרי)[:,]',b):
        st=m.start()
        if b[max(0,st-2):st]!='**': print(i,'NAME?',b[:90])
