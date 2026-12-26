#!/bin/bash
# All runs again. FILE = the daily file with the radio flux of 1988 on set to missing:
#   awk '/^#/{print;next} $1>=1988{$26="-1.0";$27="-1.0"}{print}' gfz.txt > masked.txt        use: bash run.sh masked.txt SCRATCH_FOLDER
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; d=$(cd "$(dirname "$0")" && pwd)
python3 -I $d/facts.py $1 > $d/facts.txt; python3 -I $d/plant.py $1 200 > $d/plant.txt
for r in 0 1; do for j in 1 2 3 4; do
  l=$(python3 -c "import sys; sys.path.insert(0, '$d'); import worlds; print(';'.join(list(worlds.W)[$j-1::4]))")
  python3 -I $d/worlds.py "$l" 30 $((10*r+j)) > $2/r$r.$j & done; wait; done
cat $2/r[01].[1-4] > $2/worlds.jsonl; python3 $d/table.py $2/worlds.jsonl > $d/table.txt
(python3 -I $d/witness.py 12 1 > $2/w1 & python3 -I $d/witness.py 12 2 > $2/w2 & wait); cat $2/w1 $2/w2 > $d/witness.txt
