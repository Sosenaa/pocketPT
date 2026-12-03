"""Private label foods keyed by a validated GTIN, separate from provider data."""
import json
import re
import database
from tracking_dates import number

NUTRIENTS = ("energy_kcal", "protein_g", "carbohydrates_g", "fat_g")


def validate_product_barcode(code):
    if not isinstance(code, str) or len(code) not in (8, 12, 13, 14) or not re.fullmatch(r"[0-9]+", code):
        raise ValueError("Enter the 8, 12, 13 or 14 digits printed under the barcode.")
    checksum = sum(int(digit) * (3 if index % 2 == 0 else 1) for index, digit in enumerate(reversed(code[:-1])))
    if (checksum + int(code[-1])) % 10:
        raise ValueError("This barcode's check digit does not match. Check the numbers or scan again.")
    return code


def get_personal_food(user_id, code):
    validate_product_barcode(code)
    con = database.get_db_connection()
    try:
        row = con.execute("SELECT food_json FROM personal_barcode_foods WHERE user_id=? AND barcode=?",
                          (user_id, code.zfill(14))).fetchone()
        return json.loads(row["food_json"]) if row else None
    finally:
        con.close()


def save_personal_food(user_id, code, payload):
    validate_product_barcode(code)
    name, brand = payload.get("name"), payload.get("brand", "")
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 120:
        raise ValueError("Enter a food name between 1 and 120 characters.")
    if not isinstance(brand, str) or len(brand.strip()) > 120:
        raise ValueError("Keep the brand to 120 characters or fewer.")
    unit = payload.get("unit")
    if unit not in ("g", "ml"):
        raise ValueError("Choose whether the label values are per 100 g or per 100 ml.")
    nutrition = payload.get("nutrition")
    if not isinstance(nutrition, dict) or set(nutrition) != set(NUTRIENTS):
        raise ValueError("Enter calories and all three macros per 100 g or 100 ml from your label.")
    values = {key: number(nutrition[key], key) for key in NUTRIENTS}
    if any(value > (10000 if key == "energy_kcal" else 1000) for key, value in values.items()):
        raise ValueError("Check the label values: enter nutrition per 100, not for the entire pack.")
    serving_amount = payload.get("serving_amount")
    if serving_amount is not None:
        serving_amount = number(serving_amount, "serving size", minimum=.001)
        if serving_amount > 1000000:
            raise ValueError("Enter a smaller serving size.")
    food = {"id": code.zfill(14), "barcode": code, "name": name.strip(), "brand": brand.strip(),
            "source": "user_label", "source_url": "", "licence": "user_entered",
            "basis": {"amount": 100, "unit": unit}, "nutrition": values,
            "serving": {"amount": serving_amount, "unit": unit, "label": f"{serving_amount:g} {unit}"} if serving_amount else None,
            "can_log": True}
    con = database.get_db_connection()
    try:
        with con:
            con.execute("""INSERT INTO personal_barcode_foods(user_id,barcode,food_json) VALUES(?,?,?)
                ON CONFLICT(user_id,barcode) DO UPDATE SET food_json=excluded.food_json,updated_at=CURRENT_TIMESTAMP""",
                (user_id, code.zfill(14), json.dumps(food, allow_nan=False)))
        return food
    finally:
        con.close()
