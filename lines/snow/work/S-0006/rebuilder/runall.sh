#!/bin/sh
# two processes, one core each; prefix with a memory limiter if wanted. seeds 20, 21, 24 were run the same way before.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
(python3 exact.py > exact.txt; python3 -u search.py 3 > search.txt 2>&1) &
(for s in 22 25 23; do python3 -u attack.py $s 70 > attack_$s.txt; done) &
wait
