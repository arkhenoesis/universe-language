#!/bin/bash
# four invented years, two at a time, 2 GB each
cd "$(dirname "$0")"; ulimit -v 2000000; export OMP_NUM_THREADS=1
for a in "1 2" "3 4"; do for k in $a; do timeout 600 python3 groups_sim.py $k > groups_sim_seed$k.json & done; wait; done
