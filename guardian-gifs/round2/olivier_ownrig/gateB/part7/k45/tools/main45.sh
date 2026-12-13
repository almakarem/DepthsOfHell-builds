# main45.sh <tag>: $W/<tag>/c.glb (final clips) -> wrist gate -> pan swing -> install -> import -> hand shots (size 3 + close) -> probe [-> gates -> 11 groups if FULL=1]
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
t=$1; hb "k45 main $t"
$PY $W/k41/wrist_gate.py $W/$t/c.glb > $W/$t/wrist.txt 2>&1; tail -1 $W/$t/wrist.txt
cd $R; job ps_$t $WW/$t $B -b --factory-startup -P tools/character_fit/pan_swing.py -- $RIG $WW/$t/c.glb $WW/pan/bal1.glb $WW/$t/balance.glb $WW/$t/pans.json > /dev/null 2>&1; ls -la $W/$t/balance.glb | cut -c25-
cp $W/$t/balance.glb $R/assets/models/guardian_weapons/olivier_balance.glb; cp $W/$t/c.glb $R/assets/characters/guardians/olivier/olivier_clips.glb; echo installed $t
glock imp_$t || exit 1; (cd $R && gjob imp_$t $WW/jobs $G --headless --path . --import > /dev/null 2>&1); gunlock
echo "import: $(grep -cE 'SCRIPT ERROR|Parse Error' $W/jobs/imp_$t.log) script/parse"
L=""; for s in idle@1.00@0 walk@0.50@0 hook@0.70@0 hook@0.92@45 sweep@0.60@0 sweep@1.50@0 slam@0.50@0 slam@0.50@-45 slam@1.10@0 interest@0.60@0 interest@1.20@45 judgement@1.00@0 coins@0.60@0 ledger@1.20@0 ledger@2.45@0 tithe@0.50@0 tithe@1.50@0 phase@1.00@0; do L="$L,olivier_$s"; done
for z in ${ZS:-1.2 3}; do rm -rf $W/k45/hs_${t}_$z; mkdir -p $W/k45/hs_${t}_$z; bash $W/k34/gs.sh hs_${t}_$z $WW/k45/hs_${t}_$z --size=$z --shots="${L#,}" | tail -1; done
echo SHOTS_END
glock probe_$t || exit 1; (cd $R && PROBE_OUT=$WW/$t/probe.jsonl PROBE_STEP=6 gjob probe_$t $WW/$t $G --headless --path . res://tools/probe/guardian_probe.tscn > /dev/null 2>&1); gunlock
$PY $W/k43/probe/cmp.py $WW/$t/c.glb $WW/$t/probe.jsonl > $W/$t/probe.txt 2>&1; tail -1 $W/$t/probe.txt
echo PROBE_END
if [ "$FULL" = 1 ]; then bash $W/k40/g40.sh $t > $W/$t.gates.txt 2>&1; bash $W/k34c/gall.sh $t > $W/$t.gall.txt 2>&1; fi
echo MAIN_END
