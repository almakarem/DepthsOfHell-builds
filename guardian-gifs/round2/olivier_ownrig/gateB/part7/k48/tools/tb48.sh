# tb48.sh <name> <json> <only>: raw trial bake
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
n=$1; mkdir -p $W/k48/$n
export OL_POSE="$2" OL_ONLY=$3 CAPWARN=1; (cd $R && job tb_$n $WW/k48/$n env GM_OUT=$WW/k48/$n/c.glb $B -b --factory-startup -P tools/character_fit/gmoves_c1.py -- olivier > /dev/null 2>&1)
grep -E "Traceback|Error|CAPWARN" $W/jobs/tb_$n.log | grep -v run_job | sort | uniq -c | sort -rn | cut -c1-200 | head
echo TB_END
