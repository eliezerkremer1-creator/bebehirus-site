import fitz
OLD='/home/claude/yd18/old18.pdf'
def first_text_y(pdf):
    p=fitz.open(pdf)[0]
    return min(s['bbox'][1] for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] if s['size']>12 and s['text'].strip())
def last_text_y1(pdf):
    p=fitz.open(pdf)[0]
    return max(s['bbox'][3] for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] if s['text'].strip())
