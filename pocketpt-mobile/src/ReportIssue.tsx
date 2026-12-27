import { useRef, useState } from "react";
import { Modal, Pressable, Switch, View } from "react-native";
import Constants from "expo-constants";
import { randomUUID } from "expo-crypto";
import { api, ApiError } from "./api";
import { captureIssueDiagnostics, type IssueContext } from "./issueDiagnostics";
import { Button, Card, Choice, Input, Notice, Row, Screen, Txt, c } from "./ui";

const categories = {
  coaching: "Incorrect coaching recommendation",
  data: "Incorrect or missing data",
  functionality: "Something isn't working",
  other: "Other",
} as const;
type Category = keyof typeof categories;

export function ReportIssue({ screen, context = {} }: { screen: string; context?: IssueContext }) {
  const [snapshot, setSnapshot] = useState<ReturnType<typeof captureIssueDiagnostics> | null>(null);
  const [category, setCategory] = useState<Category>();
  const [comment, setComment] = useState("");
  const [include, setInclude] = useState(false);
  const [busy, setBusy] = useState(false);
  const [sent, setSent] = useState(false);
  const [error, setError] = useState("");
  const submitting = useRef(false);
  const lastAttempt = useRef<{ payload: string; id: string } | null>(null);

  function open() {
    lastAttempt.current = null;
    setCategory(undefined);
    setComment("");
    setInclude(false);
    setSent(false);
    setError("");
    setSnapshot(captureIssueDiagnostics(screen, Constants.expoConfig?.version ?? "unknown", context));
  }

  function close() {
    if (!submitting.current) setSnapshot(null);
  }

  async function submit() {
    if (submitting.current || !category || !comment.trim() || !snapshot) return;
    submitting.current = true;
    setBusy(true);
    setError("");
    try {
      const body = { category, comment, include_diagnostics: include, ...(include ? { diagnostics: snapshot } : {}) };
      const payload = JSON.stringify(body);
      const id = lastAttempt.current?.payload === payload ? lastAttempt.current.id : randomUUID();
      lastAttempt.current = { payload, id };
      const report = await api<{ id: number }>("issue-reports", {
        method: "POST",
        timeout: 15000,
        body: { ...body, request_id: id },
      });
      if (!Number.isSafeInteger(report?.id)) throw new Error();
      setSent(true);
    } catch (failure) {
      setError(failure instanceof ApiError && failure.status === 404
        ? "Issue reporting is unavailable on this server."
        : failure instanceof ApiError ? failure.message : "PocketPT could not confirm the report. Please try again.");
    } finally {
      submitting.current = false;
      setBusy(false);
    }
  }

  return <>
    <Pressable accessibilityRole="button" onPress={open}
      style={({ pressed }) => ({ alignSelf: "center", paddingHorizontal: 14, minHeight: 44,
        justifyContent: "center", opacity: pressed ? 0.65 : 1 })}>
      <Txt size={13} muted>Report an issue</Txt>
    </Pressable>
    <Modal visible={snapshot !== null} animationType="slide" onRequestClose={close}>
      <Screen title={sent ? "Report submitted" : "Report an issue"} onBack={busy ? undefined : close}
        footer={sent ? undefined : <>
          <View accessibilityLiveRegion="polite"><Notice error text={error} /></View>
          <Row>
            <View style={{ flex: 1 }}><Button title="Cancel" secondary disabled={busy} onPress={close} /></View>
            <View style={{ flex: 2 }}><Button title="Submit report" loading={busy}
              disabled={!category || !comment.trim()} onPress={() => void submit()} /></View>
          </Row>
        </>}>
        {sent ? <>
          <Notice text="Your issue report was saved. Thank you." />
          <Button title="Done" onPress={close} />
        </> : <>
          <Txt bold>Issue category</Txt>
          {(Object.keys(categories) as Category[]).map(key =>
            <Choice key={key} title={categories[key]} selected={category === key}
              disabled={busy} onPress={() => setCategory(key)} />)}
          <Input label="Comment" multiline maxLength={2000} editable={!busy} value={comment}
            onChangeText={setComment} placeholder="What happened?" style={{
              minHeight: 100, borderRadius: 12, borderWidth: 1, borderColor: c.line,
              color: c.text, padding: 12, textAlignVertical: "top",
            }} />
          <Txt size={12} muted>Keep passwords and other private details out of your comment.</Txt>
          <Card>
            <Row>
              <View style={{ flex: 1, gap: 5 }}>
                <Txt bold>Include screen diagnostics</Txt>
                <Txt size={13} muted>Shares this screen, time, app version and relevant details such as the displayed workout, saved sets, guidance or error type.</Txt>
              </View>
              <Switch accessibilityLabel="Include screen diagnostics" value={include}
                onValueChange={setInclude} disabled={busy} thumbColor={include ? c.lime : c.muted}
                trackColor={{ true: c.line, false: c.line }} />
            </Row>
          </Card>
        </>}
      </Screen>
    </Modal>
  </>;
}
