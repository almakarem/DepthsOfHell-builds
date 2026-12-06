# assemble.sh: in-game take (with sound, label for the first 4 s) + labelled turntable -> lazarus_final.mp4 and _small
W=C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/lz_show
FF=C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/bin/ffmpeg.exe
O=C:/Users/TheAMSA/Documents/Projects/LIVE_lazarus
set -e
$FF -v error -y -framerate 60 -i $W/take/f%08d.png -i $W/take/f.wav -loop 1 -i $W/ingame_label.png   -filter_complex "[0:v][2:v]overlay=0:0:enable='lt(t,4)':shortest=1,format=yuv420p[v]" -map "[v]" -map 1:a   -c:v libx264 -crf 18 -c:a aac -b:a 160k -ar 48000 -ac 2 -shortest $W/take_part.mp4
$FF -v error -y -i $W/take_part.mp4 -i $W/tt_part.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]"   -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $O/lazarus_final.mp4
$FF -v error -y -i $O/lazarus_final.mp4 -c:v libx264 -preset slow -b:v 1700k -maxrate 2200k -bufsize 4000k -pix_fmt yuv420p -c:a aac -b:a 64k -movflags +faststart $O/lazarus_final_small.mp4
echo ASSEMBLED
