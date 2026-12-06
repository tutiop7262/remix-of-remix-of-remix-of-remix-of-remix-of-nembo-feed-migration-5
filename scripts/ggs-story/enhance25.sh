#!/usr/bin/env bash
set -euo pipefail
# Supply the original uploaded nail-art video as the first argument.
root="$(cd "$(dirname "$0")/../.." && pwd)"
out="$root/public/ggs-story/ggs-story-25-original.mp4"
ffmpeg -y -i "$1" -vf 'hqdn3d=1.2:1.0:2.0:1.5,scale=1080:1920:flags=lanczos,unsharp=5:5:0.45:3:3:0' -c:v libx264 -threads 2 -preset medium -crf 17 -pix_fmt yuv420p -c:a copy -movflags +faststart "$out"
ffmpeg -y -ss 10 -i "$out" -frames:v 1 "$root/public/ggs-story/ggs-story-25-original-poster.jpg"