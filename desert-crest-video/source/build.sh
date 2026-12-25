#!/usr/bin/env bash
# Rebuilds the video from the photos and voice-over (about 1-2 minutes).
# Usage: ./build.sh [wide|vertical|instagram|pool] [output.mp4]
# Needs: ffmpeg, python3 with pillow and numpy, and the Inter font (path set in render.py).
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-wide}" in
  wide)     SCRIPT=render.py;          PRE="";  OUT="${2:-desert-crest-video.mp4}" ;;
  vertical) SCRIPT=render_vertical.py; PRE="v"; OUT="${2:-desert-crest-vertical.mp4}" ;;
  instagram) SCRIPT=render_instagram.py; PRE="ig"; OUT="${2:-desert-crest-instagram.mp4}" ;;
  pool)     SCRIPT=render_pool.py;     PRE="pool"; OUT="${2:-pool-ideas-reel.mp4}" ;;
  *) echo "Usage: $0 [wide|vertical|instagram|pool] [output.mp4]" >&2; exit 1 ;;
esac
mkdir -p seg
VO=vo.mp3; MUSIC=music.wav; LEN=50
if [ "$PRE" = ig ]; then
  VO=vo_ig.wav; MUSIC=music_ig.wav; LEN=32.5
  python3 music.py 32.5 15.4 11 music_ig.wav
  python3 render_instagram.py audio
  python3 render_instagram.py cover
elif [ "$PRE" = pool ]; then
  VO=vo_pool.mp3; MUSIC=music_pool.wav; LEN=36
  python3 music.py 36 5.1 12 music_pool.wav
  python3 render_pool.py cover
else
  python3 music.py
fi
pids=()
for i in 0 1 2 3; do python3 "$SCRIPT" "$i" 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
printf "file '%s'\n" seg/"$PRE"0?.mp4 > segments.txt
ffmpeg -v error -y -i "$VO" -af "aresample=48000,aformat=channel_layouts=stereo,apad" -t "$LEN" vo.wav
ffmpeg -v error -y -f concat -i segments.txt -i vo.wav -i "$MUSIC" -filter_complex \
"[1:a]asplit[v][k];[2:a]aresample=48000,volume=0.30[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=500[d];[v][d]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t "$LEN" -movflags +faststart "$OUT"
echo "Wrote $OUT"
