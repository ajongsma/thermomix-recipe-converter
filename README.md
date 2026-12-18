# Thermomix Recipe Converter – a Claude skill

Turn a recipe from any website, photo or PDF into a Thermomix TM7, TM6 or TM5 recipe, formatted for manual entry in Cookidoo **Created Recipes**.

A modified version of [wgradzki77/thermomix-recipe-converter](https://github.com/wgradzki77/thermomix-recipe-converter) (MIT).

## What you get

- A suitability rating (1–5) for your model: what the Thermomix can do, whether it fits the 2.2 l bowl, what still needs the oven.
- Ingredients in your units (metric by default, imperial on request), one per line.
- Steps with settings (time / temperature / reverse / speed), checked against the limits of your model. Ingredients are weighed straight into the bowl, and add steps and action steps are separate so the Cookidoo scale can be linked.
- The recipe in the language you choose (asked once, Dutch by default). The default model is the TM6.
- Optional: with Claude in Chrome, Claude fills in the Created Recipe form. You log in yourself and click the final save.

## Example (shortened, lasagne for TM6)

```
Suitability: 4/5 for TM6. Cheese mix and meat sauce in the bowl; layering and baking outside.

Steps
1. Add 115 g Parmesan
   -> scale: 115 g Parmesan
2. Grate the Parmesan to a fine powder
   -> 12 s / speed 10
3. Add 450 g ricotta, 115 g mozzarella, 1 egg, 1/2 tsp salt and a pinch of pepper
   -> scale: 450 g ricotta, 115 g mozzarella; no weighing: 1 egg; by spoon: 1/2 tsp salt, pepper
```

More examples are in `tests/` (made with earlier versions, so their wording follows older rules).

## Install

Download from the [latest release](https://github.com/ajongsma/thermomix-recipe-converter/releases/latest):

- **Claude app:** remove an older version, then upload [`thermomix-recipe-converter-plugin.zip`](https://github.com/ajongsma/thermomix-recipe-converter/releases/latest/download/thermomix-recipe-converter-plugin.zip) under **Plugins**. Code execution must be enabled in your Claude settings.
- **Claude Code:** unzip [`thermomix-recipe-converter.zip`](https://github.com/ajongsma/thermomix-recipe-converter/releases/latest/download/thermomix-recipe-converter.zip) and copy the `thermomix-recipe-converter` folder into `~/.claude/skills/`.

To check the installation, ask in a new chat: "List the files in the reference folder of the installed thermomix-recipe-converter skill." You should see nine files plus `tm5.md`, `tm6.md` and `tm7.md` in `tm-models/`. If they are missing, remove the skill and install the plugin ZIP again.

Then paste a recipe link: "Convert this for my TM6: https://…".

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
scripts/build_zips.py           builds and checks the skill ZIP and the plugin ZIP
tests/                          converted test recipes and test sets with findings
```

Only the files needed for the request are read: the profile of the chosen model, the units file only for cups or imperial, the Chrome file only when form filling is requested.

## Changes compared to upstream

See the [changelog](CHANGELOG.md). In short:

- `SKILL.md` split into a core file plus reference files (`thermomix-recipe-converter/reference/`): model profiles, cups and units, Vorwerk cooking tables, oven and thermometer rules, optional accessories, regional ingredient names, Chrome form filling.
- Settings corrected against the Vorwerk cooking tables, and a similar tested Cookidoo recipe is looked up first.
- Cookidoo-ready wording: amounts in the steps, scale labels, one action per step, original order, no "outside the Thermomix" prefix.
- Photos, screenshots and PDFs as input; scaling, substitutions and an "any model" version.
- A private-recipe and copyright reminder, and the finished recipe is shown before anything goes into Cookidoo.

## Good to know

- Not affiliated with Vorwerk, Thermomix or Cookidoo. It is a set of instructions for Claude, uses no unofficial API and never needs your Cookidoo password.
- Settings are a well-informed starting point, not tested by Vorwerk. Watch the first run. Created Recipes fall outside the official Thermomix success guarantee.
- Keep converted recipes private and don't republish other people's recipes or photos.
- The Chrome form filling was tested on cookidoo.pl; button labels may differ on other country sites.

## Contributing and releases

Issues and pull requests are welcome, especially corrections to device limits and results from real cooking runs. Please say which settings you tested yourself.

A pushed tag starting with `v` builds both ZIPs with `python3 scripts/build_zips.py <tag>` and publishes them as a release ([workflow](.github/workflows/release.yml)).

## License

MIT, see [LICENSE](LICENSE). The original copyright notice is kept as required by the license.
