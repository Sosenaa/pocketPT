import { View } from "react-native";
import Svg, {
  Circle,
  Defs,
  G,
  LinearGradient,
  Path,
  Stop,
} from "react-native-svg";
import { c, Txt } from "./ui";

type Muscle =
  | "chest"
  | "back"
  | "shoulders"
  | "biceps"
  | "triceps"
  | "core"
  | "quads"
  | "glutes"
  | "hamstrings"
  | "calves";
// Coarse display groups derived from the reviewed backend/exercise_catalogue.py
// primary and supporting muscle mappings (not measured activation).
const rules: [RegExp, Muscle[]][] = [
  [/romanian|stiff.?leg|good morning|\brdl\b/i, ["hamstrings", "glutes"]],
  [/deadlift/i, ["hamstrings", "glutes", "quads", "back"]],
  [/squat|lunge|leg press|step.?up|split squat/i, ["quads", "glutes"]],
  [/hip thrust|glute bridge|kickback/i, ["glutes"]],
  [/leg curl|hamstring curl/i, ["hamstrings"]],
  [/leg extension/i, ["quads"]],
  [/calf|calves/i, ["calves"]],
  [/pike push.?up/i, ["shoulders", "triceps"]],
  [/rear.?delt|reverse fly|face pull/i, ["shoulders", "back"]],
  [
    /bench press|chest press|floor press|incline (?:barbell |dumbbell |db )?press|push.?up|press.?up|dip/i,
    ["chest", "shoulders", "triceps"],
  ],
  [/shoulder press|overhead press|military press/i, ["shoulders", "triceps"]],
  [/lateral raise|front raise/i, ["shoulders"]],
  [/fly|pec deck/i, ["chest"]],
  [/upright row/i, ["shoulders"]],
  [/row|pull.?down|pull.?up|chin.?up/i, ["back", "biceps"]],
  [/tricep|pushdown|skull.?crusher/i, ["triceps"]],
  [/bicep|\bcurl\b|curls/i, ["biceps"]],
  [/plank|crunch|sit.?up|ab wheel|leg raise|russian twist|dead bug/i, ["core"]],
];
const labels: Record<Muscle, string> = {
  chest: "Chest",
  back: "Back",
  shoulders: "Shoulders",
  biceps: "Biceps",
  triceps: "Triceps",
  core: "Core",
  quads: "Quads",
  glutes: "Glutes",
  hamstrings: "Hamstrings",
  calves: "Calves",
};
const outline =
  "M37 26 L35 33 Q25 34 22 44 L14 70 L12 92 L17 94 L22 73 L29 55 L31 80 L28 99 L29 121 L33 148 L30 171 L40 171 L43 146 L44 120 L47 105 L50 120 L51 146 L54 171 L64 171 L61 148 L65 121 L66 99 L63 80 L65 55 L72 73 L77 94 L82 92 L80 70 L72 44 Q69 34 59 33 L57 26 Z";
const front: [Muscle, string][] = [
  [
    "shoulders",
    "M25 39 Q29 34 36 36 L34 48 L25 51 Z M58 36 Q65 34 69 39 L69 51 L60 48 Z",
  ],
  [
    "chest",
    "M35 38 Q40 34 46 39 L46 56 Q37 58 32 50 Z M48 39 Q54 34 59 38 L62 50 Q57 58 48 56 Z",
  ],
  [
    "biceps",
    "M24 52 L30 48 L29 65 L23 73 L20 70 Z M64 48 L70 52 L74 70 L71 73 L65 65 Z",
  ],
  [
    "core",
    "M36 59 L46 61 L46 69 L35 69 Z M48 61 L58 59 L59 69 L48 69 Z M35 72 L46 72 L46 80 L36 80 Z M48 72 L59 72 L58 80 L48 80 Z M37 83 L46 83 L46 92 L40 96 Z M48 83 L57 83 L54 96 L48 92 Z",
  ],
  [
    "quads",
    "M31 100 Q37 96 43 102 L41 121 L37 136 L33 135 L30 117 Z M51 102 Q57 96 63 100 L64 117 L61 135 L57 136 L53 121 Z",
  ],
  [
    "calves",
    "M34 141 L41 141 L39 157 L35 163 L33 155 Z M53 141 L60 141 L61 155 L57 163 L55 157 Z",
  ],
];
const back: [Muscle, string][] = [
  [
    "shoulders",
    "M24 40 Q28 34 36 36 L33 48 L25 51 Z M58 36 Q66 34 70 40 L69 51 L61 48 Z",
  ],
  [
    "back",
    "M36 36 L46 40 L46 59 L34 54 Z M48 40 L58 36 L60 54 L48 59 Z M34 58 L46 62 L45 81 L39 89 L33 77 Z M48 62 L60 58 L61 77 L55 89 L49 81 Z",
  ],
  [
    "triceps",
    "M25 52 L31 48 L29 65 L23 73 L20 69 Z M63 48 L69 52 L74 69 L71 73 L65 65 Z",
  ],
  [
    "glutes",
    "M32 91 Q39 85 46 92 L46 107 Q35 113 30 104 Z M48 92 Q55 85 62 91 L64 104 Q59 113 48 107 Z",
  ],
  [
    "hamstrings",
    "M30 110 L43 112 L41 127 L38 138 L33 135 Z M51 112 L64 110 L61 135 L56 138 L53 127 Z",
  ],
  [
    "calves",
    "M33 142 Q37 137 41 142 L40 155 L35 163 L32 156 Z M53 142 Q57 137 61 142 L62 156 L57 163 L54 155 Z",
  ],
];

export function MuscleMap({ exercises }: { exercises: { name: string }[] }) {
  const active = new Set<Muscle>();
  let unmapped = 0;
  for (const exercise of exercises) {
    const matched = rules.find(([pattern]) => pattern.test(exercise.name));
    if (matched) matched[1].forEach((group) => active.add(group));
    else unmapped++;
  }
  const names = [...active].map((group) => labels[group]);
  return (
    <View
      style={{ width: 154, gap: 4 }}
      accessibilityLabel={
        names.length
          ? `Muscles targeted: ${names.join(", ")}`
          : "Muscle map unavailable for this session"
      }
    >
      <Svg width={154} height={165} viewBox="0 0 190 185">
        <Defs>
          <LinearGradient id="body" x1="0" x2="1">
            <Stop offset="0" stopColor="#252b24" />
            <Stop offset=".5" stopColor="#62685e" />
            <Stop offset="1" stopColor="#30362c" />
          </LinearGradient>
        </Defs>
        {[front, back].map((regions, index) => (
          <G key={index} transform={`translate(${index * 95},0)`}>
            <Circle
              cx={47}
              cy={16}
              r={10}
              fill="url(#body)"
              stroke="#7a8271"
              strokeWidth={0.7}
            />
            <Path
              d={outline}
              fill="url(#body)"
              stroke="#7a8271"
              strokeWidth={0.7}
            />
            {regions.map(([muscle, path]) => (
              <Path
                key={muscle}
                d={path}
                fill={active.has(muscle) ? c.lime : "#41483b"}
                stroke="#171e13"
                strokeWidth={0.9}
              />
            ))}
          </G>
        ))}
      </Svg>
      <Txt muted size={10} style={{ textAlign: "center" }}>
        Front Back
      </Txt>
      <Txt muted size={10} style={{ textAlign: "center" }}>
        {names.length ? names.join(" · ") : "No muscle map available"}
      </Txt>
      {!!unmapped && !!names.length && (
        <Txt muted size={10} style={{ textAlign: "center" }}>
          Some exercise targets aren’t mapped yet.
        </Txt>
      )}
    </View>
  );
}
