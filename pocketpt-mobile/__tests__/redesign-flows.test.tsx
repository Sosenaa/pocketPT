import React, { useState } from "react";
import {
  fireEvent,
  render,
  screen,
  waitFor,
} from "@testing-library/react-native";
import { ExerciseSets } from "../src/ExerciseSets";
import { AddFoodScreen } from "../src/screens/FoodEntryScreens";
import { ShoppingScreen } from "../src/screens/MoreScreens";
import { api } from "../src/api";
import type { Exercise, ExerciseCompletion, Shopping } from "../src/types";
import type { ScreenProps } from "../src/navigation";

jest.mock("../src/api", () => ({
  api: jest.fn(),
  API_URL: "https://example.invalid",
}));
jest.mock("expo-font", () => ({ useFonts: () => [true, null] }));
jest.mock("expo-constants", () => ({ expoConfig: { version: "test" } }));
jest.mock("@expo/vector-icons/Ionicons", () => "Icon");
jest.mock("@react-native-community/datetimepicker", () => "DateTimePicker");
jest.mock(
  "react-native-safe-area-context",
  () => jest.requireActual("react-native-safe-area-context/jest/mock").default,
);
jest.mock("../src/navigation", () => ({ useNav: () => mockNav }));
jest.mock("../src/hooks", () => ({
  ...jest.requireActual("../src/hooks"),
  useResource: (path: string) => mockUseResource(path),
}));

const mockNav = { navigate: jest.fn(), goBack: jest.fn() };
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
function mockUseResource(path: string) {
  if (path !== "shoppingList")
    throw new Error(`Unexpected fixture resource: ${path}`);
  const [data, setData] = useState(shopping);
  return { data, setData, loading: false, error: "", refresh: jest.fn() };
}
beforeEach(() => jest.clearAllMocks());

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
