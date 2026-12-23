import re,sys
for i,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    s=re.sub(r'<<.*?>>','',l); s=re.sub(r'\^\^.*','',s); s=re.sub(r'\{[^}]*\}\s*','',s)
    if s.startswith(('%','@','#')): continue
    if re.match(r'^(ו?ד?(אמר|א"ר|אמרי|תנו רבנן|ת"ר|תניא,|איתמר|מתקיף|מתיב|בעי|בעא|רבי|רב|ר\'|ר"|רבן|רבה|רבא|אביי|שמואל)\b)',s) and '**' not in s[:40]:
        print(i,s.strip()[:90])
