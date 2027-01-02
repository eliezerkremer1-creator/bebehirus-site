#!/bin/sh
# Builds parashat Vaera: perakim 6-9 -> src.txt -> vaera.html
cd "$(dirname "$0")" && python3 p6.py && python3 p7.py && python3 p8.py && python3 p9.py && python3 ph.py && python3 mark.py && python3 build.py src.txt vaera.html
