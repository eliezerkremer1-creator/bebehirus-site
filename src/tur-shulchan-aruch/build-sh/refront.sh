cd /home/claude/tur
fix(){ python3 - "$1" <<'P'
import re,sys
f=f'/home/claude/tur/build/{sys.argv[1]}/{sys.argv[1]}.html'; h=open(f).read()
h2=re.sub(r'לשון הטור מסודר לפי העניין, ?<br>(.*?)<br>ותחתיו פסק השולחן ערוך והרמ״א','הטור, ותחתיו השולחן ערוך והרמ״א – מסודרים לפי העניין,<br>עם מראי מקומות וביאורים קצרים על פי הבית יוסף ושאר המפרשים',h)
open(f,'w').write(h2); print(sys.argv[1], h!=h2)
P
}
K(){ grep -o "mafteach pages [0-9]*" build/$1/mlog | tail -1 | grep -o "[0-9]*$"; }
for v in v1b:'חלק א - סימנים א-רמא' v2b:'חלק ב - סימנים רמב-תכח' v3c:'חלק ג - סימנים תכט-תרצז'; do n=${v%%:*}; t=${v#*:}; fix $n; python3 scripts/front2.py $n $(K $n) "$t"; done
for v in yd1:'חלק א - סימנים א-קלח' yd2:'חלק ב - סימנים קלט-רנט' yd3:'חלק ג - סימנים רס-תג'; do n=${v%%:*}; t=${v#*:}; fix $n; python3 scripts/front3.py $n $(K $n) "$t"; done
export CHELEK='אבן העזר'
for v in eh1:'חלק א - סימנים א-קיח' eh2:'חלק ב - סימנים קיט-קעח'; do n=${v%%:*}; t=${v#*:}; fix $n; python3 scripts/front4.py $n $(K $n) "$t"; done
export CHELEK='חושן משפט'
for v in cm1:'חלק א - סימנים א-צו' cm2:'חלק ב - סימנים צז-קעה' cm3:'חלק ג - סימנים קעו-רנח' cm4:'חלק ד - סימנים רנט-תכז'; do n=${v%%:*}; t=${v#*:}; fix $n; python3 scripts/front4.py $n $(K $n) "$t"; done
echo ALLDONE
