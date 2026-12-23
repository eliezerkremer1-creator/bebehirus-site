# stub common for rebuilding from the final PDF
import re
BAD = []
NIK = re.compile(r'[\u0591-\u05C7]')
def norm(t): return re.sub(r'\s+', ' ', t or '').strip()
def grab(*a, **k): return ''
def V(voc, orig=None, key=None): return voc
S = ''
