cd /home/claude/tur
python3 scripts/flow7.py /home/claude/tur/build/$1/$1.html tmp/cfg_$1.json > build/$1/log 2>&1 || exit 1
K=3
for t in 1 2 3; do MSTART=3 python3 scripts/mafteach.py $1 $((K+1)) > build/$1/mlog 2>&1; M=$(grep -o "mafteach pages [0-9]*" build/$1/mlog | grep -o "[0-9]*$"); [ "$M" = "$K" ] && break; K=$M; done
python3 scripts/front3.py $1 $K "$2" >> build/$1/mlog 2>&1
echo done $1
