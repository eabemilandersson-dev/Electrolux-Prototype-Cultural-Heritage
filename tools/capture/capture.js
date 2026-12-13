const { chromium } = require('playwright');
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const URL0=process.argv[2], OUT=process.argv[3], NAME=process.argv[4]||'index.html', MOB=process.argv[5]=='mobile';
const ORIGIN='https://www.electrolux.se';
const extFor=(ct,u)=>{ct=(ct||'').split(';')[0];const m={'image/avif':'.avif','image/webp':'.webp','image/jpeg':'.jpg','image/png':'.png','image/svg+xml':'.svg','image/gif':'.gif','text/css':'.css','font/woff2':'.woff2','font/woff':'.woff','application/font-woff':'.woff','image/x-icon':'.ico','video/mp4':'.mp4'};if(m[ct])return m[ct];const e=path.extname(new URL(u).pathname);return e||'.bin';};
(async()=>{
 const b=await chromium.launch();
 const c=await b.newContext(MOB?{...require('playwright').devices['iPhone 13'],deviceScaleFactor:2,locale:'sv-SE',timezoneId:'Europe/Stockholm'}:{locale:'sv-SE',timezoneId:'Europe/Stockholm',viewport:{width:1440,height:900},userAgent:'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'});
 const p=await c.newPage();
 await p.goto(URL0,{waitUntil:'networkidle',timeout:90000});
 const H=await p.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<H+2000;y+=400){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(250);}
 await p.waitForLoadState('networkidle').catch(()=>{}); await p.waitForTimeout(3000);
 await p.evaluate(()=>window.scrollTo(0,0)); await p.waitForTimeout(1500);
 // freeze DOM
 const found=await p.evaluate(()=>{
  const abs=u=>{try{return new URL(u,location.href).href}catch(e){return null}};
  document.querySelectorAll('script,link[rel=preload],link[rel=modulepreload],link[rel=prefetch],link[rel=preconnect],link[rel=dns-prefetch],iframe').forEach(e=>e.remove());
  const urls=new Set();
  const add=u=>{const a=abs(u); if(a&&/^https:\/\/(www\.)?electrolux\.se\//.test(a)) urls.add(a); return a;};
  document.querySelectorAll('[src],[poster]').forEach(e=>{for(const at of ['src','poster']){const v=e.getAttribute(at); if(v&&!v.startsWith('data:')){const a=add(v); if(a) e.setAttribute(at,a);}}});
  document.querySelectorAll('[srcset]').forEach(e=>{const v=e.getAttribute('srcset'); const parts=v.split(/,\s+(?=\S)/).map(s=>{const [u,...d]=s.trim().split(/\s+/); const a=add(u)||u; return [a,...d].join(' ');}); e.setAttribute('srcset',parts.join(', '));});
  document.querySelectorAll('link[href]').forEach(e=>{const a=add(e.getAttribute('href')); if(a) e.setAttribute('href',a);});
  document.querySelectorAll('a[href]').forEach(e=>{const v=e.getAttribute('href'); if(v.startsWith('/')) e.setAttribute('href',abs(v));});
  document.querySelectorAll('form[action]').forEach(e=>e.setAttribute('action',abs(e.getAttribute('action'))));
  const re=/url\(\s*['"]?([^'")]+)['"]?\s*\)/g;
  document.querySelectorAll('[style]').forEach(e=>{const s=e.getAttribute('style'); let m; while((m=re.exec(s))) if(!m[1].startsWith('data:')) add(m[1]);});
  const styles=[...document.querySelectorAll('style')].map(s=>s.textContent);
  styles.forEach(s=>{let m; while((m=re.exec(s))) if(!m[1].startsWith('data:')) add(m[1]);});
  return {urls:[...urls]};
 });
 // fetch helper
 const fetchIn=async u=>p.evaluate(async u=>{const r=await fetch(u,{credentials:'include'}); const buf=new Uint8Array(await r.arrayBuffer()); let s=''; for(let i=0;i<buf.length;i+=32768) s+=String.fromCharCode.apply(null,buf.subarray(i,i+32768)); return {ok:r.ok,status:r.status,ct:r.headers.get('content-type'),b64:btoa(s)};},u);
 const map={}; const queue=[...found.urls]; const failed=[]; const cssFiles={};
 fs.mkdirSync(path.join(OUT,'assets'),{recursive:true});
 while(queue.length){
  const u=queue.shift(); if(map[u]||failed.includes(u)) continue;
  let r; try{ r=await fetchIn(u);}catch(e){r={ok:false,status:e.message}}
  if(!r.ok){failed.push(u+' '+r.status); map[u]=null; continue;}
  const ext=extFor(r.ct,u); const sub=ext=='.css'?'css':(['.woff','.woff2','.ttf'].includes(ext)?'fonts':'img');
  let base=path.basename(new URL(u).pathname).replace(/\.[a-z0-9]+$/i,'').replace(/[^a-zA-Z0-9_-]/g,'_').slice(0,60)||'file';
  const h=crypto.createHash('sha1').update(u).digest('hex').slice(0,8);
  const rel=`assets/${sub}/${base}-${h}${ext}`; map[u]=rel;
  fs.mkdirSync(path.join(OUT,'assets',sub),{recursive:true});
  const buf=Buffer.from(r.b64,'base64');
  if(ext=='.css'){ cssFiles[rel]={u,text:buf.toString('utf8')}; const re=/url\(\s*['"]?([^'")]+)['"]?\s*\)/g; let m; while((m=re.exec(cssFiles[rel].text))){ if(m[1].startsWith('data:')||m[1].startsWith('#'))continue; const a=new URL(m[1],u).href; if(/electrolux\.se/.test(a)) queue.push(a);} const im=/@import\s+['"]([^'"]+)['"]/g; while((m=im.exec(cssFiles[rel].text))) queue.push(new URL(m[1],u).href); }
  else fs.writeFileSync(path.join(OUT,rel),buf);
 }
 // write css with rewritten urls (relative to assets/css/)
 for(const [rel,{u,text}] of Object.entries(cssFiles)){
  const t=text.replace(/url\(\s*(['"]?)([^'")]+)\1\s*\)/g,(all,q,v)=>{ if(v.startsWith('data:')||v.startsWith('#')) return all; const a=new URL(v,u).href; const l=map[a]; return l?`url("${path.relative('assets/css',l)}")`:`url("${a}")`;})
   .replace(/@import\s+['"]([^'"]+)['"]/g,(all,v)=>{const a=new URL(v,u).href; return map[a]?`@import "${path.relative('assets/css',map[a])}"`:all;});
  fs.writeFileSync(path.join(OUT,rel),t);
 }
 // rewrite DOM
 await p.evaluate(map=>{
  const L=u=>map[u]||u;
  document.querySelectorAll('[src],[poster]').forEach(e=>{for(const at of ['src','poster']){const v=e.getAttribute(at); if(v&&map[v]) e.setAttribute(at,map[v]);}});
  document.querySelectorAll('[srcset]').forEach(e=>{e.setAttribute('srcset',e.getAttribute('srcset').split(/,\s+(?=\S)/).map(s=>{const [u,...d]=s.trim().split(/\s+/); return [L(u),...d].join(' ');}).join(', '));});
  document.querySelectorAll('link[href]').forEach(e=>{const v=e.getAttribute('href'); if(map[v]) e.setAttribute('href',map[v]);});
  const fix=s=>s.replace(/url\(\s*(['"]?)([^'")]+)\1\s*\)/g,(all,q,v)=>{try{const a=new URL(v,location.href).href; return map[a]?`url("${map[a]}")`:all;}catch(e){return all}});
  document.querySelectorAll('[style]').forEach(e=>e.setAttribute('style',fix(e.getAttribute('style'))));
  document.querySelectorAll('style').forEach(s=>s.textContent=fix(s.textContent));
 },map);
 let html='<!DOCTYPE html>\n'+await p.evaluate(()=>document.documentElement.outerHTML);
 fs.writeFileSync(path.join(OUT,NAME),html);
 fs.writeFileSync(path.join(OUT,'assets','url-map-'+NAME+'.json'),JSON.stringify(map,null,1));
 await p.screenshot({path:'/tmp/scr/live-full.png',fullPage:true});
 console.log('assets',Object.keys(map).length,'failed',failed.length); failed.forEach(f=>console.log(' FAIL',f.slice(0,160)));
 await b.close();
})();
