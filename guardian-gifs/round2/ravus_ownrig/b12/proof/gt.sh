# gt.sh TAG ONLY: godot.lock, import (retry once), the tests, unlock; writes jobs/gt_TAG.end
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/ravusb12/env.sh
TAG=$1; ONLY=$2; E=$W/jobs/gt_$TAG.end; rm -f $E
glock gt_$TAG || { echo lockstuck > $E; exit 1; }
cd $R; hb "gt $TAG import"
gjob imp_$TAG $R/.godot $G --headless --path . --import > /dev/null 2>&1
[ -e $W/jobs/imp_$TAG.failed ] && gjob imp_$TAG $R/.godot $G --headless --path . --import > /dev/null 2>&1
hb "gt $TAG tests"
gjob t_$TAG $WW/jobs $G --headless --path . res://tests/run_tests.tscn -- --only=$ONLY > /dev/null 2>&1
git diff --name-only 2>/dev/null | grep -E "guardians/ravus/.*_Color.jpg$" | xargs -r git checkout -- 2>/dev/null
gunlock
if grep -qE "FAIL|SCRIPT ERROR|Parse Error" $W/jobs/t_$TAG.log || ! grep -q "ALL TESTS PASSED" $W/jobs/t_$TAG.log; then echo fail > $E; else echo pass > $E; fi
hb "gt $TAG $(cat $E)" t_$TAG.log
