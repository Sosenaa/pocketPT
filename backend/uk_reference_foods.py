"""Local, separately sourced UK reference-food search; no network dependency."""
from copy import deepcopy
from functools import lru_cache
import json
from pathlib import Path
import re
import unicodedata

SOURCE_URL = "https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid"
DATA_PATH = Path(__file__).resolve().parent / "uk_foods" / "cofid-2021.json"
ALIASES = {"eggs": "egg", "breasts": "breast", "potatoes": "potato", "tomatoes": "tomato", "bananas": "banana",
           "apples": "apple", "oats": "oat", "rolled": "rolled", "yogurt": "yoghurt", "yogurts": "yoghurt", "yoghurts": "yoghurt",
           "veggies": "vegetable", "aubergines": "aubergine", "eggplant": "aubergine", "zucchini": "courgette", "chickpeas": "chickpea"}


def words(text):
    plain = unicodedata.normalize("NFKD", text.lower())
    return [ALIASES.get(word, word) for word in re.findall(r"[a-z0-9]+", plain)]


@lru_cache(maxsize=1)
def _foods():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return {food["id"]: {**food, "words": words(food["name"])} for food in data["foods"]}


def search_reference_foods(query, page=1, suggestions=False):
    if not isinstance(query, str) or not 2 <= len(query.strip()) <= 200:
        raise ValueError("Enter a food name between 2 and 200 characters.")
    if isinstance(page, bool) or not isinstance(page, int) or not 1 <= page <= 100:
        raise ValueError("Choose a search page between 1 and 100.")
    terms = words(query)
    if not terms:
        raise ValueError("Enter a food name.")
    matches = []
    for food in _foods().values():
        tokens = food["words"]
        if not all(any(token.startswith(term) if suggestions and index == len(terms) - 1 else token == term for token in tokens) for index, term in enumerate(terms)):
            continue
        # Prefer the named food itself over dishes containing it. Preparation
        # remains in the original name; raw/cooked foods are never combined.
        head = words(food["name"].split(",")[0])
        missing_exact = sum(term not in tokens for term in terms)
        extra_head = sum(not (token == "porridge" and "oat" in terms) and not any(token == term or (suggestions and index == len(terms) - 1 and token.startswith(term)) for index, term in enumerate(terms)) for token in head)
        start = tokens[:len(terms)] == terms
        exact = " ".join(tokens) == " ".join(terms)
        specialised = sum(token in tokens and token not in terms for token in ("human", "infant", "colostrum", "evaporated", "condensed", "goats", "sheeps", "dried"))
        egg_part = "egg" in terms and not any(term in terms for term in ("white", "yolk")) and any(token in tokens for token in ("white", "yolk"))
        preparation_requested = any(term in terms for term in ("raw", "boiled", "grilled", "fried", "cooked", "baked", "casseroled"))
        raw_reference = not preparation_requested and food["group"][0] in "ADJM" and "raw" in tokens
        matches.append(((not exact, extra_head, missing_exact, specialised, egg_part, not start, not raw_reference, len(tokens), food["name"]), food))
    matches.sort(key=lambda item: item[0])
    size = 8 if suggestions else 20
    foods = [{"id": food["id"], "name": food["name"], "brand": "UK reference · CoFID 2021", "quantity": f"per 100 {food['unit']}", "source": "cofid"}
             for _, food in matches[(page - 1) * size:page * size]]
    return {"foods": foods, "page": page, "total_pages": min(100, (len(matches) + size - 1) // size), "region": "GB", "source": "cofid"}


def get_reference_food(food_id):
    food = _foods().get(food_id)
    if food is None:
        raise ValueError("This reference food was not found. Choose another search result.")
    notes = ["Typical UK reference values (2021). Match the raw or cooked preparation in the name.",
             "Carbohydrate is reported as published in CoFID (monosaccharide equivalents), so it can differ from food-label carbohydrate."]
    if food["trace_nutrients"]:
        notes.append("Trace amounts are counted as 0 for tracking; they are not measured zeros.")
    return {"id": food["id"], "source_food_code": food["code"], "name": food["name"], "brand": "UK reference · CoFID 2021",
            "source": "cofid", "source_url": SOURCE_URL, "licence": "OGL-3.0", "basis": {"amount": 100, "unit": food["unit"]},
            "nutrition": deepcopy(food["nutrition"]), "serving": None, "can_log": True, "notes": notes,
            "trace_nutrients": list(food["trace_nutrients"])}
