#!/bin/sh
# render in ~10.5 s chunks (resumable), then concat + mastered audio
cd "$(dirname "$0")/.."
R=/home/user/claudebyjavoh/.claude/skills/obsion-motion/scripts
for i in 0 1 2 3 4 5; do f=chunks/c$i.mp4; [ -s $f ] && continue
  from=$(python3 -c "print($i*10.5)"); secs=10.5; [ $i = 5 ] && secs=10.1
  node $R/render.cjs index.html --fps 60 --from $from --secs $secs --audio voice/mix.wav --no-loudnorm --out $f.tmp.mp4 && mv $f.tmp.mp4 $f
done
python3 $R/loudness.py voice/mix.wav chunks/master.wav
printf "file 'c0.mp4'\nfile 'c1.mp4'\nfile 'c2.mp4'\nfile 'c3.mp4'\nfile 'c4.mp4'\nfile 'c5.mp4'\n" > chunks/list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i chunks/list.txt -i chunks/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -af lowpass=f=16000 -t 62.6 -movflags +faststart minus-koka-kola_draft1.mp4
echo DONE
