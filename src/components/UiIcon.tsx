import type { ReactNode } from "react";

const paths = {
  check: <path d="m5 12 4 4L19 6" />,
  plus: <path d="M12 5v14M5 12h14" />,
  trash: <><path d="M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15M10 10v7m4-7v7" /></>,
  home: <><path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1Z" /></>,
  dumbbell: <><path d="M6 5v14M3 8v8M18 5v14M21 8v8M6 12h12" /></>,
  utensils: <><path d="M5 3v6m3-6v6M2 3v6a3 3 0 0 0 6 0M5 12v9M17 3c-3 4-3 9 0 9h2M19 3v18" /></>,
  bag: <><path d="M5 7h14l2 14H3L5 7Z" /><path d="M8 7V6a4 4 0 0 1 8 0v1" /></>,
  user: <><circle cx="12" cy="8" r="4" /><path d="M4 21v-2a8 8 0 0 1 16 0v2" /></>,
  scale: <><path d="m7 5-4 15h18L17 5H7Z" /><path d="M9 5V4a3 3 0 0 1 6 0v1" /></>,
  chart: <><path d="M4 21V13h4v8M10 21V8h4v13M16 21V3h4v18" /></>,
  calendar: <><rect x="3" y="5" width="18" height="16" rx="2" /><path d="M7 3v5m10-5v5M3 11h18" /></>,
  target: <><circle cx="11" cy="13" r="8" /><circle cx="11" cy="13" r="4" /><path d="m11 13 9-10m-4 0h4v4" /></>,
  chevron: <path d="m9 5 7 7-7 7" />,
  arrow: <><path d="M4 12h16m-6-6 6 6-6 6" /></>,
  play: <path d="m9 5 10 7-10 7V5Z" />,
  clock: <><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></>,
  rest: <><path d="M4 5h7l-7 8h7m3-10h6l-6 6h6M9 16h7l-7 5h7" /></>,
  logout: <><path d="M9 4H4v16h5m-1-8h13m-5-5 5 5-5 5" /></>,
  menu: <path d="M4 6h16M4 12h16M4 18h16" />,
  close: <path d="m5 5 14 14M19 5 5 19" />,
  refresh: <><path d="M20 7v5h-5M4 17v-5h5" /><path d="M6 6a8 8 0 0 1 13 3l1 3M4 12l1 3a8 8 0 0 0 13 3" /></>,
  edit: <><path d="m15 3 6 6-11 11-7 1 1-7L15 3Z" /><path d="m12 6 6 6M4 14l6 6" /></>,
  settings: <><circle cx="12" cy="12" r="4" /><path d="M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2" /></>,
} satisfies Record<string, ReactNode>;

export type UiIconName = keyof typeof paths;

export default function UiIcon({ name, size = 22, className = "" }: {
  name: UiIconName; size?: number; className?: string;
}) {
  return <svg width={size} height={size} viewBox="0 0 24 24" fill="none"
    stroke="currentColor" strokeWidth="1.65" strokeLinecap="round" strokeLinejoin="round"
    className={className} aria-hidden="true" focusable="false">{paths[name]}</svg>;
}
