import React from 'react';
import {act,fireEvent,render,screen,waitFor} from '@testing-library/react-native';
import {TrainScreen} from '../src/screens/PlanScreens';
import {api,ApiError} from '../src/api';
import {coachingApi} from '../src/coachingApi';

jest.mock('../src/api',()=>({
  api:jest.fn(),
  API_BASE_URL_CONFIGURED:true,
  ApiError:jest.requireActual('../src/api').ApiError,
}));
jest.mock('../src/coachingApi',()=>({coachingApi:jest.fn()}));
jest.mock('../src/session',()=>({useSession:()=>({member:{id:3,username:'test-owner'}})}));
jest.mock('@expo/vector-icons/Ionicons',()=> 'Icon');
jest.mock('expo-font',()=>({useFonts:()=>[true,null]}));
jest.mock('react-native-safe-area-context',()=>jest.requireActual('react-native-safe-area-context/jest/mock').default);

const request=jest.mocked(coachingApi);
const legacyRequest=jest.mocked(api);
const route={params:{}} as any;
const navigation={} as any;

beforeEach(()=>{request.mockReset();legacyRequest.mockReset();});

test('a network error shows retry and never loads the legacy plan',async()=>{
  request.mockRejectedValue(new Error('Could not connect.'));
  request.mockRejectedValueOnce(new Error('Could not connect.'));
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/Could not verify your coaching access/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
  await act(async()=>{fireEvent.press(screen.getByRole('button',{name:'Retry access check'}));});
  await waitFor(()=>expect(request).toHaveBeenCalledTimes(2));
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('an allowlisted account with missing coaching schema gets a setup error, not a legacy plan',async()=>{
  request.mockResolvedValueOnce({allowed:true,enabled:false,code:'schema_missing',hypertrophy_required:true} as any);
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/coaching data setup is incomplete/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('an unallowlisted hypertrophy account gets a clear unavailable state, never legacy training',async()=>{
  request.mockResolvedValueOnce({allowed:false,enabled:false,code:'not_allowlisted',hypertrophy_required:true} as any);
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/not enabled for this account yet/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('a new testing account can join with the shared code',async()=>{
  request.mockResolvedValueOnce({allowed:false,enabled:false,code:'testing_code_required',hypertrophy_required:true} as any);
  request.mockResolvedValueOnce({allowed:true,enabled:true,code:null,hypertrophy_required:true} as any);
  request.mockResolvedValue({allowed:false,enabled:false,code:'temporarily_disabled',hypertrophy_required:true} as any);
  render(<TrainScreen route={route} navigation={navigation} />);
  const input=await screen.findByLabelText('Testing code');
  fireEvent.changeText(input,'shared-test-code');
  await act(async()=>{fireEvent.press(screen.getByRole('button',{name:'Join testing'}));});
  expect(request).toHaveBeenCalledWith('join','POST',{code:'shared-test-code'});
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('an invalid account identity is an error rather than an unsupported-discipline fallback',async()=>{
  request.mockResolvedValueOnce({allowed:false,enabled:false,code:'account_not_found',hypertrophy_required:false} as any);
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/could not match this session to an account/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('a temporarily disabled authorised account does not show the coach screen or legacy plan',async()=>{
  request.mockResolvedValueOnce({allowed:true,enabled:false,code:'temporarily_disabled',hypertrophy_required:true} as any);
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/temporarily disabled for this account/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('an expired session asks the owner to sign in and never loads a legacy plan',async()=>{
  request.mockRejectedValueOnce(new ApiError('Session expired',401));
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/session expired\. Sign in again/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

