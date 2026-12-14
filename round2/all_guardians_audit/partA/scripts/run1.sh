#!/bin/bash
# run1.sh gid code scale
W=C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/audit_a
T=/c/Users/TheAMSA/Documents/Projects/tripo-models
cd $W
start=$(date +%s)
"D:/SteamLibrary/steamapps/common/Blender/blender.exe" -b --factory-startup -P scripts/audit.py -- $1 $(ls $T/$2_front_*.glb) in/$1_tripo.glb in/$1_clips.glb $3 $W/out/$1 > $W/out_$1.log 2>&1
echo "$1 done rc=$? $(( $(date +%s)-start ))s" >> $W/progress.txt
