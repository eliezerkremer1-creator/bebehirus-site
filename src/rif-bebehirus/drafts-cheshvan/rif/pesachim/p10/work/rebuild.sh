set -e
cd /home/claude/rif/pesachim/p10/work
python3 annot.py && python3 annot2.py
cd ..
printf '\n' >> rif10.txt; cat work/hadran.txt >> rif10.txt
python3 - <<'PY'
p='rif10.txt'; t=open(p).read()
t=t.replace('וסליקא לה מסכת פסחים\n\n&','וסליקא לה מסכת פסחים\n&'); open(p,'w').write(t)
PY
T=$'רי״ף  ערבי פסחים  פרק עשירי  פסחים'
RIF_TITLE="$T" timeout 900 python3 build2.py rif10.txt body.pdf 2>&1 | grep -v "^{" | tail -3
