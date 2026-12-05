import React from "react";
import { AppState } from "react-native";
import { act, fireEvent, render, screen } from "@testing-library/react-native";
import { ScanScreen } from "../src/screens/FoodScreens";
import type { ScreenProps } from "../src/navigation";

let mockFocused = true;
let mockPermission = { granted: true, canAskAgain: true, status: "granted" };
const mockRequest = jest.fn();
jest.mock("expo-camera", () => {
  const MockView = require("react-native").View;
  return {
    CameraView: (props: any) => <MockView {...props} />,
    useCameraPermissions: () => [mockPermission, mockRequest],
  };
});
jest.mock("@react-navigation/native", () => ({
  ...jest.requireActual("@react-navigation/native"),
  useIsFocused: () => mockFocused,
}));
jest.mock("@expo/vector-icons/Ionicons", () => "Icon");
jest.mock("@react-native-community/datetimepicker", () => "DateTimePicker");
jest.mock(
  "react-native-safe-area-context",
  () => jest.requireActual("react-native-safe-area-context/jest/mock").default,
);

const navigation = { replace: jest.fn(), goBack: jest.fn() };
const props = {
  route: { params: { date: "2026-12-05", occasion: "lunch" } },
  navigation,
} as unknown as ScreenProps<"Scan">;
beforeEach(() => {
  AppState.currentState = "active";
  jest.useFakeTimers();
  jest.clearAllMocks();
  mockFocused = true;
  mockPermission = { granted: true, canAskAgain: true, status: "granted" };
});
afterEach(() => jest.useRealTimers());

test("opens camera directly; fallback appears ten seconds after camera is ready; scan again restarts", async () => {
  render(<ScanScreen {...props} />);
  await act(async () => {});
  expect(screen.queryByText("Scan your food")).toBeNull();
  expect(screen.queryByText("Enter barcode")).toBeNull();
  act(() => jest.advanceTimersByTime(15000));
  expect(screen.getByTestId("barcode-camera")).toBeTruthy(); // Permission/mount time is not scan time.
  fireEvent(screen.getByTestId("barcode-camera"), "cameraReady");
  act(() => jest.advanceTimersByTime(9999));
  expect(screen.queryByText("Scan again")).toBeNull();
  act(() => jest.advanceTimersByTime(1));
  expect(screen.queryByTestId("barcode-camera")).toBeNull();
  expect(screen.getByText("Enter barcode")).toBeTruthy();
  fireEvent.press(screen.getByText("Scan again"));
  await act(async () => {});
  expect(screen.getByTestId("barcode-camera")).toBeTruthy();
  fireEvent(screen.getByTestId("barcode-camera"), "cameraReady");
  act(() => jest.advanceTimersByTime(10000));
  expect(screen.getByText("Enter barcode")).toBeTruthy();
});

test("valid barcode navigates once, retaining diary date and meal occasion", async () => {
  render(<ScanScreen {...props} />);
  await act(async () => {});
  const camera = screen.getByTestId("barcode-camera");
  fireEvent(camera, "barcodeScanned", { data: "123" });
  expect(navigation.replace).not.toHaveBeenCalled();
  fireEvent(camera, "barcodeScanned", { data: "5057753940317" });
  expect(navigation.replace).toHaveBeenCalledTimes(1);
  expect(navigation.replace).toHaveBeenCalledWith("FoodDetail", {
    date: "2026-12-05",
    occasion: "lunch",
    barcode: "5057753940317",
  });
  act(() => jest.advanceTimersByTime(10000));
  expect(navigation.replace).toHaveBeenCalledTimes(1);
});

test("permission denial offers manual barcode immediately, without waiting ten seconds", async () => {
  mockPermission = { granted: false, canAskAgain: true, status: "denied" };
  mockRequest.mockResolvedValue(mockPermission);
  render(<ScanScreen {...props} />);
  await act(async () => {});
  expect(mockRequest).toHaveBeenCalledTimes(1);
  expect(screen.getByLabelText("Barcode digits")).toBeTruthy();
  expect(screen.queryByTestId("barcode-camera")).toBeNull();
  fireEvent.changeText(
    screen.getByLabelText("Barcode digits"),
    "5057753940317",
  );
  fireEvent.press(screen.getByText("Find product"));
  expect(navigation.replace).toHaveBeenCalledTimes(1);
});

test("unfocused screen unmounts camera and cancels its timeout", async () => {
  const view = render(<ScanScreen {...props} />);
  await act(async () => {});
  fireEvent(screen.getByTestId("barcode-camera"), "cameraReady");
  mockFocused = false;
  view.rerender(<ScanScreen {...props} />);
  act(() => jest.advanceTimersByTime(10000));
  expect(screen.queryByTestId("barcode-camera")).toBeNull();
  expect(screen.queryByText("Enter barcode")).toBeNull();
});
