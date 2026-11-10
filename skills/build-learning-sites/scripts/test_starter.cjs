// Run with PLAYWRIGHT_MODULE pointing to an existing Playwright install, or npm's playwright.
'use strict';
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const crypto=require('crypto');
const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const starter=path.resolve(__dirname,'../assets/starter');
const original=JSON.parse(fs.readFileSync(path.join(starter,'course.json')));
let course,states=new Map(),offline=false,origin;
const clone=x=>JSON.parse(JSON.stringify(x));
const server=http.createServer(async(req,res)=>{
 if(req.url==='/api/progress'){
  if(offline){res.writeHead(503);return res.end('{}');}
  const user=req.headers['x-test-user']||'default',record=states.get(user)||{accountId:crypto.createHash('sha256').update(user).digest('hex'),courseId:course.id,revision:0,state:null};
  res.setHeader('Content-Type','application/json');
  if(req.method==='GET')return res.end(JSON.stringify(record));
  let body='';for await(const chunk of req)body+=chunk;const data=JSON.parse(body);
  if(data.revision!==record.revision){res.writeHead(409);return res.end('{}');}
  const next={accountId:record.accountId,courseId:course.id,revision:record.revision+1,state:data.state};states.set(user,next);return res.end(JSON.stringify({revision:next.revision}));
 }
 if(req.url==='/course.json'){res.setHeader('Content-Type','application/json');return res.end(JSON.stringify(course));}
 const file=path.join(starter,req.url==='/'?'index.html':req.url.split('?')[0]);
 if(!file.startsWith(starter+path.sep)||!fs.existsSync(file)){res.writeHead(404);return res.end();}
 res.setHeader('Content-Type',file.endsWith('.js')?'text/javascript':file.endsWith('.css')?'text/css':'text/html');res.end(fs.readFileSync(file));
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));origin='http://127.0.0.1:'+server.address().port;
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});const errors=[];
 async function open(user,seed){const context=await browser.newContext({extraHTTPHeaders:{'X-Test-User':user}});if(seed)await context.addInitScript(seed);const page=await context.newPage();page.setDefaultTimeout(8000);page.on('dialog',dialog=>dialog.accept());page.on('pageerror',e=>errors.push(e.message));await page.goto(origin);await page.waitForSelector('.module-card');return{context,page};}
 const flush=async page=>{await page.evaluate(()=>window.LearningMemory.flush());};
 const go=async(page,id,part='cours')=>{await page.goto(origin+'/#module/'+id+'/'+part);await page.waitForSelector('#module-title');};
 try{
  console.log('Testing thresholds and gates');course=clone(original);course.moduleGate={mode:'required'};course.modules[0].passCount=2;
  let {context,page}=await open('local');
  await go(page,'proportion');assert.match(await page.locator('#panel').innerText(),/pas encore ouverte/);
  await go(page,'moyenne','quiz');
  for(let i=0;i<3;i++){const q=course.modules[0].quiz[i];if(q.kind==='number'){await page.locator('#answer').fill(String(q.answer));await page.locator('#numeric-form button').click();}else await page.locator('[data-answer="0"]').click();await page.locator('#question-next').click();}
  assert.match(await page.locator('#result-title').innerText(),/seuil.*atteint/); // 2 of 3, not rounded ratio
  await go(page,'proportion');await page.waitForSelector('#lesson-heading');
  const exported=await page.evaluate(()=>window.LearningMemory.exportData());
  assert.equal(await page.evaluate(data=>{try{window.LearningMemory.importData({...data,courseId:'other'});return false;}catch{return true;}},exported),true);
  await context.close();
  console.log('Testing restored validation');
  const unavailable=await open('unavailable',()=>Object.defineProperty(window,'localStorage',{get(){throw Error('disabled');}}));assert.match(await unavailable.page.locator('#memory-status').innerText(),/session seulement/);await go(unavailable.page,'moyenne');await unavailable.page.waitForSelector('#lesson-heading');await unavailable.context.close();
  // Restored validation has no invented score; a changed signature invalidates it.
  ({context,page}=await open('restore'));
  const data=await page.evaluate(()=>window.LearningMemory.exportData());
  data.state.modules.moyenne.restored={signature:data.state.modules.moyenne.active.signature,reason:'Lost progress',date:'2026-11-10'};
  await page.evaluate(data=>window.LearningMemory.importData(data),data);await page.reload();await page.waitForSelector('.module-card');
  assert.match(await page.locator('.module-card').first().innerText(),/Validation restaurée.*aucun score/);
  await go(page,'proportion');await page.waitForSelector('#lesson-heading');
  course.modules[0].quiz[0].prompt+=' changed';await page.reload();await page.waitForSelector('#panel');assert.match(await page.locator('#panel').innerText(),/pas encore ouverte/);await context.close();
  console.log('Testing no quiz');
  // Never: no quiz tab/link and direct quiz route returns to reading.
  course=clone(original);course.assessments='never';course.modules.forEach(m=>m.quiz=[]);
  ({context,page}=await open('never'));await go(page,'moyenne','pratique');await page.waitForSelector('#question-title');assert.equal(await page.locator('a[href$="/quiz"]').count(),0);await go(page,'moyenne','quiz');await page.waitForSelector('#lesson-heading');await context.close();
  console.log('Testing final quiz');
  // Final-only: starter boots with empty quizzes in earlier modules.
  course=clone(original);course.assessments='end';course.modules[0].quiz=[];
  ({context,page}=await open('final'));await go(page,'moyenne');assert.equal(await page.locator('#section-nav a').count(),3);await go(page,'proportion','quiz');await page.waitForSelector('#question-title');await context.close();
  console.log('Testing server memory');course=clone(original);course.persistence={mode:'server',endpoint:'/api/progress'};
  let a=await open('shared');await flush(a.page);await go(a.page,'moyenne');await a.page.locator('#next-lesson').click();await flush(a.page);
  let b=await open('shared');await flush(b.page);await go(b.page,'moyenne');await flush(b.page);assert.match(await b.page.locator('.read-progress').innerText(),/Idée 2/);await b.page.locator('#previous-lesson').click();await flush(b.page);
  await a.page.locator('#previous-lesson').click();await flush(a.page);assert.match(await a.page.locator('#memory-status').innerText(),/autre session/);assert.equal(states.get('shared').state.modules.moyenne.lesson,0);
  // Offline write is kept locally and never announced as server-saved.
  offline=true;await b.page.locator('#next-lesson').click();await flush(b.page);assert.match(await b.page.locator('#memory-status').innerText(),/indisponible|attente/);assert.equal((await b.page.evaluate(()=>window.LearningMemory.exportData())).state.modules.moyenne.lesson,1);
  await b.page.reload();await b.page.waitForSelector('#lesson-heading');assert.equal((await b.page.evaluate(()=>window.LearningMemory.exportData())).state.modules.moyenne.lesson,1);offline=false;await flush(b.page);assert.match(await b.page.locator('#memory-status').innerText(),/sauvegardée sur le serveur/); // unchanged revision can retry safely
  // A changed account uses its own cache even inside the same browser context.
  await b.context.setExtraHTTPHeaders({'X-Test-User':'other-account'});await b.page.reload();await b.page.waitForSelector('#lesson-heading');await flush(b.page);assert.equal(states.get('other-account').state.modules.moyenne.lesson,0);
  await a.context.close();await b.context.close();
  // Existing browser data transfers to an empty server account.
  const migrated=await open('migration',()=>localStorage.setItem('learning-site:demo-learning-studio:v1',JSON.stringify({version:1,lastModule:'moyenne',lastSection:'cours',modules:{moyenne:{visited:true,lesson:1}},rewards:{}})));
  await flush(migrated.page);assert.equal(states.get('migration').state.modules.moyenne.lesson,1);await migrated.context.close();
  assert.equal(errors.length,0,errors.join('\n'));
  console.log('PASS: 2/3 threshold, required gates, honest restoration, revision changes, no/final quizzes, fresh-browser resume, conflicts, network failure, course-isolated import');
 }finally{await browser.close();await new Promise(r=>server.close(r));}
})().catch(error=>{console.error(error);process.exitCode=1;});
