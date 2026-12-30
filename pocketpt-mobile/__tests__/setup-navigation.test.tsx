import React, { useState } from "react";
import { Button, Text, View } from "react-native";
import {
  fireEvent,
  render,
  screen,
  waitFor,
} from "@testing-library/react-native";
import { useNavigation } from "@react-navigation/native";
import { Navigator } from "../App";
import { api } from "../src/api";
import * as SecureStore from "expo-secure-store";
import type { Member } from "../src/types";
import { coachingDefault } from "../src/CoachingProfileForm";

jest.mock("../src/api", () => ({ api: jest.fn() }));
jest.mock("expo-font", () => ({ useFonts: () => [true, null] }));
jest.mock("../src/session", () => ({ useSession: () => mockSession }));
jest.mock("expo-secure-store", () => ({
  getItemAsync: jest.fn(),
  setItemAsync: jest.fn(),
  deleteItemAsync: jest.fn(),
}));
jest.mock("@expo/vector-icons/Ionicons", () => "Icon");
jest.mock("@react-native-community/datetimepicker", () => "DateTimePicker");
jest.mock(
  "react-native-safe-area-context",
  () => jest.requireActual("react-native-safe-area-context/jest/mock").default,
);
// Keep navigation and the setup form real; unrelated destination screens are fixtures.
jest.mock("../src/screens/DiaryScreens", () => ({
  HomeScreen: () => <MockHome />,
  DiaryScreen: () => null,
}));
jest.mock("../src/screens/AuthScreens", () => ({
  LoginScreen: () => <MockSignIn />,
  RegisterScreen: () => null,
}));
jest.mock("../src/screens/FoodScreens", () => ({
  SearchScreen: () => null,
  ScanScreen: () => null,
  FoodDetailScreen: () => null,
  ManualFoodScreen: () => null,
}));
jest.mock("../src/screens/PlanScreens", () => ({
  ReplaceExerciseScreen: () => null,
  MealPlanScreen: () => null,
  TrainScreen: () => <MockTrain />,
  LogExerciseScreen: () => null,
}));
jest.mock("../src/screens/ProgressScreens", () => ({
  ProgressScreen: () => null,
  CheckinScreen: () => null,
  AdjustmentsScreen: () => null,
}));
jest.mock("../src/screens/MoreScreens", () => ({
  MoreScreen: () => null,
  ShoppingScreen: () => null,
  AboutScreen: () => null,
}));

const targets = {
  energy_kcal: 2000,
  protein_g: 130,
  carbohydrates_g: 210,
  fat_g: 70,
};
const profile = {
  age: "30",
  weight: "85",
  height: "178",
  gender: "male",
  goal: "lose_weight",
  activity: "medium_activity",
  trainingEnvironment: "full_gym",
};
const savedDraft = {
  step: 5,
  draft: {
    profile,
    coaching: { ...coachingDefault, training_objective: 'build_muscle', body_composition_goal: 'lose_fat' },
    mode: "macros",
    target_mode: "manual",
    targets: Object.fromEntries(
      Object.entries(targets).map(([key, value]) => [key, String(value)]),
    ),
    meals_per_day: 3,
  },
};
type Session = {
  member: Member | null;
  needsSetup: boolean;
  loading: boolean;
  error: string;
  restore: () => Promise<void>;
  finishSetup: () => void;
  setupJustCompleted?: boolean;
  logout: () => Promise<void>;
};
let mockSession: Session;
const mockAPI = jest.mocked(api);

function MockHome() {
  const nav = useNavigation<any>();
  return (
    <View>
      <Text>Dashboard fixture</Text>
      <Button
        title="Edit profile fixture"
        onPress={() => nav.navigate("Setup", { editing: true })}
      />
      <Button
        title="Log out fixture"
        onPress={() => void mockSession.logout()}
      />
    </View>
  );
}
function MockTrain() {
  return <Text>Programme fixture</Text>;
}
function MockSignIn() {
  return <Text>Sign in fixture</Text>;
}
function Harness({ returning = false }: { returning?: boolean }) {
  const [completed,setCompleted]=useState(false);
  const [needsSetup, setNeedsSetup] = useState(!returning);
  const [member, setMember] = useState<Member | null>({
    id: 1,
    username: "fixture",
    name: "Fixture",
  });
  mockSession = {
    member,
    needsSetup,
    loading: false,
    error: "",
    restore: async () => {},
    setupJustCompleted:completed,
    finishSetup: () => {setCompleted(true);setNeedsSetup(false);},
    logout: async () => {
      setMember(null);
      setNeedsSetup(false);
    },
  };
  return <Navigator />;
}
beforeEach(() => {
  jest.clearAllMocks();
  jest
    .mocked(SecureStore.getItemAsync)
    .mockResolvedValue(JSON.stringify(savedDraft));
  jest.mocked(SecureStore.setItemAsync).mockResolvedValue();
  jest.mocked(SecureStore.deleteItemAsync).mockResolvedValue();
  mockAPI.mockImplementation(async (path) => {
    if (path === "trainingCoach/profile") return coachingDefault as never;
    if (path === "mobile/setup" || path === "mobile/setup/complete")
      return { status: "complete" } as never;
    if (path === "userDetails") return { profile } as never;
    if (path === "nutritionPreferences")
      return {
        mode: "macros",
        target_calculation: { mode: "manual" },
        targets,
        meals_per_day: 3,
        effective_from: "2026-12-03",
      } as never;
    throw new Error(`Unexpected fixture request: ${path}`);
  });
});

