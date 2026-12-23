#!/bin/bash
# dir n name heb
E=$' '
reb(){ d=$1; n=$2; nm=$3; hb=$4
  cd /home/claude/rif/$d || return
  B=/home/claude/rif/build2.py; [ -f build2.py ] && [ "$d" != "." ] && B=$PWD/build2.py
  src=$(ls rif$n.txt 2>/dev/null || echo rif1.txt)
  RIF_TITLE="רי״ף${E}${E}${nm}${E}${E}פרק ${hb}${E}${E}ברכות" python3 $B $src body.pdf 2>&1 | grep -v WARN | tail -1
  RIF_MAS="מסכת ברכות" RIF_PRK="פרק ${hb} · ${nm}" python3 /home/claude/rif/covers.py >/dev/null 2>&1
  out=$( [ "$d" = "." ] && echo /home/claude/rif/rif_berachos_perek1.pdf || echo /home/claude/rif/$d/rif_berachos_perek$n.pdf )
  /home/claude/rif/assemble.sh . $out
}
reb . 1 "מאימתי" "ראשון" &
reb p2 2 "היה קורא" "שני" &
reb p3 3 "מי שמתו" "שלישי" &
reb p4 4 "תפלת השחר" "רביעי" &
wait
reb p5 5 "אין עומדין" "חמישי" &
reb p6 6 "כיצד מברכין" "שישי" &
reb p7 7 "שלשה שאכלו" "שביעי" &
reb p8 8 "אלו דברים" "שמיני" &
wait
