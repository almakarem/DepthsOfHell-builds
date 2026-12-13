# build52.sh (k52: tuck52 = chest-carried slam book start; head45 also on tithe) -- was build50.sh <tag> <rawbake>: build49 with tuck50 (Interest: the book carried from the hand reach, gen ci_take) (Tithe: no clip change; the fold is game-side, HeldStow "fold") => $W/<tag>/c.glb
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/env.sh
t=$1; src=$2; mkdir -p $W/$t; hb "k52 build $t"; export MMJ=$WW/k48/mm_build.json
$PY $W/k47/wrist_fix47.py $src $W/$t/w0.glb > $W/$t/wfix.txt 2>&1; $PY $W/k44/hands44.py $W/$t/w0.glb $W/$t/k.glb >> $W/$t/wfix.txt 2>&1
cd $W/k45; IDEAL_OVR="${IDEAL_OVR-olivier_ledger:l:0,0.045,-0.03}" $PY $W/k49/seat49.py $W/$t/k.glb $W/$t/s.glb $W/$t/seat.txt && cp $W/$t/s.glb $W/$t/h0.glb && for i in 1 2 3 4 5; do ONLY=${HONLY-olivier_ledger,olivier_slam,olivier_interest,olivier_tithe} $PY head45.py $W/k44/rig/v3.glb $W/$t/h$((i-1)).glb $W/$t/h$i.glb > $W/$t/head_$i.txt; done && $PY wrap45.py $W/$t/h5.glb $W/$t/wr.glb $W/$t/wrap.txt
unset MMJ; $PY $W/k52/tuck52.py $W/$t/wr.glb $W/$t/t.glb $W/$t/tuck.txt; cat $W/$t/tuck.txt; $PY $W/k52/warp52.py $W/$t/t.glb $W/$t/tw.glb $W/$t/warp.txt; cat $W/$t/warp.txt; $PY $W/k52/swap52.py $W/$t/tw.glb $W/$t/c.glb $W/$t/swap.txt; cat $W/$t/swap.txt
$PY $W/k41/wrist_gate.py $W/$t/c.glb > $W/$t/wrist.txt 2>&1; tail -1 $W/$t/wrist.txt; echo BUILD_END
