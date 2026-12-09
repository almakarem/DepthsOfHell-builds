# stills.sh TAG "yaw:clip:frac:zoom ..." : in-game guardian_look stills (temporary --model_yaw in main.gd under godot.lock,
# reverted before the lock is released; never committed). Optional IMPORT=1 reimports first.
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/ravusb12/env.sh
T=$1; L=$2; M=$R/scripts/main.gd; E=$W/jobs/st_$T.end; rm -f $E
df -h /c | tail -1
glock st_$T || { echo lockstuck > $E; exit 1; }
revert() { sed -i 's/ + deg_to_rad(float(_flag("--model_yaw", "0")))$//' $M; ( cd $R && git diff --stat scripts/main.gd ); }
trap 'revert; gunlock' EXIT
cd $R
if [ -n "$IMPORT" ]; then hb "st $T import"; gjob imp_st_$T $R/.godot $G --headless --path . --import > /dev/null 2>&1; fi
sed -i '4823s/^\t\t\t\tg.model.rotation.y = atan2(-up.x, -up.z)$/\t\t\t\tg.model.rotation.y = atan2(-up.x, -up.z) + deg_to_rad(float(_flag("--model_yaw", "0")))/' $M
echo "yaw lines $(grep -c model_yaw $M)"
mkdir -p $W/shots/$T
for s in $L; do y=${s%%:*}; r=${s#*:}; c=${r%%:*}; r=${r#*:}; fr=${r%%:*}; z=${r#*:}; n=${T}_y${y}_${c}_f${fr}_z$z
  hb "still $n"
  gjob $n $WW/shots/$T $G --path . --resolution 1280x720 -- --scenario=guardian_look --floor=7 --solo --ahead=-1.5 --shot=$WW/shots/$T/$n.png --mobs=ravus --pose=hold --hold=ravus_$c --frac=$fr --gap=0 --zoom=$z --at=1.5 --model_yaw=$y > /dev/null 2>&1
  echo "$n se=$(grep -cE 'SCRIPT ERROR|Parse Error' $W/jobs/$n.log) $(ls $W/shots/$T/$n.png 2>/dev/null)"
done
git diff --name-only 2>/dev/null | grep -E "guardians/ravus/.*_Color\.jpg$" | xargs -r git checkout -- 2>/dev/null
echo done > $E
