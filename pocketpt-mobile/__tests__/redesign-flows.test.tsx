import React, { useState } from "react";
import { Alert } from "react-native";
import {
  fireEvent,
  render,
  screen,
  waitFor,
} from "@testing-library/react-native";
import { ExerciseSets } from "../src/ExerciseSets";
import { CoachingProfileForm, coachingDefault } from "../src/CoachingProfileForm";
import { ReplaceExerciseScreen } from "../src/screens/PlanScreens";
import { FoodRows } from "../src/FoodRows";
import { AddFoodScreen, EditFoodScreen } from "../src/screens/FoodEntryScreens";
import { MoreScreen, ShoppingScreen } from "../src/screens/MoreScreens";
import { api, ApiError } from "../src/api";
import type { Exercise, ExerciseCompletion, Shopping } from "../src/types";
import type { FoodEntry } from "../src/types";
import type { ScreenProps } from "../src/navigation";

jest.mock("../src/api", () => ({
  ...jest.requireActual("../src/api"),
  api: jest.fn(),
  API_URL: "https://example.invalid",
}));
jest.mock("expo-font", () => ({ useFonts: () => [true, null] }));
jest.mock("expo-crypto", () => ({ randomUUID: () => 'test-native-request-id' }));
jest.mock("expo-constants", () => ({ expoConfig: { version: "test" } }));
jest.mock("@expo/vector-icons/Ionicons", () => "Icon");
jest.mock("@react-native-community/datetimepicker", () => "DateTimePicker");
jest.mock(
  "react-native-safe-area-context",
  () => jest.requireActual("react-native-safe-area-context/jest/mock").default,
);
jest.mock("../src/navigation", () => ({ useNav: () => mockNav }));
jest.mock("../src/session", () => ({ useSession: () => mockSession }));
jest.mock("../src/hooks", () => ({
  ...jest.requireActual("../src/hooks"),
  useResource: (path: string) => mockUseResource(path),
}));

const mockNav = { navigate: jest.fn(), goBack: jest.fn() };
const mockSession = { member: null, logout: jest.fn(), clearLocalSession: jest.fn() };
const exercise: Exercise = {
  exercise_id: 11,
  name: "Barbell squat",
  sets: "3",
  reps: "8–12",
};
const shopping: Shopping = {
  plan_id: null,
  plan_name: null,
  items: [
    {
      id: "custom:eggs",
      source: "custom",
      name: "Eggs",
      quantity: "1 box",
      measurement_state: "",
      in_basket: false,
    },
  ],
};
const datedShopping={...shopping,date:'2026-12-20',through:'2026-12-26',revision:'synthetic-range',
  items:[{...shopping.items[0],id:'dated:eggs',source:'plan' as const,grams:150,quantity:'150 g'}]};
function mockUseResource(path: string) {
  if (path === "nutritionPreferences" || path === "trainingCoach/profile")
    return { data: null, loading: false, error: "", refresh: jest.fn() };
  if (!path.startsWith("shoppingList?date="))
    throw new Error(`Unexpected fixture resource: ${path}`);
  const [data, setData] = useState(path==='shoppingList?date=2026-12-20'?datedShopping:shopping);
  return { data, setData, loading: false, error: "", refresh: jest.fn() };
}
beforeEach(() => jest.clearAllMocks());

