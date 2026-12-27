/* Browser smoke test for the generated site, with no production deployment. */
const { chromium } = require("playwright-core");
const fs = require("fs");
const path = require("path");
(async () => {
 const browser = await chromium.launch({executablePath: process.env.CHROME_PATH || "/usr/bin/google-chrome",headless:true,args:["--no-sandbox"]});
 const root = "http://127.0.0.1:8765/ModelTeX/";
 const screens = process.env.SCREEN_DIR || "/tmp/modeltex-screens";
 fs.mkdirSync(screens,{recursive:true});
 const routes = [
  ["hub","",1100,750],["hub-pt","pt/",1100,750],
  ["petri","petri/",1100,750],["petri-pt","petri/pt/",1100,750],
  ["multiview","multiview/",1100,750],["flowchart","flowchart/",1100,750],
  ["uml","uml/",1100,750],["bpmn","bpmn/",1100,750],
  ["hub-mobile","",390,844],["petri-mobile","petri/pt/",390,844]
 ];
 let failed=false;
 for(const [name,route,width,height] of routes){
   const p=await browser.newPage({viewport:{width,height},deviceScaleFactor:1});
   const response=await p.goto(root+route,{waitUntil:"domcontentloaded"});
   await p.waitForFunction(()=>!!document.getElementById("modeltex-family-prefooter"),{},{timeout:15000}).catch(()=>{});
   const result=await p.evaluate(()=>({
     title:document.title, cards:document.querySelectorAll(".pkg-card").length,
     heading:!!document.querySelector("h1"), family:!!document.getElementById("modeltex-family-prefooter"),
     bar:!!document.getElementById("modeltex-bar"), width:document.documentElement.scrollWidth,
     brokenImages:Array.from(document.images).filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)
   }));
   const hub=(route===""||route==="pt/");
   const ok=!!response&&response.ok()&&result.heading&&result.family&&(hub?result.cards===110:result.bar)&&result.brokenImages.length===0;
   console.log(JSON.stringify({name,route,ok,...result}));
   if(!ok)failed=true;
   await p.screenshot({path:path.join(screens,name+".jpg"),type:"jpeg",quality:70});
   await p.close();
 }
 await browser.close();
 if(failed)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1});
