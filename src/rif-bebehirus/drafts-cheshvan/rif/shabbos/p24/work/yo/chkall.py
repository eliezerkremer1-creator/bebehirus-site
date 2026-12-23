import sys
sys.path.insert(0,'/home/claude/rif/shabbos/p24')
from weasyprint import HTML
from chk import check
import io,contextlib
d=sys.argv[1]
doc=HTML(filename=d+'/body.html').render()
with contextlib.redirect_stdout(io.StringIO()): b=check(doc)
print(d, len(doc.pages), b)
