# gates.sh <bake>: olgate (every frame, mesh dumps every 2nd), strut, slide, limb, pops, prop_gate, keys
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
n=$1; cd $R; rm -rf $W/$n/co
echo "== olgate"; hb "olgate full $n"; job agf_$n $WW/$n env LG_STEP=1 DUMP=$WW/$n/co DUMP_STEP=2 $B -b --factory-startup -P $WW/olgate.py -- $RIG $WW/$n/c.glb $WW/$n/olgate_full.json "" > /dev/null 2>&1; grep -E "Traceback|Error|CLIP|CAPS" $W/jobs/agf_$n.log | cut -c1-420
echo "== prop_gate"; hb "prop_gate $n"; job prop_$n $WW/$n $B -b --factory-startup -P tools/character_fit/prop_gate.py -- $RIG $WW/$n/c.glb olivier $WW/$n/prop.json > /dev/null 2>&1; grep -E "Traceback" $W/jobs/prop_$n.log; $PY $W/pgsum.py $W/jobs/prop_$n.log
echo "== strut"; hb "strut $n"; mkdir -p $W/$n/strutviz; (cd $W; $PY strut4b.py $WW/parts4_v8.npz $WW/$n/co $WW/$n/strut4.json $WW/$n/strutviz > $W/$n/strut.txt 2>&1); grep -E "STRUT4|Traceback" $W/$n/strut.txt | cut -c1-200
echo "== slide"; hb "slide $n"; job sl_$n $WW/$n $B -b --factory-startup -P $WW/slide.py -- $WW/$n/c.glb $WW/$n/slide.json > /dev/null 2>&1; grep -E "SLIDE|Traceback" $W/jobs/sl_$n.log | cut -c1-260
echo "== limb"; hb "limb $n"; job lg_$n $WW/$n env LG_STEP=1 $B -b --factory-startup -P $WW/limb_gate.py -- $RIG $WW/$n/c.glb $WW/$n/limb.json "" > /dev/null 2>&1; grep -E "Traceback|REST|LIMB" $W/jobs/lg_$n.log | cut -c1-400
echo "== pops"; job pops_$n $WW/$n $B -b --factory-startup -P $WW/pops.py -- $WW/$n/c.glb > /dev/null 2>&1; grep POPS $W/jobs/pops_$n.log
echo "== keys"; cd $W; $PY keys.py $n/co $n/keys.json 2>&1 | tail -16
echo "== elbow"; $PY $W/k34c/eg/elbow_gate.py $W/$n/c.glb --skin $RIG --quiet 2>&1 | tail -20
echo GATES_END
