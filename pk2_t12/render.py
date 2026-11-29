# Renders src/*.txt (footnotes written as [[@key, pin || @key2 || free text]]) into text/*.txt
# and builds the bibliography from the sources actually cited.
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sources import S, part  # noqa: E402

base = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(base, 'src')
out_dir = os.path.join(base, 'text')
os.makedirs(out_dir, exist_ok=True)
for old in glob.glob(os.path.join(out_dir, '*.txt')):
    os.remove(old)

used = []
missing = set()


def render(content):
    pieces = [p.strip() for p in content.split('||')]
    out = []
    prev_url = False
    for p in pieces:
        if p.startswith('@'):
            key, _, pin = p[1:].partition(',')
            key, pin = key.strip(), pin.strip()
            if key not in S:
                missing.add(key)
                continue
            if key not in used:
                used.append(key)
            txt = part(key, pin)
            if out and prev_url:
                out[-1] += ';'
            out.append(txt)
            prev_url = S[key][2] is not None
        else:
            if out and prev_url:
                out[-1] += '.'
            out.append(p)
            prev_url = False
    return ' '.join(out)


for f in sorted(glob.glob(os.path.join(src_dir, '*.txt'))):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'\[\[(.*?)\]\]', lambda m: '[[' + render(m.group(1)) + ']]', s, flags=re.S)
    open(os.path.join(out_dir, os.path.basename(f)), 'w', encoding='utf-8').write(s)

names = {
    1: 'I. Международные договоры и иные международные акты',
    2: 'II. Документы ООН и других международных организаций',
    3: 'III. Национальное законодательство и документы государств',
    4: 'IV. Решения международных судов, трибуналов и комиссий',
    5: 'V. Материалы Международного комитета Красного Креста',
    6: 'VI. Научная литература',
    7: 'VII. Доклады неправительственных организаций и информационные материалы',
}


def is_cyr(t):
    return bool(re.match(r'[А-Яа-яЁё]', t))


lines = ['# СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ', '']
for g in range(1, 8):
    keys = [k for k in used if S[k][0] == g]
    if not keys:
        continue
    if g == 6:
        ru = sorted([k for k in keys if is_cyr(S[k][1])], key=lambda k: S[k][1].lower())
        fo = sorted([k for k in keys if not is_cyr(S[k][1])], key=lambda k: S[k][1].lower().replace("'", ''))
        keys = ru + fo
    lines += ['## ' + names[g], '']
    for k in keys:
        _, t, u = S[k]
        lines.append('~ ' + t + ('' if t.endswith('.') else '.') + (' URL: ' + u if u else ''))
    lines.append('')
open(os.path.join(out_dir, '07_bib.txt'), 'w', encoding='utf-8').write('\n'.join(lines))

print('cited sources:', len(used))
print('unknown keys:', sorted(missing))
print('registry entries never cited:', [k for k in S if k not in used])
