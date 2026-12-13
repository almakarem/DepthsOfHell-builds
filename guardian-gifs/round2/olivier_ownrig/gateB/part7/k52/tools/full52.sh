source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
unset OL_POSE LU_KEYDBG; export PSD="slam:1.5,tithe:1.8"; t=$1
bash $W/k52/build52.sh $t $W/${RAW:-k52g}/c.glb > $W/k52/build_$t.txt 2>&1
bash $W/k51/run51.sh $t
bash $W/k50/g50.sh $t > $W/$t.gates.txt 2>&1
bash $W/k34c/gall.sh $t > $W/$t.gall.txt 2>&1
echo FULL_END > $W/k52/full52_$t.end
