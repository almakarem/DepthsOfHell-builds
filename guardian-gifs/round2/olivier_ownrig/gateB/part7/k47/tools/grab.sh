# grab.sh <video> <outdir> <tag> t1 t2 ... : frames at times
FF=/c/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe
v=$1; o=$2; tg=$3; shift 3; mkdir -p $o
for t in "$@"; do $FF -v error -y -ss $t -i $v -frames:v 1 -q:v 3 $o/${tg}_$t.jpg; done
