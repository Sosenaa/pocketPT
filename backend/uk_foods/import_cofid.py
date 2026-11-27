"""Rebuild the bundled UK reference search data from the official CoFID workbook.

Run: python backend/uk_foods/import_cofid.py [path/to/cofid-2021.xlsx]
Reads the workbook only; no spreadsheet is authored or changed.
"""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

DIRECTORY = Path(__file__).resolve().parent
SOURCE_URL = "https://assets.publishing.service.gov.uk/media/60538b91e90e07527df82ae4/McCance_Widdowsons_Composition_of_Foods_Integrated_Dataset_2021..xlsx"
PAGE_URL = "https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid"
NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def rows(archive, path, strings):
    for row in ET.fromstring(archive.read(path)).findall("s:sheetData/s:row", NS):
        result = {}
        for cell in row.findall("s:c", NS):
            column = re.sub(r"\d", "", cell.attrib["r"])
            value = cell.find("s:v", NS)
            if cell.get("t") == "s" and value is not None:
                result[column] = strings[int(value.text)]
            elif cell.get("t") == "inlineStr":
                result[column] = "".join(cell.find("s:is", NS).itertext())
            elif value is not None:
                result[column] = value.text
        yield result


def numeric(value):
    if value == "Tr":
        return 0.0
    try:
        result = float(value)
        return result if math.isfinite(result) and result >= 0 else None
    except (TypeError, ValueError):
        return None


def convert(path):
    with zipfile.ZipFile(path) as archive:
        strings = ["".join(node.itertext()) for node in ET.fromstring(archive.read("xl/sharedStrings.xml")).findall("s:si", NS)]
        # Resolve worksheet names through relationships rather than sheet order.
        relationships = {node.attrib["Id"]: node.attrib["Target"] for node in ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))}
        sheets = ET.fromstring(archive.read("xl/workbook.xml")).findall("s:sheets/s:sheet", NS)
        sheet = next(node for node in sheets if node.attrib["name"] == "1.3 Proximates")
        target = relationships[sheet.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]]
        sheet_path = target.lstrip("/") if target.startswith("/") else "xl/" + target
        source_rows = list(rows(archive, sheet_path, strings))
    headers = source_rows[0]
    expected = {"A": "Food Code", "B": "Food Name", "D": "Group", "J": "Protein (g)", "K": "Fat (g)", "L": "Carbohydrate (g)", "M": "Energy (kcal) (kcal)"}
    if any(headers.get(column) != label for column, label in expected.items()):
        raise ValueError("Unexpected CoFID worksheet columns; review the source before importing.")
    foods, excluded = [], []
    code_counts = Counter(row.get("A") for row in source_rows[3:])
    columns = {"energy_kcal": "M", "protein_g": "J", "carbohydrates_g": "L", "fat_g": "K"}
    for row in source_rows[3:]:
        code, name = row.get("A", ""), row.get("B", "")
        if not re.fullmatch(r"\d{2}-\d{3,4}", code) or not name:
            continue
        nutrition = {key: numeric(row.get(column)) for key, column in columns.items()}
        if any(value is None for value in nutrition.values()):
            excluded.append(code)
            continue
        # CoFID notes: alcoholic beverages are per 100ml; other foods, including
        # non-alcoholic drinks, are per 100g edible portion. Preserve this basis.
        group = row.get("D", "")
        # The published file repeats 13-669 for aubergine and watercress. Keep
        # both original codes/names; disambiguate our IDs without inventing a
        # corrected source code or overwriting either food.
        key = code if code_counts[code] == 1 else f"{code}-{hashlib.sha256(name.encode()).hexdigest()[:8]}"
        foods.append({"id": key, "code": code, "name": name, "group": group, "description": row.get("C", ""),
                      "footnote": row.get("G", ""), "unit": "ml" if group.startswith("Q") else "g",
                      "nutrition": nutrition, "trace_nutrients": [key for key, column in columns.items() if row.get(column) == "Tr"]})
    result = {"dataset": "PHE CoFID 2021", "source_url": PAGE_URL, "download_url": SOURCE_URL,
              "source_sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(), "licence": "OGL-3.0",
              "excluded_missing_macros": excluded, "foods": foods}
    (DIRECTORY / "cofid-2021.json").write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf-8")
    print(f"Imported {len(foods)} foods; excluded {len(excluded)} with missing macros.")
    print("Groups:", dict(Counter(food["group"][0] for food in foods)))
    print("SHA256:", result["source_sha256"])


if __name__ == "__main__":
    convert(Path(sys.argv[1]) if len(sys.argv) > 1 else DIRECTORY / "sources" / "cofid-2021.xlsx")
