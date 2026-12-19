// Renders the three stills the film cuts to (end card, corner title, offline card).
// Needs Playwright; PLAYWRIGHT_MODULE may point at an install outside this repo.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const OUT='/tmp/v4cards';
const fs=require('fs');
fs.mkdirSync(OUT,{recursive:true});

const PAPER='#f2efe5', INK='#181916', RED='#ff4916';
const MONO='ui-monospace,Menlo,Consolas,monospace';

const page=(html, transparent=false)=>`<!doctype html><html><head><meta charset="utf-8">
<style>
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:1920px;height:1080px;background:${transparent?'transparent':PAPER};overflow:hidden;
      font-family:${MONO};color:${INK}}
</style></head><body>${html}</body></html>`;

// 1. end card (paper)
const endHtml=page(`
<div style="position:absolute;left:110px;top:250px">
  <div style="font-size:32px;letter-spacing:.2em;color:#6f6a5e">CLOUD9 &nbsp;&times;&nbsp; JETBRAINS &nbsp;&middot;&nbsp; CATEGORY 3</div>
  <div style="font-weight:700;font-size:200px;line-height:.86;letter-spacing:-.03em;margin-top:34px;font-family:'Helvetica Neue',Arial,sans-serif">BUG<br>BASH</div>
  <div style="display:inline-block;background:${RED};padding:12px 26px;margin-top:30px;font-weight:700;font-size:38px;letter-spacing:.12em">FIX ONE. GET TWO.</div>
  <div style="margin-top:62px;font-size:38px;line-height:1.5">github.com/whyiyhw/c9-booth-arcade</div>
  <div style="margin-top:10px;font-size:38px;line-height:1.5;color:#6f6a5e">whyiyhw.github.io/c9-booth-arcade</div>
  <div style="margin-top:34px;font-size:30px;letter-spacing:.04em;color:#6f6a5e">MIT &middot; one HTML file &middot; zero dependencies &middot; runs offline</div>
</div>`);

// 2. corner title overlay for shot 1 (transparent)
const titleHtml=`<!doctype html><html><head><meta charset="utf-8"><style>
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:1920px;height:1080px;background:transparent;overflow:hidden;
      font-family:${MONO};color:${INK}}
 .bar{position:absolute;left:0;top:0;padding:26px 34px;background:${PAPER}}
 .t1{font-weight:700;font-size:46px;letter-spacing:.02em}
 .t2{font-size:23px;letter-spacing:.24em;color:#6f6a5e;margin-top:10px}
 .red{width:132px;height:9px;background:${RED};margin-top:14px}
</style></head><body>
<div class="bar">
  <div class="t1">BUG BASH — FIX ONE. GET TWO.</div>
  <div class="t2">CLOUD9 &times; JETBRAINS &middot; CATEGORY 3</div>
  <div class="red"></div>
</div></body></html>`;

// 3. offline proof card (shot 7 placeholder — no fake screen recording)
const offlineHtml=page(`
<div style="position:absolute;left:110px;top:220px">
  <div style="font-size:32px;letter-spacing:.2em;color:#6f6a5e">CLOUD9 &nbsp;&times;&nbsp; JETBRAINS &nbsp;&middot;&nbsp; CATEGORY 3</div>
  <div style="font-weight:700;font-size:152px;line-height:.94;letter-spacing:-.03em;margin-top:44px;font-family:'Helvetica Neue',Arial,sans-serif">ONE FILE.<br>NO INSTALL.</div>
  <div style="display:inline-block;background:${RED};padding:14px 30px;margin-top:52px;font-weight:700;font-size:42px;letter-spacing:.06em">file:// &nbsp;&mdash;&nbsp; zero network</div>
  <div style="margin-top:56px;font-size:34px;line-height:1.6;color:#6f6a5e">no build step &middot; no dependencies &middot; no server &middot; works with the Wi-Fi dead</div>
</div>`);

(async()=>{
  const b=await chromium.launch({channel:'chrome',headless:true,args:['--no-proxy-server']});
  const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1});
  for (const [name,html,transparent] of [
      ['card-end',endHtml,false],
      ['title-tag',titleHtml,true],
      ['card-offline',offlineHtml,false]]) {
    const p=await ctx.newPage();
    await p.setContent(html,{waitUntil:'load'});
    await p.evaluate(()=>document.fonts.ready);
    await p.waitForTimeout(250);
    await p.screenshot({path:`${OUT}/${name}.png`, omitBackground:transparent, type:'png'});
    await p.close();
    console.log('rendered', name);
  }
  await b.close();
})();
