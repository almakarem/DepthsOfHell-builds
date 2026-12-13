# build45.sh <tag>: k44h clips -> seat45 (pole in the palm) -> head45 (Balance >= 8 cm off the skull) -> wrap45 (fingers wrap the prop)
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
t=$1; mkdir -p $W/$t; cd $W/k45
$PY seat45.py $W/k44h/c.glb $W/$t/s.glb $W/$t/seat.txt && cp $W/$t/s.glb $W/$t/h0.glb && for i in 1 2 3 4 5; do $PY head45.py $W/k44/rig/v3.glb $W/$t/h$((i-1)).glb $W/$t/h$i.glb > $W/$t/head_$i.txt; done && $PY wrap45.py $W/$t/h5.glb $W/$t/c.glb $W/$t/wrap.txt
