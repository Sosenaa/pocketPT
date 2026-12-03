# UK food search

## Barcode logging in the browser

Food log → Scan barcode opens a rear-camera scanner or accepts a typed GTIN.
The scanner decodes EAN-13, EAN-8, UPC-A and ITF product barcodes locally using
ZXing. Camera access requires HTTPS (or localhost) and browser permission. It
stops after a detection, cancellation, page hide, unmount or a one-minute scan
timeout. Images are not uploaded. Test with a real phone after deployment.

`GET /api/foodBarcode/<code>` first checks the signed-in user's private label
foods, then looks up new products using the existing UK Open Food Facts adapter.
GTIN length and checksum are checked; UPC/EAN representations share a canonical
14-digit private key. Provider misses, missing UK metadata, incomplete nutrition,
rate limits and downtime offer label entry rather than invented macro values.

`PUT /api/foodBarcode/<code>` saves name, brand, nutrition per 100 g or 100 ml,
and an optional measured serving. This only saves a private reusable food, without
adding intake or editing provider data. All four label values are required;
unknowns are not converted to zero. These user-entered values are not verified.
Signed selections use the existing dated food-log endpoint for measured portions
and servings. Correcting a saved label never rewrites previous food snapshots.

Run `npm run test:barcode` for generated-image checks against the actual decoder
and the backend barcode tests for lookup, private storage and portion handling.
Camera decoding/permissions still need physical-device testing.

## Everyday foods (default)

The default browser search is now a bundled UK CoFID 2021 reference index:
2,853 foods with usable calories and all three macros. It runs locally, including
200ms delayed suggestions, with no provider account, API key or upstream limits.
Choose Branded foods for the existing separate Open Food Facts search.

Pass `source=cofid` to either GET foodSearch route to use the reference index.
`source=open_food_facts` selects branded search; omitted source retains the
original endpoint behaviour for existing clients. Both sources use the same
signed selection and dated logging flow, with provenance retained in snapshots.
Reference carbs/calories retain the original CoFID convention; trace amounts
are explicitly disclosed as estimated zeros. Details and import provenance:
[uk_foods/README.md](uk_foods/README.md).

## Branded foods

The browser Food log has Search foods and Enter manually modes. Search uses
Open Food Facts Search-a-licious, with a fixed `countries:"en:united-kingdom"`
filter. Results are checked again against that country list. Details use the
v3 product endpoint and reject products without a UK country tag. This means
listed for the UK, not guaranteed available in every shop. No USDA fallback is
mixed into these results. Existing planner/USDA endpoints remain separate.

No API key or new package is required. Full search runs on submission. UK product
suggestions appear after three characters and a 600ms typing pause, with at most
eight results. Only the last sanitised query word uses prefix matching. Requests
are cancelled when typing continues, focus leaves the field, or the component
unmounts; stale responses are ignored. The browser caches 30 recent suggestion
queries for five minutes and backs off for a minute after a rate-limit response.
Existing server cache and request budgets still apply; these calls use the
dedicated Search-a-licious service, not the legacy product-server search API.
Arrow keys and Enter select a suggestion; Escape closes the dropdown. The Search
button and paginated results remain available. Provider requests include PocketPT's
name and project URL in User-Agent. Queries are sanitised so caller-provided
Lucene syntax cannot remove the UK filter. Full results are paginated, 20 at a time.

## Routes

- `GET /api/foodSearch?query=...&page=1`: UK product names/brands/pack quantities.
- `GET /api/foodSearch/<barcode>`: per-100 nutrition, declared g/ml basis,
  optional measured serving and a user-bound signed selection (one-hour expiry).
- `POST /api/foodDiary/food`: `date`, `selection_token`, `amount`, `unit` and a
  stable `request_id`. The server computes nutrition using the signed source
  values. Caller totals are ignored. Identical request IDs per user/date do not
  double-log. Separate eating occasions use separate IDs. Existing dated food
  diary ownership, target snapshots and deletion apply.

Open Food Facts' `*_100g` nutrient fields can contain per-100ml data. We use
`nutrition_data_per` to choose units and never assume 1ml equals 1g. Serving
entry is available only with a known quantity in the same unit as the basis.
As-sold nutrition is used; prepared-food nutrient fields are not substituted.
Missing, negative, non-finite and qualified-bound nutrients stay unknown.
Explicit zero is valid. Missing calories can be converted from explicitly
provided kJ; calories are not guessed from macros. Incomplete records remain
visible but cannot be logged automatically; manual entry from the pack remains
available. Search results do not fetch every product's nutrition in advance.

There is a bounded, five-minute, in-memory response cache (128 records), no
persisted product catalogue. Per-process upstream budgets are 10 searches/minute
and 15 product reads/minute. Timeouts, upstream limits and unavailable search
are shown to the user; no hidden switch to US results. **For multiple workers or
instances sharing one outbound IP, coordinate these limits in a shared gateway
or limiter before scaling.** The upstream per-IP limits still apply.

Consumed entries preserve the selected product identity, source, licence,
measurement basis, portion and nutrition so provider changes do not rewrite
food history. The frontend keeps Open Food Facts attribution on both the search
and each sourced entry. No product images are copied.

## Source and licence

Data: Open Food Facts contributors, database ODbL 1.0; individual contents DbCL
1.0. Reuse must comply with attribution and applicable share-alike requirements,
including making a publicly used adapted database available where required.
Keep this source identifiable rather than silently combining it with a private
product catalogue. Private user food diaries are not published by this feature.
This implementation does not grant an exemption from database licence duties.
Provider API usage registration is requested by their documentation; the project
owner should complete the linked usage form before public rollout.

- https://openfoodfacts.github.io/openfoodfacts-server/api/
- https://openfoodfacts.github.io/search-a-licious/users/ref-openapi/
- https://openfoodfacts.github.io/openfoodfacts-server/api/tutorials/license-be-on-the-legal-side/
- https://opendatacommons.org/licenses/odbl/1-0/

Camera barcode scanning, independent
macro target settings and personal saved-food catalogues remain separate work.
