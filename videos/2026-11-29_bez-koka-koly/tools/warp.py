#!/usr/bin/env python3
"""tools/warp.py NEW_AUDIO [--offset S] — align plan/voiceover.md to a new voice file (ElevenLabs forced alignment),
match words to the original timeline voice/words.json and write art/warp.js: piecewise-linear map new time → old time.
The page seeks old time = warp(new time), so every animation, caption and SFX lands on the new voice."""
import json, re, subprocess, sys
src = sys.argv[1]; off = float(sys.argv[sys.argv.index('--offset') + 1]) if '--offset' in sys.argv else 0.0
text = open('plan/voiceover.md', encoding='utf-8').read().split('\n', 2)[2].strip()
text_nopsh = re.sub(r'^Пшш…\s*', '', text)
out = subprocess.run(['curl', '-s', '-X', 'POST', 'https://api.elevenlabs.io/v1/forced-alignment', '-H', 'xi-api-key: dummy',
                      '-F', f'file=@{src}', '--form-string', f'text={text_nopsh}'], capture_output=True, text=True).stdout
d = json.loads(out); new = [[w['start'] + off, w['end'] + off, w['text'].strip()] for w in d['words'] if w['text'].strip()]
json.dump(new, open('voice/words_new.json', 'w'), ensure_ascii=False)
old = [w for w in json.load(open('voice/words.json')) if not w[2].startswith('Пшш')]
norm = lambda s: re.sub(r'[^\wё]', '', s.lower())
o = [w for w in old if norm(w[2])]; n = [w for w in new if norm(w[2])]
print('words old/new:', len(o), len(n))
# sequential match (texts are identical; tolerate small tokenisation differences with a lookahead)
pairs, j, prev = [], 0, '.'
for w in o:
    for k in range(j, min(j + 4, len(n))):
        if norm(n[k][2]) == norm(w[2]):
            if re.search(r'[.,?!:;…»—-]$', prev): pairs.append((n[k][0], w[0]))  # anchor phrase starts only
            j = k + 1; break
    prev = w[2]
print('matched', len(pairs))
# anchors: every word start, but keep the map monotonic and smooth (min 0.25 s between anchors)
A = [(0.0, 0.0)]
for nt, ot in pairs:
    if nt - A[-1][0] >= 0.6 and ot - A[-1][1] >= 0.3: A.append((round(nt, 3), round(ot, 3)))
last_new = new[-1][1]; last_old = old[-1][1]
A.append((round(last_new + 0.1, 3), round(last_old + 0.1, 3)))
tail = 62.6 - (last_old + 0.1)  # keep the same tail after the last word as the original cut
dur = round(last_new + 0.1 + tail, 3); A.append((dur, 62.6))
open('art/warp.js', 'w').write('window.WARP=' + json.dumps(A) + ';window.WARP_DUR=' + str(dur) + ';')
rat = [(A[i + 1][1] - A[i][1]) / (A[i + 1][0] - A[i][0]) for i in range(len(A) - 1)]
print('anchors', len(A), 'duration', dur, 'speed ratio min/max %.2f/%.2f' % (min(rat), max(rat)))
