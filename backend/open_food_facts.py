"""UK-only Open Food Facts reads. No credentials or bulk product database required."""
from collections import OrderedDict, deque
from copy import deepcopy
import math
import re
from threading import Lock
from time import monotonic

import httpx
from flask import current_app
from itsdangerous import BadData, URLSafeTimedSerializer

UK = "en:united-kingdom"
HEADERS = {"User-Agent": "PocketPT/0.1 (https://github.com/Sosenaa/pocketPT)"}
FIELDS = "code,product_name,product_name_en,brands,countries_tags,nutriments,nutrition_data_per,serving_size,serving_quantity,serving_quantity_unit,no_nutrition,misc_tags"
MACROS = {"energy_kcal": "energy-kcal", "protein_g": "proteins", "carbohydrates_g": "carbohydrates", "fat_g": "fat"}
_lock = Lock()
_cache = OrderedDict()
_requests = {"search": deque(), "product": deque()}


class FoodSearchUnavailable(Exception):
    pass


class FoodSearchBusy(FoodSearchUnavailable):
    pass


def _read(kind, key, fetch):
    # Per-process safeguards supplement the provider's per-IP limits. Shared-IP
    # deployments must also coordinate limits across their workers (see FOOD_SEARCH.md).
    now = monotonic()
    with _lock:
        cached = _cache.get(key)
        if cached and cached[0] > now:
            _cache.move_to_end(key)
            return deepcopy(cached[1])
        calls = _requests[kind]
        while calls and calls[0] <= now - 60:
            calls.popleft()
        if len(calls) >= (10 if kind == "search" else 15):
            raise FoodSearchBusy("Food search is busy. Please wait a minute and try again, or enter food manually.")
        calls.append(now)
    try:
        response = fetch()
        if response.status_code == 429:
            raise FoodSearchBusy("The food provider is busy. Please wait a minute and try again.")
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, dict):
            raise ValueError("Invalid provider response")
    except (httpx.HTTPError, ValueError):
        raise FoodSearchUnavailable("Could not reach Open Food Facts. Please try again or enter food manually.") from None
    with _lock:
        _cache[key] = (monotonic() + 300, deepcopy(data))
        _cache.move_to_end(key)
        while len(_cache) > 128:
            _cache.popitem(last=False)
    return data


def validate_barcode(code):
    if not isinstance(code, str) or not re.fullmatch(r"[0-9]{8,14}", code):
        raise ValueError("Choose a valid food product.")
    return code


def search_uk_foods(query, page=1, suggestions=False):
    if not isinstance(query, str) or not 2 <= len(query.strip()) <= 200:
        raise ValueError("Enter a food or brand name between 2 and 200 characters.")
    if isinstance(page, bool) or not isinstance(page, int) or not 1 <= page <= 100:
        raise ValueError("Choose a search page between 1 and 100.")
    # Build clauses from words, never interpolate user-provided Lucene syntax.
    words = re.findall(r"\w+", query.lower(), flags=re.UNICODE)
    if not words:
        raise ValueError("Enter a food or brand name.")
    clauses = [f'"{word}"' for word in words]
    if suggestions:
        # Only the final, sanitised word is a prefix; earlier words stay exact.
        clauses[-1] = f"{words[-1]}*"
    expression = f'countries:"{UK}" AND (' + " AND ".join(clauses) + ")"
    body = {"q": expression, "page": page, "page_size": 8 if suggestions else 20, "langs": ["en"],
            "fields": ["code", "product_name", "product_name_en", "brands", "countries", "quantity"], "boost_phrase": True}
    data = _read("search", ("search", expression, page, suggestions), lambda: httpx.post(
        "https://search.openfoodfacts.org/search", json=body, headers=HEADERS, timeout=15))
    if not isinstance(data.get("hits"), list) or data.get("timed_out"):
        raise FoodSearchUnavailable("The food search could not finish. Please try again.")
    foods, seen = [], set()
    for hit in data["hits"]:
        if not isinstance(hit, dict) or UK not in (hit.get("countries") or []):
            continue
        code = str(hit.get("code", ""))
        name = hit.get("product_name_en") or hit.get("product_name")
        if not re.fullmatch(r"[0-9]{8,14}", code) or not isinstance(name, str) or not name.strip() or code in seen:
            continue
        seen.add(code)
        brands = hit.get("brands", [])
        brand = ", ".join(re.sub(r"^[a-z]{2}:", "", value) for value in brands if isinstance(value, str)) if isinstance(brands, list) else str(brands)
        foods.append({"id": code, "name": name[:250], "brand": brand[:200], "quantity": str(hit.get("quantity", ""))[:80]})
    try:
        pages = min(100, max(0, int(data.get("page_count", 0))))
    except (ValueError, TypeError):
        raise FoodSearchUnavailable("The food provider returned an incomplete search. Please try again.") from None
    return {"foods": foods, "page": page, "total_pages": pages, "region": "GB", "source": "open_food_facts"}