test('offline logout asks before clearing device data and states that remote revocation is unconfirmed', async () => {
  mockSession.logout.mockRejectedValueOnce(new ApiError('Could not connect',0));
  const alert=jest.spyOn(Alert,'alert').mockImplementation(()=>{});
  try {
    render(<MoreScreen />);
    fireEvent.press(screen.getByRole('button',{name:'Log out'}));
    alert.mock.calls[0][2]?.[1]?.onPress?.();
    await waitFor(()=>expect(alert).toHaveBeenCalledTimes(2));
    expect(alert.mock.calls[1][1]).toMatch(/couldn't confirm that the server ended this session/);
    expect(mockSession.clearLocalSession).not.toHaveBeenCalled();
    alert.mock.calls[1][2]?.[1]?.onPress?.();
    await waitFor(()=>expect(mockSession.clearLocalSession).toHaveBeenCalledTimes(1));
  } finally {
    alert.mockRestore();
  }
});

test('session time is the only time input and stays consistent when training days change', () => {
  const changed = jest.fn();
  function Form() {
    const [value, setValue] = useState(coachingDefault);
    return <CoachingProfileForm value={value} onChange={next => { setValue(next); changed(next); }} />;
  }
  render(<Form />);
  expect(screen.queryByText(/Total training time/)).toBeNull();
  fireEvent.changeText(screen.getByLabelText('Time available per training day (minutes)'), '60');
  expect(changed).toHaveBeenLastCalledWith(expect.objectContaining({ session_minutes: 60, weekly_minutes: 180 }));
  fireEvent.press(screen.getByRole('button', { name: 'Fri' }));
  expect(changed).toHaveBeenLastCalledWith(expect.objectContaining({ session_minutes: 60, weekly_minutes: 120, available_days: ['Monday', 'Wednesday'] }));
});

test('exercise guidance is collapsed and replacement uses its own accessible icon', () => {
  const replace = jest.fn();
  const lift: Exercise = { ...exercise, prescription: { kind: 'resistance', instructions: 'Leave three reps in reserve.', targets: [{repeat: 1, reps_min: 5, reps_max: 5, load_kg: null, seconds: null, distance_m: null, rest_seconds: 120, effort: '3 RIR'}] } };
  render(<ExerciseSets exercise={lift} open onToggle={() => {}} disabled={false} error="" onSave={jest.fn()} onReload={() => {}} onReplace={replace} canReplace />);
  expect(screen.queryByText('Leave three reps in reserve.')).toBeNull();
  fireEvent.press(screen.getByRole('button', {name: 'Information for Barbell squat'}));
  expect(screen.getByText('Leave three reps in reserve.')).toBeTruthy();
  fireEvent.press(screen.getByRole('button', {name: 'Replace Barbell squat'}));
  expect(replace).toHaveBeenCalledTimes(1);
});

test('replacement saves selected date, source revision and equipment reason before returning', async () => {
  jest.mocked(api).mockResolvedValueOnce({ replaced: true });
  render(<ReplaceExerciseScreen {...({ route: {params: {date: '2026-12-06', exerciseId: 11, name: 'Barbell squat', revision: 2}}, navigation: mockNav } as unknown as ScreenProps<'ReplaceExercise'>)} />);
  fireEvent.changeText(screen.getByLabelText('What’s unavailable? (optional)'), 'Rack busy, dumbbells available');
  fireEvent.press(screen.getByRole('button', {name: 'Find a replacement'}));
  await waitFor(() => expect(mockNav.goBack).toHaveBeenCalled());
  expect(api).toHaveBeenCalledWith('trainingDiary/exercises/11/replace', expect.objectContaining({body: expect.objectContaining({date: '2026-12-06', replacement_revision: 2, reason: 'Rack busy, dumbbells available', request_id: expect.any(String)})}));
});

test('endurance targets stay separate from actual time and distance without an RPE input', async () => {
  const save = jest.fn().mockResolvedValue(undefined);
  const run: Exercise = { exercise_id: 22, name: 'Easy run', sets: '1', reps: '1200 seconds', prescription: {
    kind: 'running', instructions: 'Run at a conversational effort.', targets: [{ repeat: 1, reps_min: null, reps_max: null, load_kg: null, seconds: 1200, distance_m: null, rest_seconds: 0, effort: 'Easy' }],
  } };
  render(<ExerciseSets exercise={run} open onToggle={() => {}} disabled={false} error="" onSave={save} onReload={() => {}} />);
  expect(screen.getByLabelText('Easy run, set 1, seconds').props.value).toBe('');
  fireEvent.changeText(screen.getByLabelText('Easy run, set 1, seconds'), '1300');
  fireEvent.changeText(screen.getByLabelText('Easy run, set 1, distance in metres'), '3100');
  expect(screen.queryByText('RPE / 10')).toBeNull();
  fireEvent.press(screen.getByLabelText('Easy run, set 1 complete'));
  await waitFor(() => expect(save).toHaveBeenCalledWith([expect.objectContaining({ seconds: 1300, distance_m: 3100, rpe: null, weight: null, reps: null, completed: true })], 0));
});

test('different target reps are displayed per set without filling actual results', () => {
  const lift: Exercise = { ...exercise, prescription: { kind: 'resistance', instructions: 'Leave two reps in reserve.', targets: [12, 10, 8].map(n => ({repeat: 1, reps_min: n, reps_max: n, load_kg: null, seconds: null, distance_m: null, rest_seconds: 120, effort: '2 RIR'})) } };
  render(<ExerciseSets exercise={lift} open onToggle={() => {}} disabled={false} error="" onSave={jest.fn()} onReload={() => {}} />);
  fireEvent.press(screen.getByRole('button', {name: 'Information for Barbell squat'}));
  expect(screen.getByText(/Target 1: 12 reps/)).toBeTruthy();
  expect(screen.getByText(/Target 2: 10 reps/)).toBeTruthy();
  expect(screen.getByText(/Target 3: 8 reps/)).toBeTruthy();
  expect(screen.getByLabelText('Barbell squat, set 1, reps').props.value).toBe('');
});

test("food table keeps ingredient rows separate, starts proposals unticked and self-added food ticked", () => {
  const rows: FoodEntry[] = [
    {
      id: 0,
      reference: "plan:1:breakfast:0",
      kind: "planned_ingredient",
      name: "Banana",
      quantity: "100 g",
      occasion: "breakfast",
      slot_id: "breakfast",
      eaten: false,
      totals: {
        energy_kcal: 90,
        protein_g: 1,
        carbohydrates_g: 23,
        fat_g: 0.3,
      },
    },
    {
      id: 12,
      reference: "entry:12",
      kind: "searched_food",
      name: "Yoghurt",
      quantity: "150 g",
      occasion: "breakfast",
      slot_id: null,
      eaten: true,
      totals: {
        energy_kcal: 110,
        protein_g: 15,
        carbohydrates_g: 6,
        fat_g: 0.6,
      },
    },
  ];
  const toggle = jest.fn();
  const replace = jest.fn(), remove = jest.fn();
  render(
    <FoodRows
      rows={rows}
      busy={false}
      loading={false}
      canLog
      onAdd={() => {}}
      onEdit={() => {}}
      onToggle={toggle}
      onReplace={replace}
      onRemove={remove}
    />,
  );
  expect(
    screen.getByRole("checkbox", { name: "Banana, eaten" }).props
      .accessibilityState.checked,
  ).toBe(false);
  expect(
    screen.getByRole("checkbox", { name: "Yoghurt, eaten" }).props
      .accessibilityState.checked,
  ).toBe(true);
  expect(screen.getByText(/110 kcal.*P/)).toBeTruthy();
  expect(screen.queryByText("Log as eaten")).toBeNull();
  expect(screen.queryByText('Replace')).toBeNull();
  expect(screen.queryByText('Remove')).toBeNull();
  fireEvent.press(screen.getByRole("checkbox", { name: "Banana, eaten" }));
  expect(toggle).toHaveBeenCalledWith(rows[0]);
  fireEvent.press(screen.getByRole('button', { name: 'Replace Banana' }));
  expect(replace).toHaveBeenCalledWith(rows[0]);
  fireEvent.press(screen.getByRole('button', { name: 'Remove Yoghurt' }));
  expect(remove).toHaveBeenCalledWith(rows[1]);
});

test('replacement can choose search, scan or manual food while keeping the original untouched', () => {
  const replacement = { reference: 'plan:7:breakfast:0', expected_revision: 0, name: 'Banana' };
  render(<AddFoodScreen {...({ route: { params: {date: '2099-01-01', occasion: 'breakfast', replacement} }, navigation: mockNav } as unknown as ScreenProps<'AddFood'>)} />);
  fireEvent.press(screen.getByText('Search foods'));
  expect(mockNav.navigate).toHaveBeenCalledWith('Search', {date: '2099-01-01', occasion: 'breakfast', replacement});
  fireEvent.press(screen.getByText('Scan a barcode'));
  expect(mockNav.navigate).toHaveBeenCalledWith('Scan', {date: '2099-01-01', occasion: 'breakfast', replacement});
  fireEvent.press(screen.getByText('Enter manually'));
  expect(mockNav.navigate).toHaveBeenCalledWith('ManualFood', {date: '2099-01-01', occasion: 'breakfast', replacement});
  expect(api).not.toHaveBeenCalled();
});

test("individual sets preserve different loads/reps and only complete the checked row", async () => {
  const save = jest.fn(async () => undefined);
  render(
    <ExerciseSets
      exercise={exercise}
      open
      onToggle={() => {}}
      disabled={false}
      error=""
      onSave={save}
      onReload={() => {}}
    />,
  );
  fireEvent.changeText(
    screen.getByLabelText("Barbell squat, set 1, weight in kilograms"),
    "60",
  );
  fireEvent.changeText(
    screen.getByLabelText("Barbell squat, set 1, reps"),
    "12",
  );
  fireEvent.changeText(
    screen.getByLabelText("Barbell squat, set 2, weight in kilograms"),
    "65",
  );
  fireEvent.changeText(
    screen.getByLabelText("Barbell squat, set 2, reps"),
    "10",
  );
  fireEvent.press(
    screen.getByRole("checkbox", { name: "Barbell squat, set 1 complete" }),
  );
  await waitFor(() =>
    expect(save).toHaveBeenCalledWith(
      expect.arrayContaining([
        expect.objectContaining({ weight: 60, reps: 12, completed: true }),
        expect.objectContaining({ weight: 65, reps: 10, completed: false }),
        expect.objectContaining({ weight: null, reps: null, completed: false }),
      ]),
      0,
    ),
  );
});

test('Done points out missing reps and saves a tick after editable weight and reps are entered', async () => {
  const save = jest.fn(async rows => ({ exercise_id: 11, workout_id: 1, name: exercise.name, planned_sets: '3', planned_reps: '8–12', sets: rows, revision: 1 } as ExerciseCompletion));
  render(<ExerciseSets exercise={exercise} open onToggle={() => {}} disabled={false} error="" onSave={save} onReload={() => {}} />);
  expect(screen.getByLabelText('Barbell squat, set 1, reps').props.editable).toBe(true);
  expect(screen.queryByText('RPE / 10')).toBeNull();
  fireEvent.changeText(screen.getByLabelText('Barbell squat, set 1, weight in kilograms'), '60');
  fireEvent.press(screen.getByRole('checkbox', {name: 'Barbell squat, set 1 complete'}));
  expect(screen.getByText(/enter your completed reps/)).toBeTruthy();
  expect(save).not.toHaveBeenCalled();
  fireEvent.changeText(screen.getByLabelText('Barbell squat, set 1, reps'), '8');
  fireEvent.press(screen.getByRole('checkbox', {name: 'Barbell squat, set 1 complete'}));
  await waitFor(() => expect(screen.getByRole('checkbox', {name: 'Barbell squat, set 1 complete'}).props.accessibilityState.checked).toBe(true));
  expect(save).toHaveBeenCalledWith(expect.arrayContaining([expect.objectContaining({weight: 60, reps: 8, completed: true})]), 0);
});

test('failed training saves leave Done unticked and allow retry without losing entered results', async () => {
  const save = jest.fn().mockRejectedValueOnce(new Error('Connection failed'));
  render(<ExerciseSets exercise={exercise} open onToggle={() => {}} disabled={false} error="" onSave={save} onReload={() => {}} />);
  fireEvent.changeText(screen.getByLabelText('Barbell squat, set 1, weight in kilograms'), '0');
  fireEvent.changeText(screen.getByLabelText('Barbell squat, set 1, reps'), '12');
  fireEvent.press(screen.getByRole('checkbox', {name: 'Barbell squat, set 1 complete'}));
  expect(await screen.findByText('Connection failed')).toBeTruthy();
  expect(screen.getByRole('checkbox', {name: 'Barbell squat, set 1 complete'}).props.accessibilityState.checked).toBe(false);
  expect(screen.getByLabelText('Barbell squat, set 1, reps').props.value).toBe('12');
  expect(screen.getByRole('checkbox', {name: 'Barbell squat, set 1 complete'}).props.accessibilityState.disabled).toBe(false);
});

test('food editing accepts actual grams instead of a multiplier', async () => {
  jest.mocked(api).mockResolvedValueOnce({});
  const entry: FoodEntry = { id: 4, reference: 'entry:4', revision: 2, kind: 'planned_ingredient', name: 'Banana', quantity: '100 g', amount: 100, unit: 'g', occasion: 'breakfast', slot_id: 'breakfast', eaten: false, totals: {energy_kcal: 90, protein_g: 1, carbohydrates_g: 23, fat_g: .3} };
  render(<EditFoodScreen {...({route: {params: {date: '2026-12-06', entry}}, navigation: mockNav} as unknown as ScreenProps<'EditFood'>)} />);
  expect(screen.queryByText('Multiply this portion by')).toBeNull();
  fireEvent.changeText(screen.getByLabelText('Amount (g)'), '60');
  fireEvent.press(screen.getByRole('button', {name: 'Save changes'}));
  await waitFor(() => expect(mockNav.goBack).toHaveBeenCalled());
  expect(api).toHaveBeenCalledWith('foodDiary/ingredients', expect.objectContaining({body: expect.objectContaining({amount: 60, unit: 'g', expected_revision: 2})}));
});

test("dirty set edits keep their original revision when a newer server result arrives", async () => {
  const saved: ExerciseCompletion = {
    ...exercise,
    workout_id: 1,
    weight: null,
    reps: null,
    sets_completed: null,
    revision: 1,
    sets: Array.from({ length: 3 }, (_, index) => ({
      id: String(index),
      weight: 60,
      reps: 8,
      seconds: null,
      completed: false,
    })),
  };
  const save = jest.fn(async () => undefined);
  const props = {
    exercise,
    saved,
    open: true,
    onToggle: () => {},
    disabled: false,
    error: "",
    onSave: save,
    onReload: () => {},
  };
  const view = render(<ExerciseSets {...props} />);
  fireEvent.changeText(
    screen.getByLabelText("Barbell squat, set 1, reps"),
    "10",
  );
  view.rerender(<ExerciseSets {...props} saved={{ ...saved, revision: 2 }} />);
  expect(screen.getByLabelText("Barbell squat, set 1, reps").props.value).toBe(
    "10",
  );
  fireEvent.press(screen.getByText("Save changes"));
  await waitFor(() => expect(save).toHaveBeenCalledWith(expect.any(Array), 1));
  expect(screen.getByText("Reload saved sets")).toBeTruthy();
});

test("adding food from lunch carries its date and meal occasion into scanning", () => {
  const props = {
    route: { params: { date: "2026-11-26", occasion: "lunch" } },
    navigation: mockNav,
  } as unknown as ScreenProps<"AddFood">;
  render(<AddFoodScreen {...props} />);
  fireEvent.press(screen.getByText("Scan a barcode"));
  expect(mockNav.navigate).toHaveBeenCalledWith("Scan", {
    date: "2026-11-26",
    occasion: "lunch",
  });
});

test("shopping items move between the two views and can be returned to To buy", async () => {
  jest
    .mocked(api)
    .mockResolvedValueOnce({
      ...shopping,
      items: shopping.items.map((item) => ({ ...item, in_basket: true })),
    })
    .mockResolvedValueOnce(shopping);
  render(
    <ShoppingScreen
      {...({ navigation: mockNav } as unknown as ScreenProps<"Shopping">)}
    />,
  );
  fireEvent.press(screen.getByRole("checkbox", { name: "Eggs, 1 box" }));
  await waitFor(() =>
    expect(screen.queryByRole("checkbox", { name: "Eggs, 1 box" })).toBeNull(),
  );
  fireEvent.press(screen.getByText("In basket (1)"));
  fireEvent.press(await screen.findByRole("checkbox", { name: "Eggs, 1 box" }));
  await waitFor(() => expect(screen.getByText("To buy (1)")).toBeTruthy());
  fireEvent.press(screen.getByText("To buy (1)"));
  expect(
    await screen.findByRole("checkbox", { name: "Eggs, 1 box" }),
  ).toBeTruthy();
});

test("a failed basket save restores the item and shows a retryable error", async () => {
  jest
    .mocked(api)
    .mockRejectedValueOnce(new Error("Fixture connection failed"));
  render(
    <ShoppingScreen
      {...({ navigation: mockNav } as unknown as ScreenProps<"Shopping">)}
    />,
  );
  fireEvent.press(screen.getByRole("checkbox", { name: "Eggs, 1 box" }));
  expect(await screen.findByText("Fixture connection failed")).toBeTruthy();
  expect(screen.getByRole("checkbox", { name: "Eggs, 1 box" })).toBeTruthy();
});

test('shopping from a selected food date sends the matching range and revision on basket edits', async () => {
  jest.mocked(api).mockResolvedValueOnce(datedShopping);
  render(<ShoppingScreen {...({navigation:mockNav,route:{params:{date:'2026-12-20'}}} as unknown as ScreenProps<'Shopping'>)} />);
  fireEvent.press(screen.getByRole('checkbox',{name:'Eggs, 150 g'}));
  await waitFor(()=>expect(api).toHaveBeenCalledWith('shoppingList/items/dated%3Aeggs?date=2026-12-20',
    expect.objectContaining({method:'PATCH',body:expect.objectContaining({revision:'synthetic-range',in_basket:true})})));
});
