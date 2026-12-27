import type { ComponentProps, ReactNode, Ref } from "react";
import pocketptIcon from '../assets/pocketpt-icon.png';
import {
  ActivityIndicator,
  Alert,
  Image,
  KeyboardAvoidingView,
  Platform,
  Pressable,
  RefreshControl,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
  View,
  type TextInputProps,
  type ViewStyle,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import Ionicons from "@expo/vector-icons/Ionicons";
import DateTimePicker from "@react-native-community/datetimepicker";
import { useState } from "react";
export const c = {
  bg: "#080b08",
  card: "#141a12",
  line: "#303a2c",
  text: "#f1f5eb",
  muted: "#a2b395",
  lime: "#c8ff00",
  error: "#f0bb98",
};
export const font = {
  regular: "Inter_400Regular",
  medium: "Inter_500Medium",
  bold: "Inter_700Bold",
  semi: "Inter_600SemiBold",
};
export type IconName = ComponentProps<typeof Ionicons>["name"];
export function Icon({
  name,
  size = 23,
  color = c.lime,
}: {
  name: IconName;
  size?: number;
  color?: string;
}) {
  return <Ionicons name={name} size={size} color={color} />;
}
export function Txt({
  children,
  muted = false,
  size = 15,
  bold = false,
  style,
  numberOfLines,
  adjustsFontSizeToFit,
  minimumFontScale,
}: {
  children: ReactNode;
  muted?: boolean;
  size?: number;
  bold?: boolean;
  style?: ComponentProps<typeof Text>["style"];
  numberOfLines?: number;
  adjustsFontSizeToFit?: boolean;
  minimumFontScale?: number;
}) {
  return (
    <Text
      numberOfLines={numberOfLines}
      adjustsFontSizeToFit={adjustsFontSizeToFit}
      minimumFontScale={minimumFontScale}
      style={[
        {
          color: muted ? c.muted : c.text,
          fontSize: size,
          lineHeight: size * 1.45,
          fontFamily: bold ? font.bold : font.regular,
        },
        style,
      ]}
    >
      {children}
    </Text>
  );
}
export function Screen({
  children,
  title,
  subtitle,
  onBack,
  refreshing,
  onRefresh,
  footer,
  headerRight,
  report,
}: {
  children: ReactNode;
  title?: string;
  subtitle?: string;
  onBack?: () => void;
  refreshing?: boolean;
  onRefresh?: () => void;
  footer?: ReactNode;
  headerRight?: ReactNode;
  report?: ReactNode;
}) {
  return (
    <SafeAreaView
      edges={["top", "left", "right"]}
      style={{ flex: 1, backgroundColor: c.bg }}
    >
      <KeyboardAvoidingView
        style={{ flex: 1 }}
        behavior={Platform.OS === "ios" ? "padding" : undefined}
      >
        <View style={s.header}>
          {onBack && (
            <Pressable
              accessibilityRole="button"
              accessibilityLabel="Go back"
              hitSlop={8}
              style={s.iconButton}
              onPress={onBack}
            >
              <Icon name="arrow-back" color={c.text} />
            </Pressable>
          )}
          <View
            accessibilityLabel="PocketPT"
            style={{ flexDirection: "row", alignItems: "center", gap: 5 }}
          >
            <Image
              source={pocketptIcon}
              style={s.logo}
              accessible={false}
            />
            <Txt bold size={22}>
              Pocket
              <Txt bold size={22} style={{ color: c.lime }}>
                PT
              </Txt>
            </Txt>
          </View>
          {headerRight && (
            <View style={{ marginLeft: "auto" }}>{headerRight}</View>
          )}
        </View>
        <ScrollView
          keyboardShouldPersistTaps="handled"
          keyboardDismissMode="on-drag"
          contentContainerStyle={s.content}
          refreshControl={
            onRefresh ? (
              <RefreshControl
                tintColor={c.lime}
                colors={[c.lime]}
                refreshing={Boolean(refreshing)}
                onRefresh={onRefresh}
              />
            ) : undefined
          }
        >
          {title && (
            <View style={{ marginBottom: 5 }}>
              <Txt size={30} bold>
                {title}
              </Txt>
              {subtitle && (
                <Txt muted style={{ marginTop: 5 }}>
                  {subtitle}
                </Txt>
              )}
            </View>
          )}
          {children}
          {report}
        </ScrollView>
        {footer && (
          <SafeAreaView edges={["bottom"]} style={s.footer}>
            {footer}
          </SafeAreaView>
        )}
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
}
export function Card({
  children,
  style,
}: {
  children: ReactNode;
  style?: ViewStyle;
}) {
  return <View style={[s.card, style]}>{children}</View>;
}
export function Button({
  title,
  onPress,
  secondary = false,
  disabled = false,
  loading = false,
  icon,
  destructive = false,
}: {
  title: string;
  onPress: () => void;
  secondary?: boolean;
  disabled?: boolean;
  loading?: boolean;
  icon?: IconName;
  destructive?: boolean;
}) {
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={title}
      accessibilityState={{ disabled: disabled || loading, busy: loading }}
      disabled={disabled || loading}
      onPress={onPress}
      style={({ pressed }) => [
        s.button,
        {
          backgroundColor: secondary ? "transparent" : c.lime,
          borderColor: destructive ? c.error : secondary ? c.line : c.lime,
          opacity: disabled || loading ? 0.45 : pressed ? 0.75 : 1,
        },
      ]}
    >
      {loading ? (
        <ActivityIndicator color={secondary ? c.lime : c.bg} />
      ) : icon ? (
        <Icon name={icon} size={20} color={secondary ? c.lime : c.bg} />
      ) : null}
      <Text
        style={{
          color: destructive ? c.error : secondary ? c.text : c.bg,
          fontFamily: font.semi,
          fontSize: 15,
        }}
      >
        {title}
      </Text>
    </Pressable>
  );
}
export function Input({
  label,
  inputRef,
  ...props
}: TextInputProps & { label: string; inputRef?: Ref<TextInput> }) {
  return (
    <View style={{ flex: 1, minWidth: 0 }}>
      <Txt muted size={13}>
        {label}
      </Txt>
      <TextInput
        ref={inputRef}
        accessibilityLabel={label}
        placeholderTextColor="#66795a"
        selectionColor={c.lime}
        style={s.input}
        {...props}
      />
    </View>
  );
}
export function Choice({
  title,
  description,
  selected,
  onPress,
  icon,
  disabled = false,
}: {
  title: string;
  description?: string;
  selected: boolean;
  onPress: () => void;
  icon?: IconName;
  disabled?: boolean;
}) {
  return (
    <Pressable
      accessibilityRole="radio"
      accessibilityLabel={title}
      accessibilityState={{ checked: selected, selected, disabled }}
      disabled={disabled}
      onPress={onPress}
      style={[
        s.choice,
        {
          borderColor: selected ? c.lime : c.line,
          opacity: disabled ? 0.5 : 1,
        },
      ]}
    >
      {icon && (
        <Icon name={icon} color={selected ? c.lime : c.muted} size={26} />
      )}
      <View style={{ flex: 1 }}>
        <Txt bold>{title}</Txt>
        {description && (
          <Txt muted size={13} style={{ marginTop: 3 }}>
            {description}
          </Txt>
        )}
      </View>
      <Icon
        name={selected ? "radio-button-on" : "radio-button-off"}
        size={23}
        color={selected ? c.lime : c.muted}
      />
    </Pressable>
  );
}
export function Notice({
  text,
  error = false,
}: {
  text?: string;
  error?: boolean;
}) {
  return text ? (
    <View
      accessibilityRole={error ? "alert" : "text"}
      style={[s.notice, { borderColor: error ? "#6b4a30" : c.line }]}
    >
      <Txt size={13} style={{ color: error ? c.error : c.muted }}>
        {text}
      </Txt>
    </View>
  ) : null;
}
export function Loader({
  loading,
  error,
  retry,
}: {
  loading: boolean;
  error: string;
  retry: () => void;
}) {
  return (
    <>
      {loading && (
        <ActivityIndicator
          style={{ padding: 16 }}
          color={c.lime}
          size="large"
        />
      )}
      {error ? (
        <>
          <Notice error text={error} />
          <Button title="Try again" secondary onPress={retry} />
        </>
      ) : null}
    </>
  );
}
export function Row({ children, style }: { children: ReactNode; style?: ViewStyle }) {
  return (
    <View style={[{ flexDirection: "row", alignItems: "center", gap: 10 }, style]}>
      {children}
    </View>
  );
}
export function Heading({
  title,
  action,
  onPress,
}: {
  title: string;
  action?: string;
  onPress?: () => void;
}) {
  return (
    <View style={s.sectionHeading}>
      <Txt bold size={20}>
        {title}
      </Txt>
      {action && (
        <Pressable
          accessibilityRole="button"
          onPress={onPress}
          style={{ minHeight: 44, justifyContent: "center" }}
        >
          <Txt size={13} style={{ color: c.lime }}>
            {action}
          </Txt>
        </Pressable>
      )}
    </View>
  );
}
export function DateSelector({
  value,
  onChange,
  maxToday = false,
  disabled = false,
}: {
  value: string;
  onChange: (day: string) => void;
  maxToday?: boolean;
  disabled?: boolean;
}) {
  const [open, setOpen] = useState(false);
  return (
    <>
      <Row>
        <Pressable
          accessibilityRole="button"
          accessibilityLabel="Previous day"
          disabled={disabled}
          style={s.iconButton}
          onPress={() => onChange(moveDay(value, -1))}
        >
          <Icon name="chevron-back" color={c.text} />
        </Pressable>
        <Pressable
          accessibilityRole="button"
          accessibilityLabel="Choose date"
          disabled={disabled}
          style={[s.date, { flex: 1 }]}
          onPress={() => setOpen(true)}
        >
          <Icon name="calendar-outline" size={18} />
          <Txt bold size={14}>
            {value === today() ? `Today, ${dayLabel(value)}` : dayLabel(value)}
          </Txt>
        </Pressable>
        <Pressable
          accessibilityRole="button"
          accessibilityLabel="Next day"
          disabled={disabled || (maxToday && value >= today())}
          style={s.iconButton}
          onPress={() => onChange(moveDay(value, 1))}
        >
          <Icon
            name="chevron-forward"
            color={maxToday && value >= today() ? c.line : c.text}
          />
        </Pressable>
      </Row>
      {open &&
        (Platform.OS === "web" ? (
          <Input
            label="Date (YYYY-MM-DD)"
            value={value}
            onChangeText={(text) => {
              if (
                /^\d{4}-\d{2}-\d{2}$/.test(text) &&
                !Number.isNaN(new Date(text).valueOf())
              ) {
                onChange(text);
                setOpen(false);
              }
            }}
          />
        ) : (
          <DateTimePicker
            value={new Date(`${value}T12:00:00`)}
            mode="date"
            maximumDate={maxToday ? new Date() : undefined}
            themeVariant="dark"
            onChange={(_, date) => {
              setOpen(Platform.OS === "ios");
              if (date) onChange(today(date));
            }}
          />
        ))}
      {open && Platform.OS === "ios" && (
        <Button title="Done" secondary onPress={() => setOpen(false)} />
      )}
    </>
  );
}
const applicationCalendar = new Intl.DateTimeFormat('en-GB', {
  timeZone:'Europe/London', year:'numeric', month:'2-digit', day:'2-digit',
});
export function today(date = new Date()) {
  const parts=applicationCalendar.formatToParts(date);
  return ['year','month','day'].map(type=>parts.find(part=>part.type===type)!.value).join('-');
}
export function moveDay(day: string, count: number) {
  const date = new Date(`${day}T12:00:00Z`);
  date.setUTCDate(date.getUTCDate() + count);
  return date.toISOString().slice(0,10);
}
export const dayLabel = (day: string) =>
  new Date(`${day}T12:00:00`).toLocaleDateString("en-GB", {
    weekday: "short",
    day: "numeric",
    month: "short",
  });
export const weekDay = (day: string) =>
  [
    "Sunday",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
  ][new Date(`${day}T12:00:00`).getDay()];
export const num = (value: string) => Number(value.trim().replace(",", "."));
export const fmt = (value: number | null | undefined, digits = 0) =>
  value == null
    ? "—"
    : new Intl.NumberFormat("en-GB", { maximumFractionDigits: digits }).format(
        value,
      );
export function confirm(title: string, message: string, action: () => void) {
  if (Platform.OS === "web") {
    if (window.confirm(`${title}\n${message}`)) action();
  } else
    Alert.alert(title, message, [
      { text: "Cancel", style: "cancel" },
      { text: "Confirm", onPress: action },
    ]);
}
export const s = StyleSheet.create({
  content: {
    padding: 16,
    gap: 14,
    paddingBottom: 36,
    width: "100%",
    maxWidth: 680,
    alignSelf: "center",
  },
  header: {
    paddingHorizontal: 12,
    minHeight: 60,
    backgroundColor: "#000000",
    flexDirection: "row",
    alignItems: "center",
    gap: 8,
    borderBottomColor: c.line,
    borderBottomWidth: StyleSheet.hairlineWidth,
  },
  logo: { width: 46, height: 46, resizeMode: "contain" },
  footer: {
    paddingHorizontal: 20,
    paddingTop: 12,
    paddingBottom: 12,
    backgroundColor: c.bg,
    borderTopColor: c.line,
    borderTopWidth: 1,
    gap: 10,
  },
  card: {
    borderRadius: 18,
    borderWidth: 1,
    borderColor: c.line,
    padding: 16,
    backgroundColor: c.card,
    gap: 12,
  },
  button: {
    borderRadius: 13,
    minHeight: 50,
    paddingVertical: 12,
    paddingHorizontal: 17,
    flexDirection: "row",
    gap: 9,
    alignItems: "center",
    justifyContent: "center",
    borderWidth: 1,
  },
  input: {
    minHeight: 50,
    color: c.text,
    borderWidth: 1,
    borderColor: c.line,
    borderRadius: 12,
    padding: 13,
    marginTop: 6,
    fontSize: 16,
    fontFamily: font.regular,
    backgroundColor: c.bg,
  },
  choice: {
    minHeight: 72,
    borderRadius: 16,
    borderWidth: 1,
    backgroundColor: c.card,
    padding: 17,
    flexDirection: "row",
    alignItems: "center",
    gap: 13,
  },
  iconButton: {
    width: 46,
    height: 46,
    alignItems: "center",
    justifyContent: "center",
  },
  notice: {
    borderWidth: 1,
    borderRadius: 12,
    padding: 13,
    backgroundColor: c.card,
  },
  sectionHeading: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    gap: 8,
  },
  date: {
    minHeight: 46,
    borderRadius: 12,
    borderWidth: 1,
    borderColor: c.line,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 9,
  },
});
