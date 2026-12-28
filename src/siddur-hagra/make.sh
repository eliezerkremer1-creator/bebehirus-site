set -e
cd /home/claude/siddur
for b in build2 build3 build4 build5 build6 build7 build8 build9 build10 build11; do python3 $b.py >/dev/null; done
python3 postfix.py sec7.json sec8.json sec9.json sec10.json sec11.json
python3 fixes8.py
python3 avos.py
python3 y9.py
python3 y10.py
python3 y8.py
python3 ygra.py
python3 yiy.py
python3 harmonize.py
python3 rav1.py
python3 rav2.py
python3 ae_fix3.py
python3 ae_fix4.py
python3 ae_fix5.py
python3 ae_fix6.py
python3 ae_fix7.py
python3 ae_notes.py
