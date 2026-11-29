# tools/mkcrops.py — view windows (CSS px of the 1280-wide screenshot) → art/crops.js + preview sheet
import json, sys
from PIL import Image, ImageDraw
C = json.load(open('source-media/real/crops.json'))
V = {'servings': [20, 235, 620, 105], 'jobs': [255, 105, 760, 233], 'russia': [290, 250, 700, 75],
     'dobry': [225, 215, 830, 170], 'santa': [295, 225, 700, 120], 'plastic': [80, 230, 770, 122]}
out = {}
for k, v in V.items():
    c = C[k]; x0, y0, w, h = v
    rel = lambda q: [round(q[0] - x0, 1), round(q[1] - y0, 1), round(q[2], 1), round(q[3], 1)]
    out[k] = {'view': v, 'w': w, 'h': h, 'hl': [rel(q) for q in c['hl']], 'also': [rel(q) for q in c['also'] if y0 <= q[1] <= y0 + h]}
open('art/crops.js', 'w').write('window.CROPS=' + json.dumps(out) + ';')
sheet = Image.new('RGB', (1600, 1400), 'white'); y = 0
for k, o in out.items():
    im = Image.open(f'source-media/real/{k}.png').convert('RGB'); s = 1.5; x0, y0, w, h = o['view']
    cr = im.crop((int(x0 * s), int(y0 * s), int((x0 + w) * s), int((y0 + h) * s))); d = ImageDraw.Draw(cr)
    for q in o['hl']: d.rectangle([q[0] * s, q[1] * s, (q[0] + q[2]) * s, (q[1] + q[3]) * s], outline='orange', width=3)
    for q in o['also']: d.rectangle([q[0] * s, q[1] * s, (q[0] + q[2]) * s, (q[1] + q[3]) * s], outline='blue', width=3)
    sheet.paste(cr, (0 if y < 1400 - cr.height else 0, y)); y += cr.height + 8
sheet.crop((0, 0, 1600, y)).save(sys.argv[1])
print(json.dumps(out)[:600])
