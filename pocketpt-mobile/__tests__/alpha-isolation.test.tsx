jest.mock('expo-secure-store',()=>({getItemAsync:jest.fn().mockResolvedValue(null),setItemAsync:jest.fn().mockResolvedValue(undefined),deleteItemAsync:jest.fn().mockResolvedValue(undefined)}));

// Expo evaluates app.config.js in Node, not through Metro's environment inliner.
// Read its actual source in that environment so Jest's Expo transform cannot
// freeze EXPO_PUBLIC values before the test sets them.
const source=require('fs').readFileSync(require('path').join(__dirname,'../app.config.js'),'utf8');
function config(value:unknown) {const sandbox={module:{exports:undefined as any},URL,process:{env:process.env}};require('vm').runInNewContext(source,sandbox);return sandbox.module.exports(value);}
const original={name:'PocketPT',version:'0.4.0',android:{package:'com.sosenaa.pocketpt',versionCode:8},extra:{existing:true}};
const before={...process.env};
afterEach(()=>{process.env={...before};jest.restoreAllMocks();});

test('normal application configuration remains unchanged',()=>{
  delete process.env.EXPO_PUBLIC_PRIVATE_ALPHA;
  expect(config({config:original})).toBe(original);
});
test('alpha has a separate package, runtime and HTTPS backend',()=>{
  process.env.EXPO_PUBLIC_PRIVATE_ALPHA='1';process.env.EXPO_PUBLIC_ALPHA_API_URL='https://alpha.example.invalid';
  const result=config({config:original});
  expect(result.android.package).toBe('com.sosenaa.pocketpt.alpha');expect(result.runtimeVersion).toBe('private-alpha-stage10-v1');expect(original.android.versionCode).toBe(8);
  for(const url of ['http://127.0.0.1:5009','https://pocketpt.onrender.com','https://user:password@alpha.example.invalid','https://alpha.example.invalid/production','https://alpha.example.invalid?key=secret']){
    process.env.EXPO_PUBLIC_ALPHA_API_URL=url;expect(()=>config({config:original})).toThrow();
  }
});
test('native alpha authentication uses isolated SecureStore and never browser cookies',async()=>{
  process.env.EXPO_PUBLIC_ALPHA_API_URL='https://alpha.example.invalid';jest.resetModules();
  const api=require('../src/alphaApi');const secure=require('expo-secure-store');
  const fetcher=jest.spyOn(global,'fetch').mockResolvedValue({ok:true,json:async()=>({service:'isolated_private_alpha',native_auth:true})} as Response);
  await api.alphaToken('synthetic-alpha-token');await api.alphaHealth();
  expect(secure.setItemAsync).toHaveBeenCalledWith('pocketpt.private-alpha.stage10.session','synthetic-alpha-token');
  expect(fetcher).toHaveBeenCalledWith('https://alpha.example.invalid/api/private-alpha/health',expect.objectContaining({credentials:'omit',headers:expect.objectContaining({Authorization:'Bearer synthetic-alpha-token'})}));
  await api.alphaToken(null);expect(secure.deleteItemAsync).toHaveBeenCalledWith('pocketpt.private-alpha.stage10.session');
});
test('shared host is allowed only through its isolated private-alpha namespace',()=>{
  process.env.EXPO_PUBLIC_PRIVATE_ALPHA='1';process.env.EXPO_PUBLIC_ALPHA_API_URL='https://pocketpt.onrender.com/private-alpha';
  const result=config({config:original});expect(result.extra.alphaApiUrl).toBe('https://pocketpt.onrender.com/private-alpha');
  process.env.EXPO_PUBLIC_ALPHA_API_URL='https://pocketpt.onrender.com';expect(()=>config({config:original})).toThrow();
});
test('health rejects any backend lacking the isolated native identity',async()=>{
  process.env.EXPO_PUBLIC_ALPHA_API_URL='https://alpha.example.invalid';jest.resetModules();
  const api=require('../src/alphaApi');jest.spyOn(global,'fetch').mockResolvedValue({ok:true,json:async()=>({service:'production',native_auth:true})} as Response);
  await expect(api.alphaHealth()).rejects.toThrow('not the isolated');
});
