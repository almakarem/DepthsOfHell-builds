# hcam.sh <name> <specs>: close-ups centred on a bone at the game camera angle -> $W/k49/<name>/
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
n=$1; rm -rf $W/k49/$n; mkdir -p $W/k49/$n; glock hc_$n || exit 1; hb "k49 hcam $n"
cd $R; HCAM="$2" HCAM_OUT=$WW/k49/$n gjob hc_$n $WW/jobs $G --path . --resolution 600x600 res://tools/probe_k49/hcam.tscn > /dev/null 2>&1
gunlock; grep -cE "SCRIPT ERROR|Parse Error" $W/jobs/hc_$n.log; ls $W/k49/$n | wc -l
