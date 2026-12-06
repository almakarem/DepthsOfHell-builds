# take.sh: the in-game take (recipe of clipsB_i6/README + o/take.sh): guardian_fight, zoom 8, full volume, chop, hit, death, 2.5 s dead, rise
W=C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/lz_show
cd /c/Users/TheAMSA/Documents/Projects/DoH_rigs_b
rm -f $W/take/*.png $W/take/*.wav
exec /c/Godot/Godot_v4.7.2-stable_win64_console.exe --path . --write-movie $W/take/f.png --fixed-fps 60 --resolution 1280x720 -- --scenario=guardian_fight --mob=lazarus --zoom=8 --full_volume --circle=1.5 --moves=lazarus_chop,hit --after=11 --shot=$W/take/shot.png
