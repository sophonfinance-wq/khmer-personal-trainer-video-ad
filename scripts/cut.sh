#!/usr/bin/env bash
# Cuts and grades every shot into build/. Needs originals/footage.mp4 (not in git).
set -e
cd "$(dirname "$0")/.."; mkdir -p build
V="originals/footage.mp4"
LOOK="eq=contrast=1.16:brightness=0.0:saturation=1.04:gamma=1.06,colorbalance=rs=-0.02:bs=0.05:rm=0.04:gm=-0.03:rh=0.04:gh=-0.01:bh=-0.03,unsharp=5:5:0.6,vignette=PI/5.5"
# name start dur speed z0 z1 cx cy   (speed<1 = slow-mo, z = zoom at start/end)
s(){ n=$1; a=$2; d=$3; sp=$4; z0=$5; z1=$6; cx=$7; cy=$8
 out=$(python3 -c "print(round($d/$sp*30))")
 if python3 -c "exit(0 if $sp<1 else 1)"; then sl="minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,"; else sl=""; fi
 ffmpeg -v error -y -ss $a -t $(python3 -c "print($d+0.15)") -i "$V" -an -vf "${sl}setpts=(PTS-STARTPTS)/$sp,fps=30,scale=1620:2880:flags=lanczos,zoompan=z='$z0+($z1-$z0)*on/$out':x='(iw-iw/zoom)*$cx':y='(ih-ih/zoom)*$cy':d=1:s=1080x1920:fps=30,$LOOK,setsar=1,format=yuv420p" -frames:v $out -c:v libx264 -preset veryfast -crf 14 build/$n.mp4; }
s 1a 13.20 0.60 0.4 1.0 1.10 .4 .35 &
s 1b 13.80 0.50 1.0 1.14 1.02 .4 .35 &
s 3a 4.55 1.00 1.0 1.18 1.30 .5 .6 &
s 3b 11.45 1.00 1.0 1.0 1.08 .5 .5 &
wait
s 4 5.95 1.00 0.5 1.40 1.52 .42 .30 &
s 5a 3.00 0.7667 1.0 1.0 1.06 .5 .5 &
s 5b 1.25 0.7333 1.0 1.12 1.18 .5 .55 &
s 5c 14.95 0.60 0.6 1.05 1.18 .5 .6 &
wait
s 7a 5.95 1.50 1.0 1.0 1.05 .5 .5 &
s 7b 14.90 1.40 0.7 1.05 1.12 .5 .5 &
wait
# The two Higgsfield shots
AI="scale=1080:1920:flags=lanczos,eq=gamma=1.13:contrast=1.04:saturation=1.05,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.3"
ffmpeg -v error -y -i media/clip-look.mp4 -an -vf "setpts='if(lt(T,1.6),PTS/2.2,(PTS-STARTPTS)/1.06-(1.6/1.06-1.6/2.2)/TB)',fps=30,$AI" -frames:v 90 -c:v libx264 -preset veryfast -crf 14 build/2.mp4 &
ffmpeg -v error -y -i media/clip-smile.mp4 -an -vf "setpts=PTS/1.33,fps=30,$AI" -frames:v 90 -c:v libx264 -preset veryfast -crf 14 build/6.mp4 &
wait
