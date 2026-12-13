import {Platform} from 'react-native';
import * as SecureStore from 'expo-secure-store';

export const ALPHA_MODE=process.env.EXPO_PUBLIC_PRIVATE_ALPHA==='1';
const BASE=(process.env.EXPO_PUBLIC_ALPHA_API_URL || '').replace(/\/$/,'');
const KEY='pocketpt.private-alpha.stage10.session';
let token: string | null=null;
export function alphaBase() {
  const url=new URL(BASE);
  const namespaced=url.pathname==='/private-alpha';
  if(url.protocol!=='https:' || url.username || url.password || (!namespaced&&url.pathname!=='/') || url.search || url.hash || (url.hostname==='pocketpt.onrender.com'&&!namespaced))
    throw new Error('Use the verified HTTPS alpha endpoint. A shared host requires its isolated /private-alpha namespace.');
  return url.origin+(namespaced?'/private-alpha':'');
}
export async function alphaToken(value?: string | null) {
  if(value===undefined)token=Platform.OS==='web'?sessionStorage.getItem(KEY):await SecureStore.getItemAsync(KEY);
  else {
    if(Platform.OS==='web') {if(value)sessionStorage.setItem(KEY,value);else sessionStorage.removeItem(KEY);}
    else if(value)await SecureStore.setItemAsync(KEY,value);else await SecureStore.deleteItemAsync(KEY);
    token=value;
  }
  return token;
}
export async function alphaApi<T>(path: string,method='GET',body?: unknown): Promise<T> {
  const base=alphaBase();const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),65000);
  try {
    const response=await fetch(`${base}/api/private-alpha/${path}`,{method,signal:controller.signal,credentials:'omit',
      headers:{Accept:'application/json',...(body===undefined?{}:{'Content-Type':'application/json'}),...(token?{Authorization:`Bearer ${token}`}:{})},
      ...(body===undefined?{}:{body:JSON.stringify(body)})});
    const result=await response.json().catch(()=>null);
    if(!response.ok)throw new Error(result?.error || `Private preview request failed (${response.status}).`);
    return result as T;
  } finally {clearTimeout(timer);}
}
export async function alphaHealth() {
  const health=await alphaApi<{service:string;native_auth:boolean}>('health');
  if(health.service!=='isolated_private_alpha' || !health.native_auth)throw new Error('This is not the isolated mobile alpha backend.');
}
