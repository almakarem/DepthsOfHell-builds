# yshot.sh YAW TAG "clip:frac:zoom ..." : in-game guardian_look stills with him turned YAW deg from facing the camera
# (a temporary --model_yaw flag in main.gd under godot.lock, reverted before the lock is released; never committed)
source /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/ravusb2/env.sh
Y=$1; T=$2; L=$3; M=$R/scripts/main.gd
glock yshot_$T || exit 1
trap 'sed -i "4823s/ + deg_to_rad(float(_flag(\"--model_yaw\", \"0\")))$//" $M; gunlock' EXIT
hb "in-game yaw $Y stills $T"
sed -i '4823s/^\t\t\t\tg.model.rotation.y = atan2(-up.x, -up.z)$/\t\t\t\tg.model.rotation.y = atan2(-up.x, -up.z) + deg_to_rad(float(_flag("--model_yaw", "0")))/' $M
grep -c 'model_yaw' $M
for s in $L; do c=${s%%:*}; r=${s#*:}; fr=${r%%:*}; z=${r#*:}; n=${T}_${c}_z$z
  ( cd $R && gjob $n $WW/shots $G --path . --resolution 1280x720 -- --scenario=guardian_look --floor=7 --solo --ahead=-1.5 --shot=$WW/shots/$n.png --mobs=ravus --pose=hold --hold=ravus_$c --frac=$fr --gap=0 --zoom=$z --at=1.5 --model_yaw=$Y > $W/$n.out 2>&1 )
  echo "$n $(grep -cE 'SCRIPT ERROR|Parse Error' $W/jobs/$n.log) $(ls $W/shots/$n.png 2>/dev/null)"
done
sed -i '4823s/ + deg_to_rad(float(_flag("--model_yaw", "0")))$//' $M
( cd $R && git diff --stat scripts/main.gd )
