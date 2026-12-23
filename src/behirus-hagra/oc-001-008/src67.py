# -*- coding: utf-8 -*-
# exact source extraction helpers for simanim ו-ז
import re
S = '/root/src/'

def line(fn, n):
    return open(S + fn, encoding='utf-8').read().split('\n')[n - 1]

def clean(t):
    t = re.sub(r'<i [^>]*></i>', '', t)
    t = re.sub(r'<small>(.*?)</small>', r'\1', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

def cut(fn, n, start=None, end=None):
    t = clean(line(fn, n))
    a = 0 if start is None else t.index(start)
    if end is None:
        b = len(t)
    else:
        b = t.index(end, a) + len(end)
    return t[a:b]

def find_line(fn, needle):
    for i, l in enumerate(open(S + fn, encoding='utf-8').read().split('\n'), 1):
        if needle in l:
            return i
    raise KeyError(needle)
