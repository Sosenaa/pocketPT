import { useRef, useState } from "react";
import { Keyboard, TextInput, View } from "react-native";
import { api } from "../api";
import { useSession } from "../session";
import { useAction } from "../hooks";
import { Button, Card, Input, Notice, Row, Screen, Txt, c } from "../ui";
import type { ScreenProps } from "../navigation";

export function LoginScreen({ navigation }: ScreenProps<"Login">) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [show, setShow] = useState(false);
  const [recovering,setRecovering]=useState(false);
  const [code,setCode]=useState('');
  const [newPassword,setNewPassword]=useState('');
  const passwordRef = useRef<TextInput>(null);
  const session = useSession();
  const action = useAction();
  const login = () => {
    Keyboard.dismiss();
    void action.run(() => session.login(username.trim(), password));
  };
  if(recovering)return <Screen title="Reset password" onBack={()=>{setRecovering(false);action.setError('');}}>
    <Card>
      <Input label="Username" value={username} onChangeText={setUsername} autoCapitalize="none" />
      <Button title="Send recovery code" secondary loading={action.busy} disabled={!username.trim()} onPress={()=>void action.run(async()=>{
        const result=await api<{message:string}>('account/recovery',{method:'POST',anonymous:true,body:{username}});
        action.setMessage(result.message);
      })} />
      <Input label="Recovery code" value={code} onChangeText={setCode} autoCapitalize="none" />
      <Input label="New password" value={newPassword} onChangeText={setNewPassword} secureTextEntry />
      <Button title="Reset password" loading={action.busy} disabled={!code.trim()||newPassword.length<8} onPress={()=>void action.run(async()=>{
        await api('account/recovery/complete',{method:'POST',anonymous:true,body:{code,password:newPassword}});
        setCode('');setNewPassword('');setPassword('');setRecovering(false);action.setMessage('Password changed. Log in with your new password.');
      })} />
    </Card>
    <Notice text={action.message} /><Notice error text={action.error} />
  </Screen>;
  return (
    <Screen
      title="Your plan. Your pace."
      subtitle="Welcome back to PocketPT"
      footer={
        <>
          <Button
            title="Log in"
            loading={action.busy}
            disabled={!username.trim() || !password}
            onPress={login}
          />
          <Button
            title="Create an account"
            secondary
            disabled={action.busy}
            onPress={() => navigation.navigate("Register")}
          />
        </>
      }
    >
      <View style={{ height: 20 }} />
      <Card>
        <Input
          label="Username"
          autoCapitalize="none"
          autoCorrect={false}
          autoComplete="username"
          textContentType="username"
          value={username}
          onChangeText={setUsername}
          editable={!action.busy}
          returnKeyType="next"
          onSubmitEditing={() => passwordRef.current?.focus()}
        />
        <Input
          label="Password"
          inputRef={passwordRef}
          value={password}
          onChangeText={setPassword}
          secureTextEntry={!show}
          autoCapitalize="none"
          autoCorrect={false}
          autoComplete="current-password"
          textContentType="password"
          editable={!action.busy}
          returnKeyType="go"
          onSubmitEditing={login}
        />
        <Button
          title={show ? "Hide password" : "Show password"}
          secondary
          onPress={() => setShow(!show)}
        />
      </Card>
      <Notice error text={action.error} />
      <Notice text={action.message} />
      <Button title="Forgot password?" secondary onPress={()=>{setRecovering(true);action.setError('');}} />
      <Txt muted size={13}>
        Your food, training and progress stay connected to your PocketPT
        account.
      </Txt>
    </Screen>
  );
}

export function RegisterScreen({ navigation }: ScreenProps<"Register">) {
  const [step, setStep] = useState(0);
  const [show, setShow] = useState(false);
  const [data, setData] = useState({
    name: "",
    lastName: "",
    username: "",
    email: "",
    password: "",
    confirmPassword: "",
  });
  const action = useAction();
  const session = useSession();
  const update = (key: keyof typeof data, value: string) =>
    setData((previous) => ({ ...previous, [key]: value }));
  function next() {
    Keyboard.dismiss();
    action.setError("");
    if (step === 0) {
      if (!data.name.trim() || !data.lastName.trim() || !data.username.trim()) {
        action.setError("Enter your name and choose a username.");
        return;
      }
      setStep(1);
      return;
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email.trim())) {
      action.setError("Enter a valid email address.");
      return;
    }
    if (data.password.length < 8) {
      action.setError("Use at least 8 characters for your password.");
      return;
    }
    if (data.password !== data.confirmPassword) {
      action.setError("Your passwords don’t match.");
      return;
    }
    void action.run(async () => {
      await api("register", {
        method: "POST",
        anonymous: true,
        body: {
          ...data,
          name: data.name.trim(),
          lastName: data.lastName.trim(),
          username: data.username.trim(),
          email: data.email.trim(),
        },
      });
      try {
        await session.login(data.username, data.password);
      } catch {
        navigation.replace("Login");
      }
    });
  }
  return (
    <Screen
      key={step}
      title={step === 0 ? "Let’s get started" : "Secure your account"}
      subtitle={`Create your account · ${step + 1} of 2`}
      onBack={() => {
        if (!action.busy) {
          if (step) setStep(0);
          else navigation.goBack();
        }
      }}
      footer={
        <Button
          title={step === 0 ? "Continue" : "Create account"}
          loading={action.busy}
          onPress={next}
        />
      }
    >
      <Row>
        {[0, 1].map((index) => (
          <View
            key={index}
            style={{
              height: 5,
              flex: 1,
              borderRadius: 4,
              backgroundColor: index <= step ? c.lime : c.line,
            }}
          />
        ))}
      </Row>
      <Card>
        {step === 0 ? (
          <>
            <Input
              label="First name"
              value={data.name}
              onChangeText={(value) => update("name", value)}
              autoComplete="given-name"
              maxLength={60}
            />
            <Input
              label="Last name"
              value={data.lastName}
              onChangeText={(value) => update("lastName", value)}
              autoComplete="family-name"
              maxLength={60}
            />
            <Input
              label="Username"
              value={data.username}
              onChangeText={(value) => update("username", value)}
              autoCapitalize="none"
              autoCorrect={false}
              maxLength={60}
              onSubmitEditing={next}
              returnKeyType="next"
            />
          </>
        ) : (
          <>
            <Input
              label="Email"
              value={data.email}
              onChangeText={(value) => update("email", value)}
              autoCapitalize="none"
              autoCorrect={false}
              keyboardType="email-address"
              autoComplete="email"
              editable={!action.busy}
            />
            <Input
              label="Password"
              value={data.password}
              onChangeText={(value) => update("password", value)}
              secureTextEntry={!show}
              autoCapitalize="none"
              autoCorrect={false}
              autoComplete="new-password"
              editable={!action.busy}
            />
            <Input
              label="Confirm password"
              value={data.confirmPassword}
              onChangeText={(value) => update("confirmPassword", value)}
              secureTextEntry={!show}
              autoCapitalize="none"
              autoCorrect={false}
              editable={!action.busy}
              onSubmitEditing={next}
              returnKeyType="go"
            />
            <Button
              title={show ? "Hide passwords" : "Show passwords"}
              secondary
              onPress={() => setShow(!show)}
            />
          </>
        )}
      </Card>
      <Notice error text={action.error} />
    </Screen>
  );
}
