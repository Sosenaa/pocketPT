import { useFonts } from "expo-font";
import { Inter_400Regular } from "@expo-google-fonts/inter/400Regular";
import { Inter_500Medium } from "@expo-google-fonts/inter/500Medium";
import { Inter_600SemiBold } from "@expo-google-fonts/inter/600SemiBold";
import { Inter_700Bold } from "@expo-google-fonts/inter/700Bold";
import { DarkTheme, NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import { createBottomTabNavigator } from "@react-navigation/bottom-tabs";
import {
  SafeAreaProvider,
  useSafeAreaInsets,
} from "react-native-safe-area-context";
import { StatusBar } from "expo-status-bar";
import { SessionProvider, useSession } from "./src/session";
import type { RootStack, Tabs } from "./src/navigation";
import { Icon, Loader, Screen, Txt, c, font, type IconName } from "./src/ui";
import { LoginScreen, RegisterScreen } from "./src/screens/AuthScreens";
import {AccountPrivacyScreen} from './src/screens/AccountPrivacyScreen';
import SetupScreen from "./src/screens/SetupScreen";
import TrainingPreferencesScreen from "./src/screens/TrainingPreferencesScreen";
import NotificationSettings from './src/screens/NotificationSettings';
import { WeightScreen } from "./src/screens/WeightScreen";
import { WeighInSettings } from "./src/screens/WeighInSettings";
import { AddFoodScreen, EditFoodScreen } from "./src/screens/FoodEntryScreens";
import { HomeScreen, DiaryScreen } from "./src/screens/DiaryScreens";
import {
  SearchScreen,
  ScanScreen,
  FoodDetailScreen,
  ManualFoodScreen,
} from "./src/screens/FoodScreens";
import {
  MealPlanScreen,
  TrainScreen,
  LogExerciseScreen,
  ReplaceExerciseScreen,
} from "./src/screens/PlanScreens";
import {
  ProgressScreen,
  CheckinScreen,
} from "./src/screens/ProgressScreens";
import {
  MoreScreen,
  ShoppingScreen,
  AboutScreen,
} from "./src/screens/MoreScreens";
const Stack = createNativeStackNavigator<RootStack>(),
  Tab = createBottomTabNavigator<Tabs>();
const icons: Record<keyof Tabs, IconName> = {
  Home: "home-outline",
  Food: "restaurant-outline",
  Train: "barbell-outline",
  Progress: "trending-up-outline",
  More: "grid-outline",
};
function MainTabs() {
  const insets = useSafeAreaInsets();
  const {setupJustCompleted}=useSession();
  return (
    <Tab.Navigator
      initialRouteName={setupJustCompleted?"Train":"Home"}
      backBehavior="history"
      screenOptions={({ route }) => ({
        headerShown: false,
        tabBarHideOnKeyboard: true,
        tabBarActiveTintColor: c.lime,
        tabBarInactiveTintColor: c.muted,
        tabBarStyle: {
          backgroundColor: c.bg,
          borderTopColor: c.line,
          height: 64 + Math.max(insets.bottom, 8),
          paddingTop: 8,
          paddingBottom: Math.max(insets.bottom, 8),
        },
        tabBarLabelStyle: { fontFamily: font.medium, fontSize: 11 },
        tabBarIcon: ({ color, focused }) => (
          <Icon
            name={
              route.name === "More"
                ? "ellipsis-horizontal"
                : focused && route.name === "Home"
                  ? "home"
                  : icons[route.name]
            }
            color={color}
            size={25}
          />
        ),
      })}
    >
      <Tab.Screen name="Home" component={HomeScreen} />
      <Tab.Screen name="Food" component={DiaryScreen} />
      <Tab.Screen name="Train" component={TrainScreen} />
      <Tab.Screen name="Progress" component={ProgressScreen} />
      <Tab.Screen name="More" component={MoreScreen} />
    </Tab.Navigator>
  );
}
export function Navigator() {
  const session = useSession();
  if (session.loading || session.error)
    return (
      <Screen title="PocketPT">
        <Loader
          loading={session.loading}
          error={session.error}
          retry={() => void session.restore()}
        />
        {session.loading && <Txt muted>Connecting to your account…</Txt>}
      </Screen>
    );
  return (
    <NavigationContainer
      theme={{
        ...DarkTheme,
        colors: {
          ...DarkTheme.colors,
          primary: c.lime,
          background: c.bg,
          card: c.bg,
          text: c.text,
          border: c.line,
        },
      }}
    >
      <Stack.Navigator
        screenOptions={{
          headerShown: false,
          contentStyle: { backgroundColor: c.bg },
          animation: "slide_from_right",
        }}
      >
        <Stack.Group
          navigationKey={
            !session.member
              ? "guest"
              : `${session.member.id}-${session.needsSetup ? "onboarding" : "app"}`
          }
        >
          {!session.member ? (
            <>
              <Stack.Screen name="Login" component={LoginScreen} />
              <Stack.Screen name="Register" component={RegisterScreen} />
            </>
          ) : session.needsSetup ? (
            <Stack.Screen
              name="Setup"
              component={SetupScreen}
              options={{ gestureEnabled: false }}
            />
          ) : (
            <>
              <Stack.Screen name="Main" component={MainTabs} />
              <Stack.Screen name="TrainingPreferences" component={TrainingPreferencesScreen} />
              <Stack.Screen
                name="Setup"
                component={SetupScreen}
                options={{ gestureEnabled: false }}
              />
              <Stack.Screen name="Search" component={SearchScreen} />
              <Stack.Screen name="AddFood" component={AddFoodScreen} />
              <Stack.Screen name="EditFood" component={EditFoodScreen} />
              <Stack.Screen
                name="WeighInSettings"
                component={WeighInSettings}
              />
              <Stack.Screen name="Scan" component={ScanScreen} />
              <Stack.Screen name="FoodDetail" component={FoodDetailScreen} />
              <Stack.Screen name="ManualFood" component={ManualFoodScreen} />
              <Stack.Screen name="MealPlan" component={MealPlanScreen} />
              <Stack.Screen name="Shopping" component={ShoppingScreen} />
              <Stack.Screen name="LogExercise" component={LogExerciseScreen} />
              <Stack.Screen name="Checkin" component={CheckinScreen} />
              <Stack.Screen name="ReplaceExercise" component={ReplaceExerciseScreen} />
              <Stack.Screen name="About" component={AboutScreen} />
              <Stack.Screen name="AccountPrivacy" component={AccountPrivacyScreen} />
              <Stack.Screen name="Notifications" component={NotificationSettings} />
              <Stack.Screen
                name="LogWeight"
                component={WeightScreen}
                options={{ presentation: "modal" }}
              />
            </>
          )}
        </Stack.Group>
      </Stack.Navigator>
    </NavigationContainer>
  );
}
export default function App() {
  const [loaded, error] = useFonts({
    Inter_400Regular,
    Inter_500Medium,
    Inter_600SemiBold,
    Inter_700Bold,
  });
  return (
    <SafeAreaProvider>
      <StatusBar style="light" backgroundColor={c.bg} />
      {loaded || error ? (
        <SessionProvider>
          <Navigator />
        </SessionProvider>
      ) : (
        <Screen title="PocketPT">
          <Loader loading error="" retry={() => {}} />
        </Screen>
      )}
    </SafeAreaProvider>
  );
}
