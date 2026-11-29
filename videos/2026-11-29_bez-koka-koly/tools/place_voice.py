#!/usr/bin/env python3
"""tools/place_voice.py — cut the new voice (voice/tatyana/vo_tatyana.mp3) into phrases and put each phrase on the
original phrase start of the scene timeline (voice/words.json). A phrase longer than its slot is sped up ≤ 8 %;
whatever still does not fit pushes the following phrases later, and art/warp.js stretches the picture there only.
Writes voice/tatyana/vo_placed.wav, voice/words_placed.json and art/warp.js."""
import json, re, subprocess
SRC = 'voice/tatyana/vo_tatyana.mp3'; GAP = 0.14; MAXT = 1.08; END_OLD = 62.6
old = [w for w in json.load(open('voice/words.json')) if not w[2].startswith('Пшш')]
new = json.load(open('voice/words_new.json'))
norm = lambda s: re.sub(r'[^\wё]', '', s.lower())
o = [w for w in old if norm(w[2])]; n = [w for w in new if norm(w[2])]; assert len(o) == len(n)
seg, cur = [], []
for i, a in enumerate(o):
    cur.append(i)
    if re.search(r'[.?!…:]$|[.?!]»$', a[2]) or i == len(o) - 1: seg.append(cur); cur = []
S = []
for k, s in enumerate(seg):
    os0 = o[s[0]][0]; os1 = o[seg[k + 1][0]][0] if k + 1 < len(seg) else END_OLD - 1.7
    ns0, ne = n[s[0]][0], n[s[-1]][1]
    prev_end = n[seg[k - 1][-1]][1] if k else 0.0; next_start = n[seg[k + 1][0]][0] if k + 1 < len(seg) else ne + 0.6
    a = max(prev_end + 0.02, ns0 - 0.10); b = min(next_start - 0.02, ne + 0.16)   # cut inside the pauses
    S.append(dict(os0=os0, os1=os1, a=a, b=b, lead=ns0 - a, speech=ne - ns0, words=s))
p_prev_end = 0.0
for k, x in enumerate(S):
    slot = x['os1'] - x['os0'] - GAP
    x['tempo'] = min(MAXT, max(1.0, x['speech'] / slot))
    x['p'] = max(x['os0'], p_prev_end + GAP)            # speech onset on the page timeline
    p_prev_end = x['p'] + x['speech'] / x['tempo']
    x['shift'] = x['p'] - x['os0']
for x in S: print(f"{x['os0']:6.2f} → {x['p']:6.2f} (+{x['shift']:.2f})  tempo {x['tempo']:.3f}  {' '.join(o[i][2] for i in x['words'])[:50]}")
# picture warp: anchor every phrase start (page p ↔ scene os0); identity before the first and after the last shift settles
A = [(0.0, 0.0)] + [(round(x['p'], 3), round(x['os0'], 3)) for x in S]
last = S[-1]; tail_shift = last['shift']; DUR = round(END_OLD + tail_shift, 3); A.append((DUR, END_OLD))
open('art/warp.js', 'w').write('window.WARP=' + json.dumps(A) + ';window.WARP_DUR=' + str(DUR) + ';')
rat = [(A[i + 1][1] - A[i][1]) / (A[i + 1][0] - A[i][0]) for i in range(len(A) - 1)]
print('duration', DUR, 'picture speed min/max %.2f/%.2f' % (min(rat), max(rat)))
# words on the page timeline (for checks)
wp = []
for x in S:
    for i in x['words']: wp.append([round(x['p'] + (n[i][0] - n[x['words'][0]][0]) / x['tempo'], 3), round(x['p'] + (n[i][1] - n[x['words'][0]][0]) / x['tempo'], 3), n[i][2]])
json.dump(wp, open('voice/words_placed.json', 'w'), ensure_ascii=False)
# audio: trim each phrase, tempo, fade, delay to p - lead/tempo, mix
fc, labels = [], []
for k, x in enumerate(S):
    d = max(0.0, x['p'] - x['lead'] / x['tempo']); L = (x['b'] - x['a']) / x['tempo']
    t = f",atempo={x['tempo']:.4f}" if x['tempo'] > 1.0001 else ''
    fc.append(f"[0:a]atrim={x['a']:.3f}:{x['b']:.3f},asetpts=PTS-STARTPTS{t},afade=t=in:d=0.012,afade=t=out:st={max(0, L - 0.03):.3f}:d=0.03,adelay={int(d * 1000)}:all=1[s{k}]")
    labels.append(f"[s{k}]")
fc.append(''.join(labels) + f"amix=inputs={len(S)}:normalize=0:duration=longest,apad=whole_dur={DUR + 0.5}[out]")
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', SRC, '-filter_complex', ';'.join(fc), '-map', '[out]', '-ar', '48000', '-ac', '1', '-t', str(DUR + 0.5), 'voice/tatyana/vo_placed.wav'], check=True)
print('voice/tatyana/vo_placed.wav ok')
