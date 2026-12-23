#!/bin/bash
# rebuild one perek: buildall.sh N
N=$1; R=/home/claude/rif; W=$R/p2/work_rr
if [ "$N" = 1 ]; then
  cd $R && python3 build2.py rif1.txt body.pdf > $W/build1.log 2>&1 && \
  RIF_MAS="מסכת ברכות" RIF_PRK="פרק ראשון · מאימתי" python3 covers.py >> $W/build1.log 2>&1 && \
  ./assemble.sh . rif_berachos_perek1.pdf >> $W/build1.log 2>&1
else
  cd $R/p$N
  B=${BUILD:-$R/build2.py}; [ -z "$BUILD" ] && [ -f build2.py ] && B=$R/p$N/build2.py
  RIF_TITLE="$(cat $W/title$N.txt)" python3 $B rif$N.txt body.pdf > $W/build$N.log 2>&1 && \
  $R/assemble.sh . rif_berachos_perek$N.pdf >> $W/build$N.log 2>&1
fi
echo "exit $?" >> $W/build$N.log
