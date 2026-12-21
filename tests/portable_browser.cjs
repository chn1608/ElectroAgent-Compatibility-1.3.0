const {chromium}=require(process.env.EA_PLAYWRIGHT || "playwright");
const assert=require("node:assert/strict");
(async()=>{
 const browser=await chromium.launch({headless:true,...(process.env.EA_EDGE?{executablePath:process.env.EA_EDGE}:{})});
 try{
  for(const width of [1440,1024,390]){
   const page=await browser.newPage({viewport:{width,height:900}});
   const errors=[];
   page.on("pageerror",e=>errors.push(e.message));
   await page.goto(process.env.EA_URL || "http://127.0.0.1:8765");
   await page.waitForFunction(()=>document.querySelector("#app-version")?.textContent.includes("1.3.0"));
   await page.locator("#prompt").fill("10V 加在 5kΩ 上，按欧姆定律电流是多少？");
   await page.locator("#submit-task").click();
   await page.waitForFunction(()=>document.querySelector("#task-pane")?.textContent.includes("0.002"),null,{timeout:20000});
   if(width===1440){
    await page.waitForFunction(()=>document.querySelector("#out-sensor").options.length>3,null,{timeout:25000});
    await page.locator("#prompt").fill("把当前画布电阻改成 20kΩ");
    await page.locator("#submit-task").click();
    await page.waitForFunction(()=>document.querySelector("#circuit-status")?.textContent.includes("79.577"),null,{timeout:20000});
   }
   if(process.env.EA_EVIDENCE){
    require("node:fs").mkdirSync(process.env.EA_EVIDENCE,{recursive:true});
    await page.screenshot({path:require("node:path").join(process.env.EA_EVIDENCE,"workbench-"+width+".png"),fullPage:true});
   }
   await page.locator('[data-page="settings"]').click();
   await page.locator("#key-state").waitFor();
   const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth+2);
   assert.equal(overflow,false,"horizontal overflow at "+width);
   assert.deepEqual(errors,[]);
   console.log(JSON.stringify({width,task:"complete",settings:"visible",overflow}));
   await page.close();
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1});
