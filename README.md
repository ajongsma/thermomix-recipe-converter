# Thermomix Recipe Converter – a Claude skill

Turn a recipe from any website into a Thermomix TM7, TM6 or TM5 recipe, formatted for manual entry in Cookidoo **Created Recipes**.

This is a modified version of [wgradzki77/thermomix-recipe-converter](https://github.com/wgradzki77/thermomix-recipe-converter) (MIT). See "Changes compared to upstream" below.

## What you get

- Input from a link, pasted text, a photo or screenshot, or a PDF.
- A suitability rating (1–5) for your model: how much the Thermomix can do, whether it fits the 2.2 l bowl, what still needs the oven.
- Ingredients in your units, one per line, ready to paste field by field. Metric by default, imperial for US Cookidoo or on request.
- Steps with settings (time / temperature / reverse / speed), checked against the limits of your model. Add steps and action steps are kept separate so the Cookidoo scale can be linked.
- Weigh as you go: ingredients are weighed straight into the bowl on the built-in scale when they are needed, with no "measure everything first" step.
- Optional: with Claude in Chrome, Claude can fill in the Created Recipe form. You log in yourself and click the final save.

## Example output (shortened, lasagne for TM6)

```
Suitability: 4/5 for TM6. Cheese mix and meat sauce in the bowl; layering and baking outside.

Ingredients
115 g Parmesan, in pieces
450 g ricotta
1 egg
...

Steps
1. Add the Parmesan.
   -> scale: 115 g
2. Grate.
   -> 12 s / speed 10
3. Add the ricotta, egg, mozzarella, salt and pepper.
   -> scale: 450 g ricotta, 115 g mozzarella; no weighing: 1 egg; by spoon: 1/2 tsp salt, pepper
4. Mix.
   -> 15 s / reverse / speed 2
```

More converted examples are in `tests/`.

## Install

1. Download the latest [`thermomix-recipe-converter.zip`](https://github.com/ajongsma/thermomix-recipe-converter/releases/latest/download/thermomix-recipe-converter.zip) (older versions are under [Releases](https://github.com/ajongsma/thermomix-recipe-converter/releases)).
2. In Claude: **Plugins** (or Customize → Skills) → upload the ZIP.
3. Make sure code execution is enabled in your Claude settings.

Claude Code: unzip it and copy the `thermomix-recipe-converter` folder into `~/.claude/skills/`.

Then paste a recipe link and ask, for example: "Convert this for my TM6: https://…".

### Publishing a new version

Every pushed tag that starts with `v` (for example `v1.1`) builds the ZIP from the `thermomix-recipe-converter` folder and publishes it as a release (`.github/workflows/release.yml`):

```bash
git tag v1.1
git push origin v1.1
```

## Structure

```
thermomix-recipe-converter/
├── SKILL.md                    core instructions, rating, answer format, checklist
└── reference/
    ├── cooking-tables.md       chop/grind/steam times (condensed Vorwerk tables)
    ├── cups-and-units.md       cups, ounces, imperial output, grams per cup
    ├── ingredient-names.md     US/UK to local product names (e.g. zucchini -> courgette)
    ├── oven-and-pans.md        oven vs fan oven vs combi microwave, °F/gas mark, tins, preheating
    ├── sensor-and-thermometers.md  core temperatures, Thermomix Sensor and own thermometer
    ├── accessories.md          standard kit vs optional accessories (Friend, peeler, ...)
    ├── stand-mixer.md          stand mixer (KitchenAid and others) as optional extra appliance
    ├── hand-blender.md         hand blender (Bamix and others) as optional extra appliance
    ├── cookidoo-chrome.md      filling in the Cookidoo form via Claude in Chrome
    └── tm-models/
        ├── tm7.md
        ├── tm6.md
        └── tm5.md
tests/                          converted test recipes and test sets with findings
```

Only the files needed for the request are read: the profile of the chosen model, the units file only for cups or imperial, the Chrome file only when form filling is requested.

## Changes compared to upstream

- Split the single `SKILL.md` into a core file plus reference files (per-model profiles, cups/units, Chrome steps, cooking tables) to keep the main file small.
- Cups and spoons converted per ingredient, with US (237 ml) vs metric (250 ml) cups, instead of one rough range.
- Settings checked against the Vorwerk cooking tables (Dutch/Belgian edition, 2021): corrected nuts, cabbage, icing sugar, garlic, and per-food steaming times.
- New steps: look for a tested Cookidoo recipe of the same dish first, parallel cooking with basket/Varoma, scaling rules, first-run and safety notes, private-recipe reminder, optional "Outside the Thermomix" summary and shopping list.
- Model is taken from the user's saved profile when known instead of asking each time.
- Inputs: photos, screenshots and PDFs; fallback when a page is blocked. Mentions Cookidoo's own "Import recipe" as an option instead of claiming it never works.
- "Any model" version that stays within the limits common to TM5, TM6 and TM7.
- Regional ingredient names (US/UK to Dutch/Belgian) in `reference/ingredient-names.md`.
- Optional substitutions and dietary versions, without allergen-safety claims.
- Explicit copyright note and: show the finished recipe first, fill in Cookidoo via Chrome only after approval.
- Oven, combi-microwave and tin conversions for the steps outside the Thermomix (`reference/oven-and-pans.md`): °F/gas mark to °C, fan-oven adjustment, microwave-only never for baking, batter scaling per tin size, microwave wattage, preheat timing.
- Core-temperature targets for steps outside the Thermomix (`reference/sensor-and-thermometers.md`): safe minimums with rest times, how to write them next to the time, Thermomix Sensor facts and limits (not in a microwave or combi oven, no link to Created Recipe steps), own thermometer tips.
- Optional accessories (`reference/accessories.md`): the main recipe always works with the standard kit; Thermomix Friend, Sensor, peeler and attachments only as marked optional steps with a fallback, and a Friend variant only on request.
- Blade cover and peeler (TM6/TM5) rules for peeling, slow cooking and sous-vide in `reference/accessories.md`, only used when the user has the accessory.
- Ideas inspired by CookAdapt and CookAIde (input types, scaling, substitutions, regional names, model picker).

## Good to know

- Not affiliated with Vorwerk, Thermomix or Cookidoo. This is a set of instructions for Claude; it uses no unofficial API and never needs your Cookidoo password.
- Settings are a well-informed starting point, not tested by Vorwerk. Watch the first run. Created Recipes fall outside the official Thermomix success guarantee.
- Keep converted recipes private. Don't republish other people's recipes or photos; the skill rewrites steps in its own words and adds the source link.
- The Chrome form-filling steps were tested on cookidoo.pl; button labels follow the site language and may differ on other country sites.
- The condensed Vorwerk tables in `reference/cooking-tables.md` come from Vorwerk's published cooking tables; check the official originals for the full data.

## Contributing

Issues and pull requests are welcome, especially corrections to device limits, better default settings for specific dishes, notes on how Cookidoo behaves in other countries, and results from real cooking runs (add a line to the test files in `tests/`). Please say which settings you tested yourself and which are estimates.

## License

MIT, see [LICENSE](LICENSE). The original copyright notice is kept as required by the license.
