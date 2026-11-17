// Smoke test for the optional academy shell: sidebar, starting choice, badges, filters, project block, module hook.
// Run with PLAYWRIGHT_MODULE pointing to an existing Playwright install, or npm's playwright.
'use strict';
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const starter=path.resolve(__dirname,'../assets/starter');
const course=JSON.parse(fs.readFileSync(path.join(starter,'course.json')));
Object.assign(course,{eyebrow:'PHP · TEST',startChoice:true,badges:true,sidebar:true,
 project:{question:'Réussir le contrôle ?',text:'Fil rouge.',href:'https://example.org/p',linkLabel:'Voir'}});
course.modules.forEach((m,i)=>Object.assign(m,{duration:'15 min',group:i===0?'Bases':'Suite',hook:'Accroche '+(i+1)}));
const server=http.createServer((req,res)=>{
 if(req.url==='/course.json'){res.setHeader('Content-Type','application/json');return res.end(JSON.stringify(course));}
 const file=path.join(starter,req.url==='/'?'index.html':req.url.split('?')[0]);
 if(!file.startsWith(starter+path.sep)||!fs.existsSync(file)){res.writeHead(404);return res.end();}
 res.setHeader('Content-Type',file.endsWith('.js')?'text/javascript':file.endsWith('.css')?'text/css':'text/html');res.end(fs.readFileSync(file));
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const origin='http://127.0.0.1:'+server.address().port;
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});const errors=[];
 try{
  const context=await browser.newContext({viewport:{width:1280,height:900}});const page=await context.newPage();page.setDefaultTimeout(8000);page.on('pageerror',e=>errors.push(e.message));
  await page.goto(origin);await page.waitForSelector('.module-card');
  assert.equal(await page.locator('#course-eyebrow').innerText(),'PHP · TEST');
  assert.equal(await page.locator('#sidebar').isVisible(),true);
  assert.equal(await page.locator('#sidebar li').count(),course.modules.length);
  assert.match(await page.locator('.module-card').first().innerText(),/15 min/);
  console.log('start choice');
  await page.locator('[data-start="basics"]').click();
  assert.equal(await page.locator('[data-start="basics"]').getAttribute('aria-pressed'),'true');
  await page.reload();await page.waitForSelector('.module-card');
  assert.equal(await page.locator('[data-start="basics"]').getAttribute('aria-pressed'),'true');
  console.log('badges and filters');
  assert.equal(await page.locator('#badges .badge.earned').count(),0);
  assert.equal(await page.locator('#filters [data-filter]').count(),3);
  await page.locator('[data-filter="Suite"]').click();
  assert.equal(await page.locator('#module-list .module-card:visible').count(),course.modules.length-1);
  await page.locator('[data-filter=""]').click();
  assert.equal(await page.locator('#module-list .module-card:visible').count(),course.modules.length);
  assert.match(await page.locator('#project-block').innerText(),/Réussir le contrôle/);
  assert.equal(await page.locator('#project-block a').getAttribute('href'),'https://example.org/p');
  console.log('module hook and sidebar state');
  await page.goto(origin+'/#module/'+course.modules[0].id+'/cours');await page.waitForSelector('#lesson-heading');
  assert.equal(await page.locator('#module-hook').innerText(),'Accroche 1');
  assert.equal(await page.locator('#sidebar [aria-current="page"]').count(),1);
  console.log('narrow screen hides sidebar');
  await page.setViewportSize({width:390,height:800});
  assert.equal(await page.locator('#sidebar').isVisible(),false);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);
  console.log('shell is optional');
  for(const k of ['startChoice','badges','sidebar','project','eyebrow'])delete course[k];
  await page.setViewportSize({width:1280,height:900});await page.goto(origin);await page.waitForSelector('.module-card');
  assert.equal(await page.locator('#sidebar').isVisible(),false);assert.equal(await page.locator('#start-choice').isVisible(),false);
  assert.deepEqual(errors,[]);
  console.log('OK');
 }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exit(1);});
