const {chromium}=require('/Users/whyiyhw/code/github/rig-zero/node_modules/playwright');
const ROOT='/Users/whyiyhw/code/github/whyiyhw/c9-booth-arcade';
const GAME='file://'+ROOT+'/prototypes/bugbash-v6/index.html';
const OUT=ROOT+'/video/raw';

(async()=>{
const b=await chromium.launch({channel:'chrome',headless:true,args:['--no-proxy-server','--allow-file-access-from-files']});

// TAKE 1: attract / idle, desktop
{
 const ctx=await b.newContext({viewport:{width:1280,height:720},recordVideo:{dir:OUT,size:{width:1280,height:720}}});
 const p=await ctx.newPage();
 await p.goto(GAME,{waitUntil:'load'});
 await p.waitForTimeout(800);
 await p.waitForTimeout(6500);       // attract loop cycles
 await ctx.close();
}
// TAKE 2: full round, HARD, human-ish swatting
{
 const ctx=await b.newContext({viewport:{width:1280,height:720},recordVideo:{dir:OUT,size:{width:1280,height:720}}});
 const p=await ctx.newPage();
 await p.goto(GAME,{waitUntil:'load'});
 await p.waitForTimeout(700);
 const box=await p.evaluate(()=>{const bs=[...document.querySelectorAll('#levels button')];const el=bs[1];const r=el.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}});
 await p.mouse.click(box.x,box.y);
 const t0=Date.now(); let n=0;
 while(Date.now()-t0<31000){
   const pr=await p.evaluate(()=>window.__probe());
   if(pr.state!=='play')break;
   const list=pr.bugs;
   if(list.length){
     const g=list[n%list.length];
     const jx=(Math.random()-.5)*26, jy=(Math.random()-.5)*26;
     await p.mouse.move(g.x+jx,g.y+jy,{steps:4});
     await p.mouse.click(g.x+jx,g.y+jy);
     n++;
   }
   await p.waitForTimeout(215+Math.random()*130);
 }
 await p.waitForTimeout(3200);        // result card + the extra bug
 await ctx.close();
}
// TAKE 3: phone portrait
{
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,
   recordVideo:{dir:OUT,size:{width:390,height:844}}});
 const p=await ctx.newPage();
 await p.goto(GAME,{waitUntil:'load'});
 await p.waitForTimeout(3000);
 await p.touchscreen.tap(195,600);
 const t0=Date.now();
 while(Date.now()-t0<12000){
   const pr=await p.evaluate(()=>window.__probe());
   if(pr.state!=='play')break;
   if(pr.bugs.length){const g=pr.bugs[0];await p.touchscreen.tap(g.x,g.y)}
   await p.waitForTimeout(300);
 }
 await ctx.close();
}
await b.close();
})();
