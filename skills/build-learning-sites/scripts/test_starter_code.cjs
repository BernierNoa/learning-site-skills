// Smoke test for code-oriented content: `text` questions with a code block and the `trace` lab.
// Run with PLAYWRIGHT_MODULE pointing to an existing Playwright install, or npm's playwright.
'use strict';
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const starter=path.resolve(__dirname,'../assets/starter');
const course=JSON.parse(fs.readFileSync(path.join(starter,'course.json')));
const module0=course.modules[0];
module0.activity={type:'trace',instruction:'Avance ligne par ligne.',takeaway:'Une variable change à chaque affectation.',
 code:'$a = 1;\n$a = $a + 2;\necho $a;',
 steps:[{line:1,vars:{'$a':'1'},note:'On crée $a.'},{line:2,vars:{'$a':'3'},note:'On ajoute 2.'},{line:3,vars:{'$a':'3'},note:'On affiche.',output:'3'}]};
const q=module0.quiz[0];
for(const k of ['options','tolerance','unit'])delete q[k];
Object.assign(q,{kind:'text',answer:'3',alternatives:['trois'],caseSensitive:false,code:'<?php\n$a = 1 + 2;\necho $a;',prompt:'Que affiche ce script ?'});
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
  const page=await(await browser.newContext()).newPage();page.setDefaultTimeout(8000);page.on('pageerror',e=>errors.push(e.message));
  await page.goto(origin);await page.waitForSelector('.module-card');
  console.log('trace lab');
  await page.goto(origin+'/#module/'+module0.id+'/experience');await page.waitForSelector('#trace-next');
  assert.match(await page.locator('#activity-visual').innerText(),/\$a\s+1/);
  assert.equal(await page.locator('#trace-prev').isDisabled(),true);
  await page.locator('#trace-next').click();await page.locator('#trace-next').click();
  assert.equal(await page.locator('#trace-next').isDisabled(),true);
  assert.match(await page.locator('#activity-result').innerText(),/affiche/);
  assert.equal(await page.locator('.tl.on').count(),1);
  console.log('text question');
  await page.goto(origin+'/#module/'+module0.id+'/quiz');await page.waitForSelector('#text-form');
  assert.match(await page.locator('.code').first().innerText(),/echo \$a/);
  await page.locator('#answer').fill('');await page.locator('#text-form button').click();
  assert.match(await page.locator('#answer-error').innerText(),/Écrivez/);
  await page.locator('#answer').fill('  TROIS ');await page.locator('#text-form button').click();
  await page.waitForSelector('.feedback');
  assert.match(await page.locator('.feedback').innerText(),/raisonnement est juste/);
  await page.goto(origin+'/#module/'+module0.id+'/pratique');await page.waitForSelector('#practice-question');
  assert.deepEqual(errors,[]);
  console.log('OK');
 }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exit(1);});
