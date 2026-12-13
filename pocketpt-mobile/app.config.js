module.exports=({config})=>{
  if(process.env.EXPO_PUBLIC_PRIVATE_ALPHA!=='1')return config;
  const raw=process.env.EXPO_PUBLIC_ALPHA_API_URL || '';
  const url=new URL(raw);
  if(url.protocol!=='https:' || url.hostname==='pocketpt.onrender.com' || url.username || url.password || url.pathname!=='/' || url.search || url.hash)
    throw new Error('Configure only the dedicated isolated HTTPS alpha backend for this build.');
  return {...config,name:'PocketPT Alpha',version:'0.5.0',scheme:'pocketpt-alpha',
    android:{...config.android,package:'com.sosenaa.pocketpt.alpha',versionCode:1},
    ios:{...config.ios,bundleIdentifier:'com.sosenaa.pocketpt.alpha'},
    runtimeVersion:'private-alpha-stage10-v1',updates:{url:'https://u.expo.dev/6290bf18-9b5f-466f-a098-40531616b7fe'},
    extra:{...config.extra,privateAlpha:true,alphaApiUrl:url.origin}};
};