def _numeric(value):
    if isinstance(value, bool):
        return None
    try:
        result = float(value)
        return result if math.isfinite(result) and result >= 0 else None
    except (ValueError, TypeError, OverflowError):
        return None


def normalise_product(product):
    code = validate_barcode(product.get("code"))
    if UK not in (product.get("countries_tags") or []):
        raise ValueError("This product is not listed for the UK. Try another result or enter it manually.")
    name = product.get("product_name_en") or product.get("product_name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("This product has no food name. Please enter it manually.")
    serving_text = str(product.get("serving_size", ""))[:120]
    match = re.search(r"(?<![\d.,/])(\d+(?:[.,]\d+)?)\s*(ml|g)\b", serving_text.lower())
    serving_unit = product.get("serving_quantity_unit")
    serving_amount = _numeric(product.get("serving_quantity"))
    if serving_unit not in ("g", "ml"):
        serving_unit = match[2] if match else None
    if serving_amount is None and match:
        serving_amount = _numeric(match[1].replace(",", "."))
    serving = {"amount": serving_amount, "unit": serving_unit, "label": serving_text or "1 serving"} if serving_amount and serving_unit else None
    per = product.get("nutrition_data_per")
    unit = {"100g": "g", "100ml": "ml"}.get(per)
    if per == "serving" and serving:
        unit = serving["unit"]
    nutrients = product.get("nutriments")
    if not isinstance(nutrients, dict):
        nutrients = {}
    nutrition = {key: _numeric(nutrients.get(f"{source}_100g")) if nutrients.get(f"{source}_modifier") not in ("<", ">", "≤", "≥") else None for key, source in MACROS.items()}
    # OFF's *_100g fields also hold per-100ml values; the declared basis decides
    # which unit is valid. Never convert ml to grams or use prepared nutrition.
    if nutrition["energy_kcal"] is None and "energy-kcal_100g" not in nutrients:
        kj = _numeric(nutrients.get("energy-kj_100g"))
        if kj is not None and nutrients.get("energy-kj_modifier") not in ("<", ">", "≤", "≥"):
            nutrition["energy_kcal"] = kj / 4.184
    if product.get("no_nutrition") in (True, "on", "1"):
        nutrition = dict.fromkeys(MACROS)
    return {"id": code, "name": name.strip()[:250], "brand": str(product.get("brands", ""))[:200],
            "source": "open_food_facts", "source_url": f"https://world.openfoodfacts.org/product/{code}", "licence": "ODbL-1.0",
            "basis": {"amount": 100, "unit": unit}, "nutrition": nutrition, "serving": serving,
            "can_log": unit is not None and all(value is not None for value in nutrition.values())}


def get_uk_food(code):
    validate_barcode(code)
    data = _read("product", ("product", code), lambda: httpx.get(
        f"https://world.openfoodfacts.org/api/v3/product/{code}.json",
        params={"fields": FIELDS}, headers=HEADERS, timeout=15))
    product = data.get("product")
    if not isinstance(product, dict):
        raise ValueError("This product was not found. Try another result or enter it manually.")
    return normalise_product(product)


def _signer():
    return URLSafeTimedSerializer(current_app.secret_key, salt="pocketpt-food-selection-v1")


def sign_selection(food, user_id):
    return _signer().dumps({"user_id": user_id, "food": food})


def read_selection(token, user_id):
    if not isinstance(token, str) or len(token) > 12000:
        raise ValueError("Choose a food from the search results first.")
    try:
        value = _signer().loads(token, max_age=3600)
    except BadData:
        raise ValueError("This food selection has expired. Select the food again.") from None
    if value.get("user_id") != user_id:
        raise ValueError("Choose a food from your own search results.")
    return value["food"]
