# tb.sh <name> <json> [only]: test bake + wrist_fix + wrist_gate
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
n=$1; only=${3:-interest,slam}; mkdir -p $W/k42/$n
(cd $R && job tb_$n $WW/k42/$n env CAPWARN=1 OL_ONLY=$only OL_POSE="$2" GM_OUT=$WW/k42/$n/c.glb $B -b --factory-startup -P tools/character_fit/gmoves_c1.py -- olivier > /dev/null 2>&1)
grep -E "Traceback|Error" $W/jobs/tb_$n.log | grep -v run_job | head -3
$PY $W/k41/wrist_fix.py $W/k42/$n/c.glb $W/k42/$n/c0.glb > $W/k42/$n/wfix.txt 2>&1
$PY $W/k41/wrist_gate.py $W/k42/$n/c.glb > $W/k42/$n/raw.txt 2>&1
$PY $W/k41/wrist_gate.py $W/k42/$n/c0.glb > $W/k42/$n/wrist.txt 2>&1
echo "$n RAW"; grep -E "^(interest|slam|ledger) " $W/k42/$n/raw.txt; echo "$n FIXED"; grep -E "^(interest|slam|ledger) " $W/k42/$n/wrist.txt
echo TB_END
