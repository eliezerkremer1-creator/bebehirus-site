#!/bin/bash
R=/home/claude/rif
for spec in "eruvin/p1 rif1.txt rif_eruvin_perek1.pdf" "eruvin/p6 rif6.txt rif_eruvin_perek6.pdf X" "eruvin/p8 rif8.txt rif_eruvin_perek8.pdf" "eruvin/p9 rif9.txt rif_eruvin_perek9.pdf" "eruvin/p10 rif10.txt rif_eruvin_perek10.pdf" "rh/p3 rif3.txt rif_rh_perek3.pdf" "rh/p4 rif4.txt rif_rh_perek4.pdf" "pesachim/p1 rif1.txt rif_pesachim_perek1.pdf"; do
  set -- $spec
  echo "=== $1 $(date +%T)"
  if [ "$4" = X ]; then export BUILDER=$R/eruvin/rr/build2_x.py; else unset BUILDER; fi
  bash $R/eruvin/rr/rebuild.sh $R/$1 $2 $R/$1/$3
done
echo ALLDONE $(date +%T)
