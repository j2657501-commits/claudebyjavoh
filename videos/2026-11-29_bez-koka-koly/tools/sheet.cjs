// tools/sheet.cjs <out.jpg> t1 t2 ... — grab frames via __seek and tile them (scale 0.25)
const {chromium}=require('playwright');const path=require('path');const {execSync}=require('child_process');const fs=require('fs');
(async()=>{const out=process.argv[2],ts=process.argv.slice(3).map(Number);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')errs.push(m.text())});
await p.goto('file://'+path.resolve(__dirname,'..','index.html')+'?render=1');await p.evaluate(async()=>{await window.__ready});
const dir=fs.mkdtempSync('/tmp/claude-0/sheet-');const files=[];
for(const t of ts){await p.evaluate(t=>__seek(t),t);const f=path.join(dir,`f${String(files.length).padStart(3,'0')}.png`);await p.screenshot({path:f});files.push(f)}
await b.close();if(errs.length)console.log('ERRORS',errs.slice(0,8));
const cols=4;execSync(`ffmpeg -loglevel error -y -i ${dir}/f%03d.png -vf "scale=480:-1,drawtext=text='%{n}':x=8:y=8:fontsize=20:fontcolor=white:box=1:boxcolor=black,tile=${cols}x${Math.ceil(files.length/cols)}" -frames:v 1 ${out}`);
console.log('ok',ts.join(' '))})();
