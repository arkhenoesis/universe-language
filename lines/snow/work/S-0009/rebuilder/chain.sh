#!/bin/sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -u attack.py 5 35 control > control.txt 2>&1
python3 -u extra.py > extra.txt 2>&1
python3 -u search.py 2 900 > search_2.txt 2>&1
