import { useState } from "react";
import UiIcon from "./UiIcon";

const photos: Record<string, number> = {
  "breakfast-021": 1, "breakfast-035": 2, "lunch-001": 3, "lunch-031": 4,
  "dinner-021": 5, "dinner-022": 5, "snack-001": 1, "snack-002": 2,
};

export default function MealThumbnail({ catalogueId }: { catalogueId: string }) {
  const [failed, setFailed] = useState<string | null>(null);
  const file = String(photos[catalogueId] ?? 3).padStart(2, "0");
  return failed === catalogueId
    ? <span className="pt-meal-photo pt-photo-fallback" aria-hidden="true"><UiIcon name="utensils" size={30} /></span>
    : <img className="pt-meal-photo" src={`/meal-placeholders/meal-${file}.jpg`} alt="" aria-hidden="true"
        loading="lazy" width={95} height={78} onError={() => setFailed(catalogueId)} />;
}
