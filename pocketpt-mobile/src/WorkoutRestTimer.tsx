import {useEffect,useRef,useState} from 'react';
import {AppState,Platform,Vibration} from 'react-native';
import * as SecureStore from 'expo-secure-store';
import * as Notifications from 'expo-notifications';
import {Button,Card,Row,Txt} from './ui';

const key = 'pocketpt.workout-rest.v1';
const alarm = 'pocketpt.workout-rest';
export const secondsRemaining = (end:number, now:number) => Math.max(0, Math.ceil((end-now)/1000));
let pending = Promise.resolve();

function persist(value:{scope:string;end:number;alert:boolean}|null) {
  if(Platform.OS==='web')return Promise.resolve();
  pending=pending.catch(()=>{}).then(async()=>{
    await Notifications.cancelScheduledNotificationAsync(alarm).catch(()=>{});
    if(!value){await SecureStore.deleteItemAsync(key);return;}
    await SecureStore.setItemAsync(key,JSON.stringify(value));
    if(value.alert && value.end>Date.now() && (await Notifications.getPermissionsAsync()).granted){
      await Notifications.scheduleNotificationAsync({identifier:alarm,content:{title:'Rest timer finished',body:'Open PocketPT when you’re ready.'},
        trigger:{type:Notifications.SchedulableTriggerInputTypes.DATE,date:new Date(value.end)}});
    }
  }).catch(()=>{});
  return pending;
}

export const clearWorkoutRest = () => persist(null);

export function useRestTimer(owner:number|undefined, scope:string) {
  const [timer,setTimer]=useState<{scope:string;end:number}|null>(null);
  const [now,setNow]=useState(Date.now);
  const [alert,setAlert]=useState(false);
  const [vibrate,setVibrate]=useState(false);
  const buzzed=useRef<number|undefined>(undefined);
  const bumped=useRef(0);
  useEffect(()=>{
    if(!owner || !scope || Platform.OS==='web')return;
    let active=true;
    const version=bumped.current;
    void SecureStore.getItemAsync(key).then(raw=>{
      if(!active || !raw || bumped.current!==version)return;
      const saved=JSON.parse(raw);
      if(saved.scope===scope && typeof saved.end==='number' && saved.end>Date.now()){
        setTimer(saved);setAlert(saved.alert===true);setNow(Date.now());
      }else if(saved.end<=Date.now() || (typeof saved.scope==='string' && saved.scope.split(':').slice(0,2).join(':')!==scope.split(':').slice(0,2).join(':'))){
        persist(null);
      }
    }).catch(()=>{});
    return()=>{active=false;};
  },[owner,scope]);
  const remaining=timer?.scope===scope?secondsRemaining(timer.end,now):null;
  useEffect(()=>{
    if(remaining==null || remaining===0)return;
    const running=setInterval(()=>setNow(Date.now()),250);
    const app=AppState.addEventListener('change',state=>{if(state==='active')setNow(Date.now());});
    return()=>{clearInterval(running);app.remove();};
  },[timer?.end,scope,remaining===0]);
  useEffect(()=>{
    if(remaining===0 && timer && vibrate && buzzed.current!==timer.end && AppState.currentState==='active'){
      buzzed.current=timer.end;Vibration.vibrate(250);
    }
  },[remaining,timer?.end,vibrate]);
  function setEnd(end:number,notify=alert){
    if(!owner || !scope)return;
    ++bumped.current;setNow(Date.now());setTimer({scope,end});
    persist({scope,end,alert:notify});
  }
  return {remaining,start:(seconds:number,tapped=Date.now())=>{if(seconds>0)setEnd(tapped+seconds*1000);},
    adjust:(seconds:number)=>{if(timer?.scope===scope)setEnd(Math.max(Date.now(),timer.end+seconds*1000));},
    stop:()=>{++bumped.current;setTimer(null);persist(null);},vibrate, setVibrate,alert,
    toggleAlert:async()=>{
      if(Platform.OS==='web')return;
      const next=!alert && (await Notifications.requestPermissionsAsync()).granted;
      setAlert(next);
      if(timer?.scope===scope)setEnd(timer.end,next);
    }};
}

export function RestTimerCard({timer}:{timer:ReturnType<typeof useRestTimer>}) {
  const seconds=timer.remaining;
  return <Card>
    <Txt bold>{seconds==null?'Rest timer':seconds===0?'Rest complete':`Rest · ${Math.floor(seconds/60)}:${String(seconds%60).padStart(2,'0')}`}</Txt>
    {seconds==null ? <Button title="Start 90-second rest" secondary onPress={()=>timer.start(90)} /> :
      <Row style={{flexWrap:'wrap'}}><Button title="−15 s" secondary onPress={()=>timer.adjust(-15)} /><Button title="+15 s" secondary onPress={()=>timer.adjust(15)} /><Button title="Skip" secondary onPress={timer.stop} /></Row>}
    <Row style={{flexWrap:'wrap'}}><Button title={timer.vibrate?'Vibration on':'Vibration off'} secondary onPress={()=>timer.setVibrate(!timer.vibrate)} />
      {Platform.OS!=='web' && <Button title={timer.alert?'Alert on':'Alert off'} secondary onPress={()=>void timer.toggleAlert().catch(()=>{})} />}</Row>
  </Card>;
}
