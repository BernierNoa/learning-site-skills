'use strict';
window.LearningMemory=(()=>{
  const object=x=>x&&typeof x==='object'&&!Array.isArray(x);
  const valid=x=>object(x)&&x.version===1&&object(x.modules)&&object(x.rewards);
  let course,key,base,mode='browser',endpoint,value=null,revision=0,dirty=false,locked=false,
      conflict=false,serverReady=false,localOK=true,saving=false,timer,message='',inFlight=null,accountId=null;
  const emit=()=>document.dispatchEvent(new Event('learning-memory'));
  const timeoutFetch=(url,options={})=>fetch(url,{...options,signal:AbortSignal.timeout(8000),cache:'no-store',credentials:'same-origin'});
  function read(k){let text;try{text=localStorage.getItem(k);}catch{localOK=false;return null;}if(!text)return null;const data=JSON.parse(text);if(!valid(data))throw Error('unknown format');return data;}
  function meta(){try{return JSON.parse(localStorage.getItem(key+':sync')||'null');}catch{return null;}}
  function localWrite(){try{localStorage.setItem(key,JSON.stringify(value));localStorage.setItem(key+':sync',JSON.stringify({revision,dirty}));localOK=true;}catch{localOK=false;}}
  function status(){return locked?message:conflict?'Une autre session a modifié la progression. Exportez votre copie, puis choisissez « Reprendre la version serveur ».':mode==='server'?(saving?'Sauvegarde sur le serveur en cours…':!serverReady||dirty?(localOK?'Serveur indisponible ou sauvegarde en attente. Copie conservée ici ; réessayez ou exportez votre progression.':'Serveur indisponible ou sauvegarde en attente ; stockage navigateur indisponible : session seulement. Exportez votre progression.'):'Progression sauvegardée sur le serveur.'):localOK?'Progression sauvegardée dans ce navigateur.':'Stockage indisponible : session seulement. Exportez votre progression.';}
  async function refresh(){const r=await timeoutFetch(endpoint);if(!r.ok)throw Error('read');const body=await r.json();if(!Number.isInteger(body.revision)||body.revision<0||body.courseId!==course.id||typeof body.accountId!=='string'||!/^[a-f0-9]{64}$/.test(body.accountId)||(body.state!==null&&!valid(body.state)))throw Error('format');return body;}
  function adopt(remote){accountId=remote.accountId;key=base+':account:'+accountId;try{localStorage.setItem(base+':account',accountId);}catch{}revision=remote.revision;}
  async function init(c){course=c;base='learning-site:'+c.id+':v1';key=base;mode=c.persistence?.mode||'browser';endpoint=c.persistence?.endpoint;
    if(!['browser','server'].includes(mode)||(mode==='server'&&(typeof endpoint!=='string'||!/^\/(?:[A-Za-z0-9_-]+\/)*[A-Za-z0-9_-]+\/?$/.test(endpoint))))throw Error('invalid persistence');
    let legacy=null;
    try{if(mode==='browser')value=read(key);else legacy=read(base);}catch{locked=true;message='Progression locale illisible ou format inconnu : copie préservée, sauvegarde désactivée.';}
    if(mode==='server'&&!locked){try{const remote=await refresh();adopt(remote);serverReady=true;
      let cached=null;try{cached=read(key);}catch{locked=true;message='Copie de ce compte illisible : sauvegarde désactivée.';emit();return null;}
      const pending=meta();if(cached&&pending?.dirty){value=cached;dirty=true;conflict=pending.revision!==remote.revision;revision=pending.revision;}
      else if(remote.state)value=remote.state;
      else if(cached){value=cached;dirty=true;}
      else if(legacy&&confirm('Une progression existe dans ce navigateur. Voulez-vous la transférer au compte actuellement connecté ?')){value=legacy;dirty=true;}
      if(value)localWrite();
    }catch{serverReady=false;try{const previous=localStorage.getItem(base+':account');if(previous&&/^[a-f0-9]{64}$/.test(previous)){accountId=previous;key=base+':account:'+previous;value=read(key);const saved=meta();revision=saved?.revision||0;dirty=!!saved?.dirty;}}catch{localOK=false;}}}
    emit();return value;
  }
  function set(next){if(locked)return;const text=JSON.stringify(next);if(text===JSON.stringify(value)&&!dirty)return;value=JSON.parse(text);dirty=true;localWrite();emit();if(mode==='server'){clearTimeout(timer);timer=setTimeout(flush,300);}}
  async function doFlush(){if(mode!=='server'||!dirty||locked||conflict)return;saving=true;emit();
    try{if(!serverReady){const remote=await refresh();if(accountId&&remote.accountId!==accountId){conflict=true;return;}if(remote.revision!==revision){conflict=true;return;}if(!accountId)adopt(remote);serverReady=true;}
      const snapshot=JSON.stringify(value);const r=await timeoutFetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({courseId:course.id,accountId,revision,state:JSON.parse(snapshot)})});
      if(r.status===409){conflict=true;return;}if(!r.ok)throw Error('write');const body=await r.json();if(!Number.isInteger(body.revision))throw Error('format');revision=body.revision;dirty=JSON.stringify(value)!==snapshot;localWrite();
    }catch{serverReady=false;}finally{saving=false;emit();if(dirty&&serverReady&&!conflict)timer=setTimeout(flush,300);}
  }
  function flush(){clearTimeout(timer);if(inFlight)return inFlight;inFlight=doFlush().finally(()=>{inFlight=null;});return inFlight;}
  async function useServer(){if(inFlight)await inFlight;const remote=await refresh();adopt(remote);value=remote.state;dirty=false;conflict=false;serverReady=true;if(value)localWrite();else{try{localStorage.removeItem(key);localStorage.removeItem(key+':sync');}catch{}}emit();return value;}
  function exportData(){return{format:'learning-progress',version:1,courseId:course.id,exportedAt:new Date().toISOString(),state:value};}
  function importData(data){if(locked)throw Error('Stockage verrouillé : préserver la copie existante.');if(!object(data)||data.format!=='learning-progress'||data.version!==1||data.courseId!==course.id||!valid(data.state))throw Error('Fichier incompatible avec ce parcours.');set(data.state);return value;}
  window.addEventListener('online',()=>flush());
  window.addEventListener('beforeunload',event=>{if(mode==='server'&&dirty){event.preventDefault();event.returnValue='';}});
  return{init,set,flush,useServer,status,exportData,importData,locked:()=>locked,available:()=>!locked&&!conflict&&(mode==='server'?serverReady&&!dirty:localOK)};
})();
