# main41.sh <tag> <src_bake_dir>: wrist_fix -> pan swing -> install -> import -> shots (k41 list) [-> gates -> 11 groups if FULL=1]
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
t=$1; src=$2; mkdir -p $W/$t; hb "k41 main $t"
$PY $W/k41/wrist_fix.py $W/$src/c.glb $W/$t/c0.glb > $W/$t/wfix.txt 2>&1; $PY $W/k41/hands_fix.py $W/$t/c0.glb $W/$t/c.glb >> $W/$t/wfix.txt 2>&1; $PY $W/k41/wrist_gate.py $W/$t/c.glb > $W/$t/wrist.txt 2>&1; tail -1 $W/$t/wrist.txt
cd $R; job ps_$t $WW/$t $B -b --factory-startup -P tools/character_fit/pan_swing.py -- $RIG $WW/$t/c.glb $WW/pan/bal1.glb $WW/$t/balance.glb $WW/$t/pans.json > /dev/null 2>&1; ls -la $W/$t/balance.glb | cut -c25-
cp $W/$t/balance.glb $R/assets/models/guardian_weapons/olivier_balance.glb; cp $W/$t/c.glb $R/assets/characters/guardians/olivier/olivier_clips.glb; echo installed $t
echo "== diff vs k40c"; $PY $WW/k39/adiff.py $WW/k40c/c.glb $WW/$t/c.glb | grep olivier
glock imp_$t || exit 1; (cd $R && gjob imp_$t $WW/jobs $G --headless --path . --import > /dev/null 2>&1); gunlock
echo "import: $(grep -cE 'SCRIPT ERROR|Parse Error' $W/jobs/imp_$t.log) script/parse"
L=""; for y in 0 45 -45; do for s in coins@0.80 hook@0.70 hook@0.92 interest@0.60 interest@1.20 judgement@1.50 ledger@1.20 ledger@2.30 slam@0.40 slam@0.90 stagger@0.65 sweep@0.60 sweep@1.50 tithe@0.40 tithe@0.80; do L="$L,olivier_${s%@*}@${s#*@}@$y"; done; done
rm -rf $W/k41/sh_$t; mkdir -p $W/k41/sh_$t; bash $W/k34/gs.sh shot_$t $WW/k41/sh_$t --size=3 --shots="${L#,}" | tail -1; echo "shots $(ls $W/k41/sh_$t | wc -l)"
echo SHOTS_END
if [ "$FULL" = 1 ]; then bash $W/k40/g40.sh $t > $W/$t.gates.txt 2>&1; $PY $W/k41/fvol.py $WW/parts4.npz $WW/$t/co > $W/$t/fvol.txt 2>&1; bash $W/k34c/gall.sh $t > $W/$t.gall.txt 2>&1; fi
echo MAIN_END
