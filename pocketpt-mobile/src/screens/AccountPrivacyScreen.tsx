import {useState} from 'react';
import {Share} from 'react-native';
import {api} from '../api';
import {useAction,useResource} from '../hooks';
import type {ScreenProps} from '../navigation';
import {useSession} from '../session';
import {Button,Card,Heading,Input,Notice,Screen,Txt,confirm} from '../ui';

export function AccountPrivacyScreen({navigation}:ScreenProps<'AccountPrivacy'>) {
  const session=useSession();
  const action=useAction();
  const [password,setPassword]=useState('');
  const [replacement,setReplacement]=useState('');
  const [email,setEmail]=useState('');
  const [code,setCode]=useState('');
  const [deleteText,setDeleteText]=useState('');
  const status=useResource<{email_available:boolean;deletion_available:boolean}>('account/options',true);
  function submit(operation:string,body:Record<string,unknown>={},signOut=false){
    void action.run(async()=>{
      const result=await api<{message:string}>(`account/${operation}`,{method:'POST',body:{current_password:password,...body}});
      if(signOut)await session.clearLocalSession();
      else action.setMessage(result.message);
    });
  }
  return <Screen title="Account & privacy" onBack={navigation.goBack}>
    <Notice text={action.message} /><Notice error text={action.error} />
    <Card><Heading title="How PocketPT uses your data" />
      <Txt muted>Your account stores the training and food you log and the information you provide for planning. When you request a training programme, training preferences, relevant restrictions, workout results and nutrition targets are used to prepare it. A barcode lookup sends the product code to the food search service when it is needed.</Txt>
    </Card>
    <Card><Heading title="Confirm it’s you" />
      <Input label="Current password" value={password} onChangeText={setPassword} secureTextEntry />
    </Card>
    <Card><Heading title="Password and devices" />
      <Input label="New password" value={replacement} onChangeText={setReplacement} secureTextEntry />
      <Button title="Change password" disabled={!password||replacement.length<8||action.busy} onPress={()=>submit('change-password',{new_password:replacement},true)} />
      <Button title="Sign out everywhere" secondary disabled={!password||action.busy} onPress={()=>submit('sign-out-everywhere',{},true)} />
    </Card>
    <Card><Heading title="Verify or change email" />
      {status.data?.email_available ? <>
        <Input label="Email address" value={email} onChangeText={setEmail} keyboardType="email-address" autoCapitalize="none" />
        <Button title="Send verification code" secondary disabled={!password||!email.trim()||action.busy} onPress={()=>submit('verify-email',{email})} />
        <Input label="Email code" value={code} onChangeText={setCode} autoCapitalize="none" />
        <Button title="Confirm email" disabled={!password||!code.trim()||action.busy} onPress={()=>submit('confirm-email',{code},true)} />
      </>:<Txt muted>Email verification is temporarily unavailable.</Txt>}
    </Card>
    <Card><Heading title="Your data" />
      <Txt muted>Your export contains personal training, food and progress records. Choose where to share it.</Txt>
      <Button title="Export my data" secondary disabled={!password||action.busy} onPress={()=>void action.run(async()=>{
        const result=await api('account/export',{method:'POST',body:{current_password:password}});
        await Share.share({title:'PocketPT account export',message:JSON.stringify(result,null,2)});
      })} />
      {status.data?.deletion_available ? <>
        <Txt muted>Deletion removes your account and saved data. You can export a copy first.</Txt>
        <Input label="Type DELETE to confirm" value={deleteText} onChangeText={setDeleteText} autoCapitalize="characters" />
        <Button title="Delete account" destructive secondary disabled={!password||deleteText!=='DELETE'||action.busy} onPress={()=>
          confirm('Delete your account?','Your saved data will be removed and you will be signed out.',()=>submit('delete',{confirm:deleteText},true))} />
      </>:<Txt muted>Online account deletion is temporarily unavailable.</Txt>}
    </Card>
  </Screen>;
}
