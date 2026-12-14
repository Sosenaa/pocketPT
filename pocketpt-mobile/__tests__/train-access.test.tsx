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
  request.mockResolvedValueOnce({allowed:true,enabled:false,code:'schema_missing'} as any);
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/coaching data setup is incomplete/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

test('an expired session asks the owner to sign in and never loads a legacy plan',async()=>{
  request.mockRejectedValueOnce(new ApiError('Session expired',401));
  render(<TrainScreen route={route} navigation={navigation} />);
  expect(await screen.findByText(/session expired\. Sign in again/)).toBeTruthy();
  expect(legacyRequest).not.toHaveBeenCalled();
});

