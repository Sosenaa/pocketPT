# UK everyday reference foods

Contains public sector information licensed under the **Open Government Licence
v3.0**. Source: Public Health England (2021), McCance and Widdowson's Composition
of Foods Integrated Dataset (CoFID). Adapted into a local food-search index and
portion-tracking records. No government endorsement is implied.

- Publication: https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid
- Licence: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- Workbook: https://assets.publishing.service.gov.uk/media/60538b91e90e07527df82ae4/McCance_Widdowsons_Composition_of_Foods_Integrated_Dataset_2021..xlsx
- User guide: https://assets.publishing.service.gov.uk/media/60538e66d3bf7f03249bac58/McCance_and_Widdowsons_Composition_of_Foods_integrated_dataset_2021.pdf
- Source SHA256: `436e9445ef2adb2a75f3d7edd51302de3adad25385f9795fc94ba58bd030e97d`

`cofid-2021.json` contains 2,853 usable rows from the 2,887 published food rows.
34 rows with unavailable energy, protein, fat or carbohydrate are excluded;
their codes are recorded in the JSON. Numeric values are preserved as published.
`Tr` means trace, not a measured zero: the tracking estimate uses 0 and retains
which nutrients were trace. `N` and blanks stay missing and are never set to 0.
This trace policy is disclosed in food details and stored diary notes.

Values are per **100g** except alcoholic beverages (group Q), which are per
**100ml**. Non-alcoholic drinks such as milk retain their published gram basis;
there is no invented density conversion or generic serving weight. Raw, cooked,
drained and weighed-with-waste descriptions are kept in the food names.

Calories and carbohydrates use the original CoFID convention. Carbohydrates
are available carbohydrate as monosaccharide equivalents, not automatically the
carbohydrate weight declared on labels. The source uses 3.75kcal/g for that
carbohydrate convention. These values are UK reference estimates, not claims
about a current branded product or food-labelling declarations. The UI notes
this difference; calories are not silently recomputed from macros.

The official workbook duplicates source code `13-669` for roasted aubergine and
raw watercress. Both rows/names are retained with distinct stable internal IDs
derived from their names; their original source codes are preserved. No source
code is silently corrected. Codes with four digits after the hyphen are valid.

The original downloaded workbook is ignored by Git. To reproduce, download it
to `sources/cofid-2021.xlsx`, then run from the project root:

```
.\backend\.venv\Scripts\python.exe -B backend/uk_foods/import_cofid.py
```

The importer reads XLSX XML with the standard library; it does not modify the
workbook or require a runtime spreadsheet dependency. JSON is bundled with the
backend, so normal lookup needs no network access, account or API key. Reference
data and Open Food Facts branded results are separate, attributed sources.
