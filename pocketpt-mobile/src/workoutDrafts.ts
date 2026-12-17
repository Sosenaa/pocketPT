import {Platform} from 'react-native';
import * as SecureStore from 'expo-secure-store';

const indexKey='pocketpt.workout-drafts.v1';
const ttl=48*60*60*1000;
type RecordKey={scope:string;expires:number};
let writes=Promise.resolve();
let epoch=0;

async function index():Promise<RecordKey[]> {
  const raw=await SecureStore.getItemAsync(indexKey);
  return raw?JSON.parse(raw):[];
}
const key=(scope:string)=>`pocketpt.workout-draft.${scope.replace(/[^a-zA-Z0-9_-]/g,'.')}`;

export async function readWorkoutDraft(scope:string){
  if(Platform.OS==='web')return null;
  await writes;
  const entry=(await index()).find(item=>item.scope===scope && item.expires>Date.now());
  const raw=entry?await SecureStore.getItemAsync(key(scope)):null;
  return raw?JSON.parse(raw):null;
}

export function writeWorkoutDraft(scope:string,value:unknown){
  if(Platform.OS==='web')return Promise.resolve();
  const version=epoch;
  const task=writes.catch(()=>{}).then(async()=>{
    if(version!==epoch)return;
    const previous=await index();
    const active=previous.filter(item=>item.scope!==scope && item.expires>Date.now()).slice(0,11);
    if(value!==null){
      await SecureStore.setItemAsync(key(scope),JSON.stringify(value));
      active.unshift({scope,expires:Date.now()+ttl});
    }
    for(const item of previous)if(!active.some(next=>next.scope===item.scope))await SecureStore.deleteItemAsync(key(item.scope));
    await SecureStore.setItemAsync(indexKey,JSON.stringify(active));
  });
  writes=task.catch(()=>{});
  return task;
}

export function clearWorkoutDrafts(){
  if(Platform.OS==='web')return Promise.resolve();
  ++epoch;
  const task=writes.catch(()=>{}).then(async()=>{
    for(const entry of await index())await SecureStore.deleteItemAsync(key(entry.scope));
    await SecureStore.deleteItemAsync(indexKey);
  });
  writes=task.catch(()=>{});
  return task;
}
