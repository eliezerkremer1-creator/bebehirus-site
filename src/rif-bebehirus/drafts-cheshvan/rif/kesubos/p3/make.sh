#!/bin/bash
# usage: make.sh N   (run inside pN)
N=$1; T=/home/claude/rif/kesubos/p1/tools
python3 $T/ins.py rif$N.src rashi.spec r1.tmp | grep -v AMBIG
python3 $T/em.py r1.tmp em.spec r2.tmp
python3 $T/fill.py r2.tmp r3.tmp
python3 $T/punct.py r3.tmp rif$N.txt
python3 $T/vref.py rif$N.txt 130 > vref.out; tail -1 vref.out; grep '!!' vref.out
