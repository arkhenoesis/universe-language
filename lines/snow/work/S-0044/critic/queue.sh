#!/bin/bash
# all searches one after another, 4 cores, 4 GB; $1 = path of the wrapper that caps memory
Q=$1
$Q 4G timeout 420 python3 pair.py > pair.txt 2>&1
for m in near:300 main:700 edge:300 slopes:300; do $Q 4G timeout ${m#*:} python3 run3.py ${m%:*} > ${m%:*}.txt 2>&1; done
echo done > queue.done
