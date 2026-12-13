// Local owner preview only. No production app import, generation or acceptance.
import {spawn, spawnSync} from 'node:child_process';
import {existsSync, mkdirSync, appendFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve, dirname} from 'node:path';
import {randomBytes} from 'node:crypto';
import net from 'node:net';

const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const python=resolve(root,process.platform==='win32'?'backend/.venv/Scripts/python.exe':'backend/.venv/bin/python');
const store=resolve(root,'.private-alpha/owner-preview/alpha.sqlite3');
const runtime=resolve(root,'.private-alpha/owner-preview/runtime');
const baseEnv={...process.env,PYTHONPATH:resolve(root,'backend')};
const children=[];
let stopped=false;
function stop() {
  if(stopped)return;stopped=true;
  for(const child of children)if(child.exitCode===null && child.pid) {
    // Windows venv redirectors can have a Python child. Stop only this launcher's
    // own process trees, never search/kill another process by port or image name.
    if(process.platform==='win32')spawnSync('taskkill.exe',['/PID',String(child.pid),'/T','/F'],{windowsHide:true,stdio:'ignore'});
    else child.kill();
  }
}
process.once('SIGINT',()=>{stop();process.exit(0);});
process.once('SIGTERM',()=>{stop();process.exit(0);});
process.on('exit',stop);
async function available(port) {
  await new Promise((ok,no)=>{const s=net.createServer();s.once('error',()=>no(new Error(`Port ${port} is already in use. Stop your previous local preview first; this launcher will not stop other services.`)));s.listen(port,'127.0.0.1',()=>s.close(ok));});
}
async function ready(url) {
  const until=Date.now()+30000;
  let last='No response';
  do {try {const r=await fetch(url,{signal:AbortSignal.timeout(5000)});if(r.status===200)return r;last=`HTTP ${r.status}`;await r.body?.cancel();}catch(e){last=String(e.cause || e.message);}
    await new Promise(ok=>setTimeout(ok,250));
  }while(Date.now()<until);
  throw new Error(`No HTTP 200 from ${url}. Last result: ${last}. See ${runtime}. No firewall/security settings were changed.`);
}
function launch(label,exe,args,env) {
  const child=spawn(exe,args,{cwd:root,env,windowsHide:true,stdio:['ignore','pipe','pipe']});children.push(child);
  for(const channel of ['stdout','stderr'])child[channel].on('data',b=>appendFileSync(resolve(runtime,label+'.log'),b));
  child.on('error',e=>{console.error(`${label}: ${e.message}`);stop();process.exitCode=1;});
  return child;
}
try {
  if(!existsSync(python))throw new Error(`Python environment missing: ${python}`);
  if(!existsSync(resolve(root,'node_modules/vite/bin/vite.js')))throw new Error('Install the existing frontend dependencies first with npm ci.');
  await available(5009);await available(5173);
  if(!existsSync(store)) {
    console.log('Create a separate local preview login. No athlete answers or programme are prefilled.');
    const init=spawnSync(python,['-B','-m','coaching.private_alpha.cli','init','--store',store],{cwd:root,env:baseEnv,stdio:'inherit'});
    if(init.status!==0)throw new Error('Preview account setup did not complete; no servers started.');
  }
  mkdirSync(runtime,{recursive:true});
  launch('backend',python,['-B','-m','coaching.private_alpha.cli','serve','--store',store],
    {...baseEnv,POCKETPT_ALPHA_SECRET:randomBytes(48).toString('hex'),POCKETPT_PRIVATE_ALPHA_ENABLED:'1'});
  await ready('http://127.0.0.1:5009/api/private-alpha/health');
  launch('frontend',process.execPath,['node_modules/vite/bin/vite.js','--host','127.0.0.1','--port','5173','--strictPort'],
    {...process.env,POCKETPT_ALPHA_PROXY:'1'});
  await ready('http://127.0.0.1:5173/PrivateAlpha');
  const proxy=await ready('http://127.0.0.1:5173/api/private-alpha/health');
  if((await proxy.json()).generation_enabled!==false)throw new Error('Unexpected generation flag.');
  console.log('\nOpen http://127.0.0.1:5173/PrivateAlpha\nUse your separate preview login and enter your assessment in the app.\nGeneration, programme activation and automatic progression remain disabled.\nKeep this terminal open. Press Ctrl+C to stop both preview processes.');
  for(const child of children)child.once('exit',code=>{console.log(`Preview process exited (${code}).`);stop();process.exitCode=code||0;});
}catch(e){console.error(e.message);stop();process.exitCode=1;}
