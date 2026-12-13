jest.mock('expo-secure-store',()=>({getItemAsync:jest.fn().mockResolvedValue(null),setItemAsync:jest.fn().mockResolvedValue(undefined),deleteItemAsync:jest.fn().mockResolvedValue(undefined)}));

const before={...process.env};
afterEach(()=>{process.env={...before};jest.restoreAllMocks();jest.resetModules();});

test('coaching uses the original PocketPT account token and backend API',async()=>{
  process.env.EXPO_PUBLIC_API_BASE_URL='https://pocketpt.onrender.com';
  const shared=require('../src/api');
  const coach=require('../src/coachingApi');
  const token='synthetic-device-session-token';
  const fetcher=jest.spyOn(global,'fetch').mockResolvedValue({ok:true,status:200,json:async()=>({service:'pocketpt_hypertrophy_coaching',policy_version:'stage84'})} as Response);
  await shared.storeToken(token);
  await coach.coachingApi('status');
  expect(fetcher).toHaveBeenCalledWith('https://pocketpt.onrender.com/api/coaching/hypertrophy/status',expect.objectContaining({credentials:'omit',headers:expect.objectContaining({Authorization:`Bearer ${token}`})}));
});

test('the coaching account gate is read through the normal API session',async()=>{
  process.env.EXPO_PUBLIC_API_BASE_URL='https://pocketpt.onrender.com';
  const shared=require('../src/api');const coach=require('../src/coachingApi');
  await shared.storeToken('synthetic-device-session-token');
  const fetcher=jest.spyOn(global,'fetch').mockResolvedValue({ok:true,status:200,json:async()=>({enabled:false})} as Response);
  await expect(coach.coachingApi('access')).resolves.toEqual({enabled:false});
  expect(fetcher).toHaveBeenCalledWith('https://pocketpt.onrender.com/api/coaching/hypertrophy/access',expect.anything());
});
