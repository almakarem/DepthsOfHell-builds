# live.sh <name> <specs>: live playback frames -> $W/k49/<name>/
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
n=$1; rm -rf $W/k49/$n; mkdir -p $W/k49/$n; glock lv_$n || exit 1; hb "k49 live $n"
cd $R; LIVE="$2" LIVE_OUT=$WW/k49/$n gjob lv_$n $WW/jobs $G --path . --fixed-fps 60 --resolution 500x500 res://tools/probe_k49/live.tscn > /dev/null 2>&1
gunlock; grep -E "LIVE|SCRIPT ERROR|Parse Error" $W/jobs/lv_$n.log | head; ls $W/k49/$n | wc -l
