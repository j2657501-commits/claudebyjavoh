// tools/shots.cjs — screenshots of public source pages + marker rectangles for the key phrases.
// Usage: node tools/shots.cjs [name]   → source-media/real/<name>.png, source-media/real/crops.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, '..', 'source-media', 'real');
const S = [
  { name: 'servings', url: 'https://investors.coca-colacompany.com/about', hl: ['serves 2.2 billion drinks per day'], also: ['more than 200 countries and territories'] },
  { name: 'jobs', url: 'https://www.coca-cola.com/us/en/about-us/faq/how-many-bottling-partners-and-employees-are-part-of-coca-cola-s', hl: ['700,000'], also: [] },
  { name: 'russia', url: 'https://www.coca-colacompany.com/media-center/coca-cola-company-suspends-business-russia', hl: ['suspending its business in Russia'], also: ['Suspends its Business in Russia'] },
  { name: 'dobry', url: 'https://meduza.io/news/2022/08/26/coca-cola-v-rossii-budet-prodavatsya-pod-brendom-dobryy-kola', hl: ['«Добрый кола»', 'Добрый кола'], also: [] },
  { name: 'santa', url: 'https://www.coca-colacompany.com/about-us/history/haddon-sundblom-and-the-coca-cola-santas', hl: ['Santa appeared in a red coat before Sundblom painted him'], also: [] },
  { name: 'plastic', url: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11042729/', hl: ['11%'], also: ['The Coca-Cola Company'] },
];
(async () => {
  const only = process.argv[2]; const b = await chromium.launch();
  const crops = fs.existsSync(path.join(OUT, 'crops.json')) ? JSON.parse(fs.readFileSync(path.join(OUT, 'crops.json'))) : {};
  for (const s of S) {
    if (only && s.name !== only) continue;
    const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1.5, locale: 'en-US' });
    try {
      await p.goto(s.url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await p.waitForTimeout(4500);
      for (const t of ['Accept All Cookies', 'Accept all', 'Accept All', 'Accept', 'I agree', 'Принять', 'OK', 'Got it']) {
        const btn = p.getByRole('button', { name: t, exact: true }); if (await btn.count().catch(() => 0)) { await btn.first().click({ timeout: 2000 }).catch(() => 0); await p.waitForTimeout(600); }
      }
      // remove fixed/sticky overlays so they do not cover the text
      await p.evaluate(() => { for (const e of document.querySelectorAll('*')) { const cs = getComputedStyle(e); if ((cs.position === 'fixed' || cs.position === 'sticky') && e.tagName !== 'HTML' && e.tagName !== 'BODY') e.remove(); } });
      const r = await p.evaluate(({ hl, also }) => {
        const find = (needle, nth) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n, k = 0;
          while ((n = w.nextNode())) { const i = n.data.indexOf(needle); if (i < 0) continue; const el = n.parentElement; const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || !el.offsetParent && cs.position !== 'fixed') continue;
            const rg = document.createRange(); rg.setStart(n, i); rg.setEnd(n, i + needle.length); const rc = [...rg.getClientRects()].filter(q => q.width > 2); if (!rc.length) continue; if (k++ < nth) continue; return rc.map(q => [q.left + scrollX, q.top + scrollY, q.width, q.height]); } return null };
        let H = null; for (const n of hl) { H = find(n, 0); if (H) break; }
        const A = also.map(n => find(n, 0)).filter(Boolean).flat();
        return { H, A, text: document.title };
      }, s);
      if (!r.H) { console.log(s.name, 'PHRASE NOT FOUND', r.text); await p.screenshot({ path: path.join(OUT, s.name + '_full.png') }); await p.close(); continue; }
      const all = [...r.H, ...r.A]; const cy = r.H[0][1] + r.H[0][3] / 2;
      const top = Math.max(0, cy - 300), h = 600;
      // keep "also" rects only if they fall inside the crop
      await p.evaluate(y => window.scrollTo(0, y), top); await p.waitForTimeout(500);
      const clip = { x: 0, y: top, width: 1280, height: h };
      await p.screenshot({ path: path.join(OUT, s.name + '.png'), clip, fullPage: true });
      const rel = q => [q[0], q[1] - top, q[2], q[3]];
      crops[s.name] = { w: 1280, h, hl: r.H.map(rel), also: r.A.map(rel).filter(q => q[1] > 0 && q[1] < h), url: s.url, title: r.text };
      console.log(s.name, 'ok', JSON.stringify(crops[s.name].hl), r.text);
    } catch (e) { console.log(s.name, 'ERR', String(e).slice(0, 200)); }
    await p.close();
  }
  fs.writeFileSync(path.join(OUT, 'crops.json'), JSON.stringify(crops, null, 1)); await b.close();
})();
