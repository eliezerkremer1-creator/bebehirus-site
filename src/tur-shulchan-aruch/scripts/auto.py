import re,sys,subprocess
s=sys.argv[1]
raw=subprocess.run(['python3','show.py','tur',s,s],cwd='/home/claude/tur/src',capture_output=True,text=True,input=None).stdout if False else None
