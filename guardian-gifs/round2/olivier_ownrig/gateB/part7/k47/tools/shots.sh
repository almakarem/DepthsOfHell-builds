# shots.sh <tag>: HIGH-timestamp game shots at 5 yaws (size 1.2) into $W/k47/sh_<tag>
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
t=$1; L=""; for y in 0 45 -45 90 -90; do for s in slam@0.30 slam@1.00 ledger@1.00 ledger@1.60 ledger@2.20 tithe@1.00 tithe@1.40 judgement@1.00 judgement@2.00 hook@0.80 hook@0.95; do L="$L,olivier_${s%@*}@${s#*@}@$y"; done; done
rm -rf $W/k47/sh_$t; mkdir -p $W/k47/sh_$t; bash $W/k34/gs.sh sh47_$t $WW/k47/sh_$t --size=${Z:-1.2} --shots="${L#,}" | tail -2; echo "shots $(ls $W/k47/sh_$t | wc -l)"; echo SH_END
