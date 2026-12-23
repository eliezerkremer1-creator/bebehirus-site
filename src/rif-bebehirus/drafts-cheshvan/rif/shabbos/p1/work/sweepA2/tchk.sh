#!/bin/bash
# per page, list parenthesized hebrew letters (hagaha markers/notes)
f=$1; n=$(pdfinfo $f | awk '/Pages/{print $2}')
for i in $(seq 1 $n); do echo "$i: $(pdftotext -f $i -l $i $f - | grep -o '([א-ת"]\{1,3\})' | tr '\n' ' ')"; done