test("a new user finishes setup without reusing a cached default duration", async () => {
  jest.mocked(SecureStore.getItemAsync).mockResolvedValue(JSON.stringify({
    ...savedDraft,
    draft: {
      ...savedDraft.draft,
      coaching: { ...savedDraft.draft.coaching, session_minutes: 45, weekly_minutes: 135 },
    },
  }));
  render(<Harness />);
  await screen.findByText("Your goal");
  fireEvent.press(await screen.findByText("Finish setup"));
  await waitFor(() =>
    expect(mockAPI).toHaveBeenCalledWith(
      "nutritionPreferences",
      expect.objectContaining({
        method: "PUT",
        body: expect.objectContaining({ targets }),
      }),
    ),
  );
  expect(await screen.findByText("Programme fixture")).toBeTruthy();
  expect(screen.queryByText("Ready when you are")).toBeNull();
  const coachingSave = mockAPI.mock.calls.find(([path, options]) =>
    path === "userDetails" && options?.method === "POST");
  expect(coachingSave?.[1]?.body).toHaveProperty("training_profile.available_days");
  expect(coachingSave?.[1]?.body).not.toHaveProperty("training_profile.session_minutes");
  expect(coachingSave?.[1]?.body).not.toHaveProperty("training_profile.weekly_minutes");
  expect(mockAPI).toHaveBeenCalledWith(
    "mobile/setup/complete",
    expect.objectContaining({ method: "POST" }),
  );
});

test("failed saving keeps setup open and displays a retryable error", async () => {
  const normal = mockAPI.getMockImplementation()!;
  mockAPI.mockImplementation(async (path, options) => {
    if (path === "nutritionPreferences" && options?.method === "PUT")
      throw new Error("Fixture connection failed");
    return normal(path, options);
  });
  render(<Harness />);
  await screen.findByText("Your goal");
  fireEvent.press(await screen.findByText("Finish setup"));
  await waitFor(() =>
    expect(
      screen.getAllByText("Fixture connection failed").length,
    ).toBeGreaterThan(0),
  );
  expect(screen.queryByText("Dashboard fixture")).toBeNull();
  expect(
    mockAPI.mock.calls.some(([path]) => path === "mobile/setup/complete"),
  ).toBe(false);
  mockAPI.mockImplementation(normal);
  fireEvent.press(screen.getByText("Finish setup"));
  expect(await screen.findByText("Programme fixture")).toBeTruthy();
});

test("automatic targets stay ready when moving from nutrition to the final review", async () => {
  jest.mocked(SecureStore.getItemAsync).mockResolvedValue(
    JSON.stringify({
      ...savedDraft,
      step: 4,
      draft: { ...savedDraft.draft, target_mode: "automatic" },
    }),
  );
  const normal = mockAPI.getMockImplementation()!;
  mockAPI.mockImplementation(async (path, options) => {
    if (path === "nutritionTargets/estimate")
      return { mode: "automatic", targets, calculation_weight_kg: 85 } as never;
    return normal(path, options);
  });
  render(<Harness />);
  await screen.findByText("How do you want to eat?");
  await waitFor(() =>
    expect(screen.getAllByText(/2,000/).length).toBeGreaterThan(0),
  );
  fireEvent.press(screen.getByText("Continue"));
  await screen.findByText("Ready when you are");
  fireEvent.press(screen.getByText("Finish setup"));
  expect(await screen.findByText("Programme fixture")).toBeTruthy();
  expect(
    mockAPI.mock.calls.filter(([path]) => path === "nutritionTargets/estimate"),
  ).toHaveLength(1);
  expect(mockAPI).toHaveBeenCalledWith(
    "nutritionPreferences",
    expect.objectContaining({
      method: "PUT",
      body: expect.objectContaining({ target_mode: "automatic" }),
    }),
  );
});

