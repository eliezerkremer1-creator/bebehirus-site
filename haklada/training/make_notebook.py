# Usage: python3 -I make_notebook.py <train_full.py> <out.ipynb>
import json,sys
code=open(sys.argv[1]).read()
def c(s,t='code'):
    d={'cell_type':t,'metadata':{},'source':s.splitlines(True)}
    return {**d,'execution_count':None,'outputs':[]} if t=='code' else d
cells=[c('# אימון תוכנת ההקלדה\n1. למעלה: **Runtime** ואז **Run all** (הפעל הכול).\n2. מתחת לתא הראשון יופיע כפתור לבחירת קובץ. בחר את **haklada-data.zip**.\n3. להשאיר את הדף פתוח עד שכתוב "הסתיים". בסוף יורד למחשב קובץ בשם **haklada-result.zip**. את הקובץ הזה שולחים בחזרה לקלוד.\n\nאם כתוב שאין GPU: **Runtime** ואז **Change runtime type**, לבחור **T4 GPU**, ולהפעיל שוב.','markdown'),
c("import torch, os, zipfile\nassert torch.cuda.is_available(), 'אין GPU. Runtime -> Change runtime type -> T4 GPU -> Save, ואז Run all שוב.'\nfrom google.colab import files\nif not os.path.exists('data/data.json'):\n    up = files.upload()\n    zipfile.ZipFile(next(iter(up))).extractall('data')\nprint('הקובץ התקבל')"),
c('!pip -q install -U peft transformers'),
c('%%writefile train_full.py\n'+code),
c('!python train_full.py data result 8'),
c("import os\nassert os.path.exists('result/adapter_model.safetensors'), 'האימון לא הסתיים. צלם את המסך ושלח לקלוד.'\n!cd result && zip -q ../haklada-result.zip *\nfiles.download('haklada-result.zip')\nprint('הסתיים. שלח לקלוד את haklada-result.zip')")]
json.dump({'nbformat':4,'nbformat_minor':0,'metadata':{'accelerator':'GPU','colab':{'gpuType':'T4','provenance':[]},'kernelspec':{'name':'python3','display_name':'Python 3'}},'cells':cells},open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
