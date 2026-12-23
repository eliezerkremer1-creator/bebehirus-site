import re,sys
# unbold תנו רבנן / ת"ר / תניא / תנא (not names); keep names that follow
W=r'(?:ו|ד|ה)?(?:תנו רבנן|ת"ר|תניא נמי הכי|תנ"ה|תניא|תנא)'
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read(); o=t
    # whole bold = only the word
    t=re.sub(r'\*\*('+W+r')\*\*',r'\1',t)
    # bold starting with the word followed by more (e.g. "תניא, ר' שמעון")
    t=re.sub(r'\*\*('+W+r')([,:]?\s+)(?!\*\*)([^*]+?)\*\*',lambda m:m.group(1)+m.group(2)+'**'+m.group(3)+'**',t)
    if t!=o:
        open(f,'w',encoding='utf-8').write(t); print(f, len(re.findall(r'\*\*',o))-len(re.findall(r'\*\*',t)))
