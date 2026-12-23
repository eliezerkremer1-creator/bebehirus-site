# post-fixes to sec8 according to Ishei Yisrael (IY page in comment)
import json,re,unicodedata as u
N=lambda s:u.normalize('NFD',s)
def rx(s):
    s=N(s); out=''
    for ch in s:
        if ch==' ': out+=r'[\s־]+'
        elif '֑'<=ch<='ׇ': out+=re.escape(ch)+'?'
        else: out+='[֑-ֽ֯]*'+re.escape(ch)
    return out
def apply(fn,fixes):
    S=json.load(open(fn)); cnt={}
    for a,b in fixes:
        r=re.compile(rx(a)); n=0
        for i,(t,x) in enumerate(S):
            if not isinstance(x,str): continue
            y,k=r.subn(N(b),N(x)); 
            if k: S[i]=[t,y]; n+=k
        cnt[a]=n
    json.dump(S,open(fn,'w'),ensure_ascii=False)
    for a,n in cnt.items():
        if n==0: print('NOT APPLIED:',a)
FIX8=[
 ('גָּדְלוֹ וְטוּבוֹ לִפְנֵי עוֹלָם','גָּדְלוֹ וְטוּבוֹ מָלֵא עוֹלָם'),   # IY 242
 ('עַל שֶׁבַח מַעֲשֵׂי יָדֶיךָ','עַל שֶׁבַח מַעֲשֵׂה יָדֶיךָ'),      # IY 244
 ('סַבְרִי מָרָנָן:','סַבְרִי מָרָנָן וְרַבָּנָן וְרַבּוֹתַי:'),     # IY 228
]
FIX={
 'sec8.json':FIX8+[('הַיָּד שֶׁנִּשְׁתַּלְּחָה בְּמִקְדָּשֶׁךָ','הַיָּד הַשְּׁלוּחָה בְּמִקְדָּשֶׁךָ')],
 'sec9.json':[('וְעוֹלַת רֹאשׁ חוֹדֶשׁ','וְעוֹלַת רֹאשׁ חֹדֶשׁ')],
}
if __name__=='__main__':
    for f,l in FIX.items(): apply(f,l)
