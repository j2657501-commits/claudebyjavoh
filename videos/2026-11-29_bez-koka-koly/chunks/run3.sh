#!/bin/sh
# three parallel chunks (0–21.25, 21.25–42.5, 42.5–63.73), each in its own folder; then concat + master
R=/home/user/claudebyjavoh/.claude/skills/obsion-motion/scripts; P=/home/user/claudebyjavoh/videos/2026-11-29_bez-koka-koly
run(){ (cd $1 && node $R/render.cjs index.html --fps 60 --from $2 --secs $3 --audio voice/mix.wav --no-loudnorm --out $P/chunks/c$4.tmp.mp4 > $P/chunks/log$4.txt 2>&1 && mv $P/chunks/c$4.tmp.mp4 $P/chunks/c$4.mp4); }
[ -s $P/chunks/c0.mp4 ] || run $P 0 21.25 0 &
[ -s $P/chunks/c1.mp4 ] || run /tmp/claude-0/-home-user-claudebyjavoh/8e957654-e60b-50a8-a0f0-c10dcb71c8f5/scratchpad/q1 21.25 21.25 1 &
[ -s $P/chunks/c2.mp4 ] || run /tmp/claude-0/-home-user-claudebyjavoh/8e957654-e60b-50a8-a0f0-c10dcb71c8f5/scratchpad/q2 42.5 21.23 2 &
wait
cd $P && ls chunks/c0.mp4 chunks/c1.mp4 chunks/c2.mp4 || exit 1
python3 $R/loudness.py voice/mix.wav chunks/master.wav
printf "file 'c0.mp4'\nfile 'c1.mp4'\nfile 'c2.mp4'\n" > chunks/list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i chunks/list.txt -i chunks/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -af lowpass=f=16000 -t 63.73 -movflags +faststart minus-koka-kola.mp4
echo DONE
