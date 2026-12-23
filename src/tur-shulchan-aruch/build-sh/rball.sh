cd /home/claude/tur
export SPREADCSS='.mm{white-space:normal}'
bash /tmp/rb.sh v1b flow7 4 'חלק א - סימנים א-רמא' & bash /tmp/rb.sh v2b flow7 4 'חלק ב - סימנים רמב-תכח' & wait
bash /tmp/rbyd7.sh yd1 'חלק א - סימנים א-קלח' & bash /tmp/rbyd7.sh yd2 'חלק ב - סימנים קלט-רנט' & wait
bash /tmp/rbyd7.sh yd3 'חלק ג - סימנים רס-תג' &
SPREADCSS='.mm{white-space:normal}.page .tur .unit{margin-bottom:.4mm}.page .sabox .unit{margin-bottom:.2mm}' bash /tmp/rb.sh v3c flow8 4 'חלק ג - סימנים תכט-תרצז' & wait
echo ALLDONE
