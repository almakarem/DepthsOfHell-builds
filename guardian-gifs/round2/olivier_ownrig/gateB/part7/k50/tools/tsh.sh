# tsh.sh <tag> [clip] [t0 t1]: game shots of the Tithe swap (or another clip) frame by frame at yaw 0/45/-45, size 3 -> $W/k50/ts_<tag>
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
t=$1; c=${2:-tithe}; a=${3:-1.10}; b=${4:-1.50}; L=""
for y in 0 45 -45; do for s in $(awk -v a=$a -v b=$b 'BEGIN{for(x=a;x<=b+1e-6;x+=1/60)printf "%.4f ",x}'); do L="$L,olivier_$c@$s@$y"; done; done
rm -rf $W/k50/ts_$t; mkdir -p $W/k50/ts_$t; bash $W/k34/gs.sh ts50_$t $WW/k50/ts_$t --size=${Z:-3} --shots="${L#,}" | tail -2; echo "shots $(ls $W/k50/ts_$t | wc -l)"; echo TS_END