test("editing a returning user's profile returns to the app and logging out clears the app screens", async () => {
  render(<Harness returning />);
  fireEvent.press(await screen.findByText("Edit profile fixture"));
  await screen.findByRole("radio", { name: "Build muscle" });
  for (let index = 0; index < 5; index++) {
    const next = await screen.findByText("Continue");
    await waitFor(() =>
      expect(next.parent?.props.accessibilityState?.disabled).not.toBe(true),
    );
    fireEvent.press(next);
  }
  fireEvent.press(await screen.findByText("Save changes"));
  fireEvent.press(await screen.findByText("Log out fixture"));
  expect(await screen.findByText("Sign in fixture")).toBeTruthy();
  expect(screen.queryByText("Dashboard fixture")).toBeNull();
  expect(
    mockAPI.mock.calls.some(([path]) => path.startsWith("mobile/setup")),
  ).toBe(false);
});

test("setup waits for setup completion before opening the programme", async () => {
  const normal = mockAPI.getMockImplementation()!;
  let finish: ((value: unknown) => void) | undefined;
  mockAPI.mockImplementation(async (path, options) => {
    if (path === "mobile/setup/complete")
      return new Promise((resolve) => {
        finish = resolve;
      }) as never;
    return normal(path, options);
  });
  render(<Harness />);
  fireEvent.press(await screen.findByText("Finish setup"));
  await screen.findByText('PROFESSOR POCKETPT');
  expect(screen.queryByText("Dashboard fixture")).toBeNull();
  await waitFor(() => expect(finish).toBeDefined());
  finish!({ status: "complete" });
  expect(await screen.findByText("Programme fixture")).toBeTruthy();
});

test('generation failure stays on setup and succeeds after retry', async () => {
  const normal = mockAPI.getMockImplementation()!;
  mockAPI.mockImplementation(async (path, options) => {
    if (path === 'mobile/setup/complete') throw new Error('Could not finish your plans. Try again.');
    return normal(path, options);
  });
  render(<Harness />);
  fireEvent.press(await screen.findByText('Finish setup'));
  expect(await screen.findByText('Could not finish your plans. Try again.')).toBeTruthy();
  expect(screen.queryByText('Dashboard fixture')).toBeNull();
  mockAPI.mockImplementation(normal);
  fireEvent.press(screen.getByText('Finish setup'));
  expect(await screen.findByText('Programme fixture')).toBeTruthy();
});

test("onboarding enables all body-composition goals after Build muscle", async () => {
  jest.mocked(SecureStore.getItemAsync).mockResolvedValue(null);
  const normal=mockAPI.getMockImplementation()!;
  mockAPI.mockImplementation((path,options)=>path==="userDetails" && options?.method!=="POST"
    ? Promise.resolve({profile:null} as never) : normal(path,options));
  render(<Harness />);
  for(const goal of ["Build strength","Improve endurance","Hybrid training","General fitness"]){
    const option=await screen.findByRole("radio",{name:goal});
    expect(option.props.accessibilityState.disabled).toBe(true);
    fireEvent.press(option);
  }
  expect(screen.getAllByText("Coming soon")).toHaveLength(4);
  expect(screen.queryByRole("radio",{name:"Lose fat"})).toBeNull();
  fireEvent.press(screen.getByRole("radio",{name:"Build muscle"}));
  for(const goal of ["Lose fat","Maintain weight","Gain muscle mass","Body recomposition"]){
    fireEvent.press(screen.getByRole("radio",{name:goal}));
    expect(screen.getByRole("radio",{name:goal,checked:true})).toBeTruthy();
  }
  expect(screen.queryByText(/training readiness/i)).toBeNull();
});

test("a restored Strength draft requires an explicit training objective", async () => {
  jest.mocked(SecureStore.getItemAsync).mockResolvedValue(JSON.stringify({
    ...savedDraft,
    draft: {
      ...savedDraft.draft,
      profile: { ...profile, goal: 'increase_strength' },
      coaching: { ...coachingDefault, primary_goal: 'strength' },
    },
  }));
  render(<Harness />);
  expect((await screen.findByRole('radio', {name: 'Build muscle'})).props.accessibilityState.checked).toBe(false);
  expect(screen.queryByText('Finish setup')).toBeNull();
  expect(mockAPI.mock.calls.some(([path])=>path==='mobile/setup/complete')).toBe(false);
});
