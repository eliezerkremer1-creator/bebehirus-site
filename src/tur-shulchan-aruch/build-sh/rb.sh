cd /home/claude/tur
python3 scripts/$2.py /home/claude/tur/build/$1/$1.html tmp/cfg_$1.json > build/$1/log 2>&1 || exit 1
MSTART=3 python3 scripts/mafteach.py $1 $(($3+1)) > build/$1/mlog 2>&1
python3 scripts/front2.py $1 $3 "$4" >> build/$1/mlog 2>&1
echo done $1
