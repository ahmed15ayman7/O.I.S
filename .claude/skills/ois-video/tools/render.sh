#!/bin/bash
# usage (from the work dir): bash <skill>/tools/render.sh <project> <output name> [parts=4]
# renders frames in parallel parts, mixes voice + UI sounds + music, muxes <repo>/video/<name>.mp4 (or $OUT/<name>.mp4)
set -e
P=$1; NAME=$2; N=${3:-4}; HERE=$(cd "$(dirname "$0")" && pwd); OUT=${OUT:-$HERE/../../../../video}
python3 -m http.server 8765 --bind 127.0.0.1 >/dev/null 2>&1 &
SRV=$!; trap "kill $SRV" EXIT
until curl -s -o /dev/null 127.0.0.1:8765; do :; done
PIDS=""
for ((k=0; k<N; k++)); do PART=$k/$N node driver.js "$P" video 30 > "$P/render_$k.log" 2>&1 & PIDS="$PIDS $!"; done
for p in $PIDS; do wait $p || { echo "render part failed: see $P/render_*.log"; exit 1; }; done
if [ "$N" = 1 ]; then cp "$P/out/video_noaudio.mp4" "$P/out/joined.mp4"; else
  for ((k=0; k<N; k++)); do echo "file 'video_noaudio_$k.mp4'"; done > "$P/out/parts.txt"
  ffmpeg -y -v error -f concat -safe 0 -i "$P/out/parts.txt" -c copy "$P/out/joined.mp4"; fi
python3 "$HERE/audio.py" "$P"
mkdir -p "$OUT"
ffmpeg -y -v error -i "$P/out/joined.mp4" -i "$P/out/mix.wav" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/$NAME.mp4"
grep -h "PAGE ERRORS" -A8 "$P"/render_*.log || true
echo "OK $OUT/$NAME.mp4"
