# Test set: popular Indonesian dishes

Purpose: test cases for the thermomix-recipe-converter skill. Each case lists a public source recipe (links come from web search results, not yet opened and checked for units), why the dish is popular, which skill features it tests, and what a good conversion must show. Expected checks are written from the skill's own rules, not from a verified conversion. Run a case, compare, and note findings in CHANGELOG.md.

Popularity basis: dishes that recur in CNN Travel's "40 Indonesian foods" list and in TasteAtlas' Indonesian rankings (satay, soto, bakso, nasi goreng, gado-gado, nasi uduk, opor ayam, bubur ayam, rendang, sambal). The order below is by how well each dish tests the skill, not by rank.

| # | Dish | Source (public recipe) | Tests |
|---|---|---|---|
| 1 | Nasi goreng (fried rice) | https://www.recipetineats.com/nasi-goreng-indonesian-fried-rice/ | Fried rice is a pan dish: rating 2-3/5; spice paste (shallot, garlic, chili, shrimp paste) in the bowl, rice and egg outside; kecap manis (regional name, substitute only on request); US cups of rice to grams |
| 2 | Rendang (beef) | https://whattocooktoday.com/beef-rendang.html | Long reduction: 2-3 h; reverse speed 1, simmering basket, no browning in bowl; lemongrass, galangal, kaffir lime leaf regional names; coconut milk can sizes (400 ml); rating 3/5; browning in a pan outside |
| 3 | Sate ayam with peanut sauce | https://whattocooktoday.com/sate-ayam-bumbu-kacang.html | Skewers and grill outside the Thermomix; marinade and peanut sauce in the bowl; grill/combi-oven grill mode; soaking skewers; peanut sauce setting (grinding nuts speed 8-10, then cooking) |
| 4 | Soto ayam | https://www.sbs.com.au/food/recipes/chicken-noodle-soup-soto-ayam | Soup: broth in the bowl, chicken cooked in broth or basket; core temp 74°C for the chicken; paste then broth; noodles/rice and garnishes outside; rating 4-5/5 |
| 5 | Gado-gado | https://www.recipetineats.com/gado-gado/ | Vegetables steamed in the Varoma (parallel with sauce or potatoes); peanut sauce in the bowl; egg boiling in the Varoma; Varoma layer planning, no mixing of add and action steps |
| 6 | Opor ayam (chicken in coconut milk) | https://soyummyrecipes.com/opor-ayam-recipe/ | Spice paste (candlenut, lemongrass, galangal); chicken in coconut milk, simmering; core temp 74°C; coconut milk can sizes; rating 4/5 |
| 7 | Bubur ayam (chicken rice porridge) | https://soyummyrecipes.com/bubur-ayam-recipe/ | Rice porridge: rice-to-liquid ratio, long cook with reverse speed 1-2, risk of sticking and foaming; garnishes (fried shallots, omelette strips) outside; rating 4/5 |
| 8 | Bakso (meatball soup) | https://www.cookmeindonesian.com/bakso-indonesian-meatball-soup-beef/ | Meat paste chopped in the bowl (cold, ice, speed), shaping outside, simmer in broth; ratio of tapioca starch; heavy mixing and heating of the motor; rating 3-4/5 |

## Checks for every case (from the skill's rules)

- starts with a one-line rating and a short reason; title has the model "(TM6)" or the user's model
- weigh-as-you-go: no "prepare all ingredients first" step; each ingredient is weighed in the add step right before the action that uses it
- add step and action step are never mixed; add-step text has no amounts, the amount is on the "->" line; counted items marked "no weighing", small amounts "by spoon"
- regional or Indonesian ingredient names translated to what is sold in NL/BE (sereh/lemongrass, laos/galangal, kecap manis, trassi/shrimp paste, ketumbar, kemiri/candlenut), with substitutions only when asked
- coconut milk and similar packaged items as grams plus the usual local pack size in the tips
- oven/grill and pan work marked "Outside the Thermomix:", with the user's oven type or conventional and fan side by side
- chicken and ground meat steps: core temperature 74°C / 71°C, rest time and doneness cue; Sensor only if the user has it, never in a combi microwave unless the user chooses so
- accessories (Friend, peeler, Sensor) appear only as an optional tip line
- ends with the closing block "Into Cookidoo" (browser offer, or manual steps)

## Results

Add a line per run: date, case number, model, what failed, what the skill gained.
