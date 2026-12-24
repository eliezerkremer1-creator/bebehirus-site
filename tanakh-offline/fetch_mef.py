import json,urllib.request,urllib.parse,time,os,sys
BOOKS="Genesis,Exodus,Leviticus,Numbers,Deuteronomy,Joshua,Judges,I Samuel,II Samuel,I Kings,II Kings,Isaiah,Jeremiah,Ezekiel,Hosea,Joel,Amos,Obadiah,Jonah,Micah,Nahum,Habakkuk,Zephaniah,Haggai,Zechariah,Malachi,Psalms,Proverbs,Job,Song of Songs,Ruth,Lamentations,Ecclesiastes,Esther,Daniel,Ezra,Nehemiah,I Chronicles,II Chronicles".split(",")
COMS=["Rashi","Ibn Ezra","Ramban","Sforno","Rashbam","Radak","Metzudat David","Metzudat Zion","Malbim","Or HaChaim","Ralbag"]
OK=("public domain","cc0")
import subprocess
def get(u):
    for i in range(4):
        r=subprocess.run(["curl","-s","-m","90","-w","\n%{http_code}",u],capture_output=True)
        body,_,code=r.stdout.rpartition(b"\n")
        try: code=int(code)
        except: code=0
        if code in(200,404,400): return code,body
        time.sleep(2*(i+1))
    return code,b""
out=open("report.tsv","a")
for c in COMS:
    for b in BOOKS:
        t=f"{c} on {b}"; fn=t.replace(" ","_")+".json"
        if os.path.exists(fn): continue
        s,raw=get("https://www.sefaria.org/api/v3/texts/"+urllib.parse.quote(t.replace(" ","_"))+".1?version=hebrew")
        if s!=200: out.write(f"{t}\tMISSING {s}\n"); out.flush(); continue
        d=json.loads(raw)
        if "error" in d: out.write(f"{t}\tMISSING\n"); out.flush(); continue
        av=[a for a in d.get("available_versions",[]) if a["language"]=="he"]
        good=[a for a in av if (a.get("license") or "").lower() in OK]
        if not good: out.write(f"{t}\tNOLICENSE {[(a['versionTitle'],a.get('license')) for a in av]}\n"); out.flush(); continue
        s2,ri=get("https://www.sefaria.org/api/v2/raw/index/"+urllib.parse.quote(t.replace(" ","_")))
        cats=json.loads(ri).get("categories",[]) if s2==200 else []
        got=False
        for a in sorted(good,key=lambda a:-(a.get("priority") or 0)):
            u="https://storage.googleapis.com/sefaria-export/json/"+"/".join(urllib.parse.quote(x) for x in cats+[t,"Hebrew",a["versionTitle"]])+".json"
            s3,body=get(u)
            if s3==200 and len(body)>200:
                open(fn,"wb").write(body); out.write(f"{t}\tOK\t{a['versionTitle']}\t{a.get('license')}\t{len(body)}\n"); out.flush(); got=True; break
        if not got: out.write(f"{t}\tDLFAIL {cats} {[a['versionTitle'] for a in good]}\n"); out.flush()
        time.sleep(0.25)
print("done")
