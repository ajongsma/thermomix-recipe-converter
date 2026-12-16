# Accessories: standard kit and optional extras

Used by the thermomix-recipe-converter skill (SKILL.md, sections 0 and 3). Not everyone owns the optional accessories, so a recipe must never depend on one. Facts below come from Vorwerk support pages (stored copies); check the user's manual when a limit matters.

## 1. Standard kit (assumed for every recipe)

Mixing bowl with lid and measuring cup, simmering basket, Varoma (dish, tray, lid), butterfly whisk, spatula. The contents of the TM5 and TM7 boxes were not verified; if the user says something is missing or broken, avoid it.

## 2. Optional accessories

| Accessory | What it adds | Notes | Without it |
|---|---|---|---|
| Thermomix Sensor | Core and ambient temperature probe for oven, pan, grill | Details and limits: `reference/sensor-and-thermometers.md` | Time plus doneness cues, or the user's own thermometer |
| Thermomix Friend | A second, simpler device for parallel cooking next to the Thermomix | Designed for use with the TM5 or TM6 (Cookidoo's Belgian Friend page confirms this; the TM7 is not mentioned). Heats up to Varoma temperature, speed limited to 2, up to 2 hours, no built-in scale, manual settings possible (Vorwerk support pages). Can be registered in the Cookidoo account, which has Guided Cooking recipes for it (search filter "Thermomix Friend"). Bowl capacity not found: check the manual. See section 4 | Do the part in the main bowl one step later, or use the basket/Varoma in parallel |
| Blade cover and peeler (the round disc that fits over the blades) | Peels raw potatoes and root vegetables; protects food from the blades during slow cooking and sous-vide. Not in the box | Vorwerk Benelux lists it as compatible with TM5, TM6 and TM7 (current version: "Bladecover Wave" with peeler; functions: peeling, slow cooking, sous-vide). Settings and limits: section 5 | Peel by hand with a peeler or knife. Slow cooking without it: use the normal stew settings from SKILL.md. Sous-vide in the bowl needs it – don't put bags against the blades; use a pot and thermometer outside the Thermomix instead |
| Splashguard (TM6) | Needed for High Temperature mode and Sugarworks | Those are Guided Cooking only; own recipes stay at 120°C or lower | Not needed |
| TM7 attachments (peeler, grater, slicer, spiralizer) | Listed in the TM7 profile | Not verified here; use only if the user says they have them | Chop, grate or slice in the bowl using `reference/cooking-tables.md`, or by hand |
| Other (second bowl, cutters, etc.) | – | Not verified; use only if the user mentions them | Always give a fallback |

## 3. Rules for the skill

1. **Standard kit by default.** The main recipe must work with the standard kit only. Never make a step depend on an optional accessory.
2. **Know what the user has** from their saved profile or what they say. If unknown, ask in the combined profile question at the start of each conversion until answered (SKILL.md, gear-neutral principle); then a known answer is not asked again. When an accessory would clearly help, add one line in the tips ("With a Thermomix Friend you could do X in parallel – want that version?") and write the variant only if they say yes. The Sensor/thermometer answer comes from the same profile question.
3. **Mark optional steps** "(optional: Friend)" or "(optional: peeler)", each with an alternative, and keep the main recipe linear.
4. **Shared or "any model" recipes** use the standard kit only.
5. **Respect limits.** Use an accessory only within its limits (Sensor: sensor file; Friend: section 4). When a limit is not known (e.g. the Friend's capacity), tell the user to check the manual instead of guessing.

## 4. Thermomix Friend – planning a Friend variant

Worth proposing when two parts of a recipe need the bowl at the same time and one of them is only heating, simmering or keeping warm gently. Examples: a sauce or custard cooking while the main bowl makes soup or batter, or a long simmer while the main bowl prepares another component.

Vorwerk's own division of labour (Cookidoo's Belgian Friend page): the Friend takes the longer steps, such as stews, while the Thermomix makes soup, side dishes or desserts. Cookidoo has Friend recipes (search filter "Thermomix Friend"; examples listed: gnocchi, boeuf bourguignon, salmon in mushroom cream sauce, creamy courgette soup, chili con carne, risotto). For a Friend variant, look for a similar one first and borrow its structure and settings, never its text.

Conditions for a step on the Friend:
- Heating up to Varoma temperature (keep to the 120°C limit used in own recipes), speed 2 or lower (spoon, 0.5-2), at most 2 hours.
- No chopping, blending or whisking at higher speeds.
- **No scale on the Friend.** Weigh and prepare in the main bowl (weigh as you go works there), then pour the contents into the Friend for the cooking step. Add that as an explicit transfer step.
- Check the Friend's bowl capacity in the manual; don't exceed it. Don't claim time savings.
- Only offer it for TM5 or TM6, unless the user says it works with their model.
- The Friend cannot do peeling with the blade cover and peeler (its speed stops at 2; peeling needs speed 4).

Format in the recipe: "On the Thermomix Friend (optional): Simmer the tomato sauce -> 20 min / 100°C / speed 1", written as manual settings. I could not verify whether Created Recipes can send settings to the Friend, so the user sets them by hand. Always add: "Without a Friend: do this in the main bowl after the previous step."

## 5. Blade cover and peeler (TM5, TM6, TM7)

Only if the user has it. Source: Vorwerk's Dutch booklet and support pages (stored copies) for the earlier design. The Vorwerk Benelux page for the current "Wave" version lists no quantities, times or temperatures, so tell the user to check the instructions that came with theirs; check them for the exact fitting too. It fits over the four blades (slots aligned with the four blades); if it comes off when you lift it, it isn't seated.

**Peeling** – raw potatoes, carrots, beetroot, turnips; one type at a time. Not suitable: cooked or deep-frozen vegetables, thick skins (sweet potato), very thin skins (tomato).
- 200-800 g per batch, similar-sized pieces that fit through the lid opening (cut larger ones). Always 600 g water, optionally 1 tsp oil against foam. Lid and measuring cup on (TM5: simmering basket instead of the measuring cup).
- **4 min / speed 4 / normal direction (not reverse) / no heating.** Adjustable between 30 s and 6 min. Guide: fully peeled potatoes 4 min, scrubbed and half peeled 3 min, new potatoes 4 min.
- Afterwards: take out the vegetables and rinse them, remove dark spots or eyes, empty the water, take out and rinse the accessory.
- In Created Recipes write it as manual settings (time / speed 4 / no temperature); the Peeler mode may not be available there.
- The blade is sharp and the surface rough: hold the accessory by the plastic part.

**Slow cooking** – accessory fitted, reverse, speed 1, heating up to 100°C, fill to at most the 2.2 l mark, at most 800 g meat.
- Use less liquid than in a normal stew: nothing evaporates.
- Add an acid (lemon juice, tomatoes or vinegar) to protect the bowl against rust (Vorwerk's advice).
- Raw kidney beans and other legumes: boil at least 10 min at 100°C first.
- Brown beforehand if wanted, and trim the fat before cooking.
- Temperature and time are not given in the sources: take them from a similar Cookidoo slow-cook recipe (SKILL.md section 1, step 6), and say they are untested. Slow cook mode may not be available in Created Recipes, so write manual settings.

**Sous-vide** – accessory fitted, water at most up to the 2.2 l mark.
- Preheat the water first (about 10-15 min) and put the bags in only when the target temperature is reached.
- Add 1 level tbsp ascorbic acid or 30 g lemon juice to the water against rust.
- Bags must stay fully under water: use zip-lock sous-vide bags, not polyethylene sandwich bags. Take them out with tongs.
- Pat dry and sear afterwards for flavour and extra food safety.
- Times and temperatures are not given in the sources: take them from a similar tested Cookidoo recipe and keep core temperatures at or above the safe minimums in `reference/sensor-and-thermometers.md`. Never invent sous-vide times.

## 6. Stand mixer (KitchenAid and other brands)

Optional extra appliance, not a Thermomix accessory. Rules, models, tools, speeds and the split of work: `reference/stand-mixer.md`. Same principles as above: ask once in the profile question, never assume, never required, one tip line when it clearly helps.

## 7. Hand blender (Bamix and others)

Optional extra appliance. Rules and facts: `reference/hand-blender.md`. Same principles: profile question, never assumed, never required, one tip line when it clearly beats the Thermomix.
