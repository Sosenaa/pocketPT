# PocketPT Android preview

Native Expo SDK 54 / React Native app, connected to the existing PocketPT backend.

## Screens and behaviour

- Home, Food, Train, Progress and More bottom tabs.
- Image-led training cards, compact food/exercise rows, nutrition rings and a functional week strip. Food and equipment photos are illustrative; displayed nutrition and training totals come from saved logs.
- Home shows the scanner inside Today’s nutrition, without a greeting or quick-action row. Log weight appears only when the user’s weekly/monthly weigh-in schedule is due; Progress keeps manual weigh-ins available.
- Six short setup screens: goal, body details, activity, equipment, nutrition and review. New-account setup drafts are stored on the device; passwords are never stored.
- Macros-only or suggested-meal mode, calculated or manual targets. Target changes are dated; earlier diary entries and frozen targets remain intact.
- UK CoFID search, UK-listed Open Food Facts products, native barcode scanning, private reusable pack labels and measured portions. Food is counted only after logging it.
- Food is grouped into Breakfast, Lunch, Dinner and Snacks, with eaten nutrition totals and occasion-specific add actions. Scans, searches and manual entries retain the selected date and occasion; logged portions can be edited. Suggested meals stay planned until logged. Legacy unassigned entries stay visible.
- Training shows an illustrative muscle diagram and plain per-set load/reps/time tables. Only checked sets contribute measured volume; partial sessions persist without becoming completed workouts. Stale edits are rejected rather than overwriting newer records.
- Weigh-ins, 7/30/90-day progress, weekly check-ins and reviewed temporary training adjustments.
- Workout streaks count consecutive scheduled sessions, skipping rest days. Macro streaks require an explicitly finished food day and all four targets within 10%; food edits reopen the day. Strength compares actual loads at matching reps within the selected period.
- Shopping has To buy / In basket views: checking moves an item immediately, unchecking returns it, and failed saves restore it. Custom items remain supported.
- Encrypted device token storage via SecureStore, server-side revocation on logout, foreground refresh and date rollover. An internet connection is required.

## Run locally

Preview 0.2.1 (Android version code 4): generated meals are individual ingredient rows with right-aligned occasion totals and tick-only eaten controls. Generated rows start unticked; scanned, searched and manually added food starts ticked. Unticking keeps the row while removing its nutrition from eaten totals. Each portion can be edited independently; older combined meal snapshots retain their saved totals when split. Food and Suggested meals share this layout. Technical data-source explanations are removed from search/logging; acknowledgements remain in About.

The scanner opens the camera directly after normal OS permission. Its 10-second scan timer starts when the camera is ready, runs only while focused/active, and offers Scan again or Enter barcode on timeout. Camera/permission failures offer manual entry immediately; scanning stops on detection, blur or background. Product confirmation retains the selected date/occasion and requires a portion before adding. Help is available in About.

New-account Finish setup now saves details/targets and prepares training plus optional meals before opening Home. Macros-only mode creates training without a diet. Server-side setup state survives login/restart; retries reuse successful plans and reject simultaneous preparation. Returning profile edits preserve existing plans. The matching backend must be deployed before a future APK update; health includes `ingredient_food_diary` and `automatic_setup`. Google sign-in is deferred.

The repository-root `gunicorn.conf.py` allows 120 seconds per worker request so the existing 45-second AI deadline and starter-meal preparation can finish. It is excluded from frontend and native uploads.

From this directory:

```powershell
npm ci
npm start
```

The public API base defaults to `https://pocketpt.onrender.com`. To use a development server, set `EXPO_PUBLIC_API_BASE_URL` before starting Expo. That value is public and embedded in the app; never put secrets in an `EXPO_PUBLIC_` variable. Clear Metro's cache after changing the base URL (`npx expo start --clear`).

```powershell
npm run typecheck
npm test
npx expo-doctor
npx expo export --platform android --clear
```

## Android test APK

`eas.json` uses the `preview` profile: internal distribution, release APK, no development server required. Android identity: `com.sosenaa.pocketpt`. Expo owns the signing credentials under the signed-in account.

```powershell
npx --yes eas-cli@28 login
npx --yes eas-cli@28 init
npm run build:android
```

The repository-root `.easignore` uploads only the native app's code, selected configuration and assets. It excludes backend code, local databases, environment files, test exports and credentials. Inspect the archive before the first upload:

```powershell
npx --yes eas-cli@28 build:inspect --platform android --profile preview --stage archive --output dist/archive-check
```

Install the resulting APK through the Expo download link on Android. Camera permission is requested when opening the scanner; microphone, media-library and storage permissions are blocked. Camera decoding and hardware-specific keyboard/back behaviour must be checked on the phone.

## Isolated UI preview

This uses a fresh disposable database and simulated AI output, without production accounts or paid model requests:

```powershell
$env:EXPO_PUBLIC_API_BASE_URL='http://127.0.0.1:5003'
npx expo export --platform web --output-dir dist/qa --clear
Remove-Item Env:EXPO_PUBLIC_API_BASE_URL
```

Then, from the repository root:

```powershell
.\backend\.venv\Scripts\python.exe -B backend/mobile_preview.py
```

Open `http://127.0.0.1:5003`. Disposable fixture login: `mobile_test` / `PocketPT-Mobile-Test1!`. This preview checks UI and API integration; it does not substitute for camera and native-device testing.

Use `--port 5004` and export with the matching API URL if port 5003 is occupied. The fixture includes a meal plan, dated weights, food logs and a deterministic barcode product; all writes remain isolated.

## Branding and data

The original logo remains at `assets/Logo_with_black_background.png`. `assets/pocketpt-icon.png` was adapted with the built-in image-generation tool, using this prompt: “Preserve the distinctive lime stylized P symbol; remove the wordmark; centre it on a black square within the central 60%, with safe margins for Android circular masking; no redesign, shadows or additional marks.”

Six generated food/training photos and their original prompts are documented in [assets/visuals/README.md](assets/visuals/README.md).

Preview 0.1.1 (Android version code 2) resets shared navigation screens after first-time setup, keeps automatic target estimates ready on the final review, and shows save failures beside Finish setup. Four navigation/form tests cover first setup, automatic estimates, save retry and returning-user edit/logout. UI integration was checked against an isolated local backend at 390×844 and 760×844; native navigation still needs confirmation on the installed Android update.

Preview 0.2.0 (Android version code 3) implements the agreed Home, Food, Training, Progress and Shopping layouts. Validation: 151 backend tests, nine native component/navigation tests, TypeScript and the browser production build. Isolated UI checks at 320×760, 390×844 and 760×844 covered planned intake, scanned-food occasion/portion, food edits, different loads/reps per set, reload persistence, weigh-in scheduling and shopping moves/custom items. Camera decoding and native keyboard/back interactions still require device testing. Deploy the matching backend before installing this APK; `/api/health` lists `meal_occasions`, `individual_sets` and `progress_streaks` when ready.

CoFID reference data is attributed under the Open Government Licence v3.0. Branded products are attributed to Open Food Facts contributors under ODbL. Attribution is shown in food details and About. Check product nutrition against the label; incomplete values are never treated as zero. Dietary restrictions/allergen filtering and calorie-burn estimates are not implemented.
