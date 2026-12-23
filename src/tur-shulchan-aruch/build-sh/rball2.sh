cd /home/claude/tur
S1='.mm{white-space:normal}'
S3='.mm{white-space:normal}.page .tur .unit{margin-bottom:.4mm}.page .sabox .unit{margin-bottom:.2mm}'
SPREADCSS=$S1 bash /tmp/rbo.sh v1b flow7 'חלק א - סימנים א-רמא' & SPREADCSS=$S1 bash /tmp/rbo.sh v2b flow7 'חלק ב - סימנים רמב-תכח' & wait
SPREADCSS=$S3 bash /tmp/rbo.sh v3c flow8 'חלק ג - סימנים תכט-תרצז' & SPREADCSS=$S1 bash /tmp/rbyd7.sh yd1 'חלק א - סימנים א-קלח' & wait
SPREADCSS=$S1 bash /tmp/rbyd7.sh yd2 'חלק ב - סימנים קלט-רנט' & SPREADCSS=$S1 bash /tmp/rbyd7.sh yd3 'חלק ג - סימנים רס-תג' & wait
export SPREADCSS=$S1
CHELEK='אבן העזר' bash /tmp/rb6.sh eh1 'חלק א - סימנים א-קיח' & CHELEK='אבן העזר' bash /tmp/rb6.sh eh2 'חלק ב - סימנים קיט-קעח' & wait
CHELEK='חושן משפט' bash /tmp/rb6.sh cm1 'חלק א - סימנים א-צו' & CHELEK='חושן משפט' bash /tmp/rb6.sh cm2 'חלק ב - סימנים צז-קעה' & wait
CHELEK='חושן משפט' bash /tmp/rb6.sh cm3 'חלק ג - סימנים קעו-רנח' & CHELEK='חושן משפט' bash /tmp/rb6.sh cm4 'חלק ד - סימנים רנט-תכז' & wait
echo ALLDONE
