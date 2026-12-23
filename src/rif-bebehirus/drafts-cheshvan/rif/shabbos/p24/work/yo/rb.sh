set -e
n=$1; cd /home/claude/rif/shabbos/p$n
T=$(python3 -c "import re;print(re.search(r'@top-center \{ content: \"([^\"]*)\"',open('body.html',encoding='utf-8').read()).group(1))")
cp body.pdf work/body.pre_yo.pdf 2>/dev/null || true
RIF_TITLE="$T" python3 build2.py rif$n.txt body.pdf 2>&1 | grep -v '^$' | tail -5
/home/claude/rif/assemble.sh . /home/claude/rif/shabbos/p$n/rif_shabbos_perek$n.pdf
