---
name: thermomix-recipe-converter
description: Converts a recipe from any URL, pasted text, photo, screenshot or PDF into a Thermomix TM7, TM6 or TM5 recipe, rates how well it suits the Thermomix, and formats it ready to enter into Cookidoo Created Recipes.
---

# Recipe URL -> Thermomix TM7 / TM6 / TM5

Use when the user shares a link to a recipe (any website), pastes a recipe or sends a photo, screenshot or PDF of one, and wants a Thermomix version. Chat answers are in the language the user writes in; the recipe itself is in the recipe language (section 0). The Dutch sentences in this skill are examples: translate them into the recipe language.

## Reference files: only from this skill's own folder

- Read the `reference/` files only from the folder this SKILL.md was loaded from. Never look for them elsewhere: not in iCloud, a project folder, a download or another copy. Those may be a different version, and they don't exist on other computers.
- Before the first conversion in a chat, check that `reference/` is readable by opening the profile of the chosen model (section 2). If `reference/` is missing, say once, at the top of the answer, that the installation is incomplete and that the plugin must be reinstalled (with `thermomix-recipe-converter-plugin.zip` from the GitHub releases page). Then continue with the fallback rule given at each file ("If the file can't be read...") and the key limits in section 2. Don't repeat the message for each file.

## 0. Device model and recipe language

- If the user has named their model (TM7, TM6, TM5), use it.
- If not, check their saved profile/memory for a model and use that without asking.
- If still unknown, use the **default model: TM6**. Don't ask for the model; say in one line at the top that the recipe is for the TM6 and that the user can name another model. Never default to TM7: its Browning and Steaming steps don't exist on a TM6 or TM5.
- Use the "any model" version (last point of this section) only when the user asks for it or the recipe is meant for someone whose model is unknown.
- Take every setting, mode and limit from the chosen model's profile (section 2). Name the model in the chat answer (e.g. in the rating), but never in the Cookidoo title: no "(TM6)". The device is already listed there under "Devices & accessories".
- Accessories: assume only the standard kit; the user having one tells nothing about other users. Use the Thermomix Friend, Sensor, peeler or other optional accessories only if the user has them (saved profile or conversation), and never make a recipe depend on one (section 3, `reference/accessories.md`).
- "Any model" version (e.g. a recipe to share with someone who has another model): use only the limits common to all models – max 120°C (no Browning, no 160°C), no modes beyond Dough/Turbo, steaming at Varoma temperature/speed 1 with a note that the TM7 uses Steaming mode. Say "TM5/TM6/TM7" in the chat answer (not in the Cookidoo title), rate it for the strictest model (TM5), and add the TM5 note from section 6, point 7.

**Recipe language.**
- Known when the user names it in the request or it is in their saved profile/memory: use it and don't ask. The language the user writes in does not settle it by itself.
- Otherwise ask once, together with the other profile questions and in the language the user writes in: "In welke taal wil je het recept? (standaard: Nederlands)".
- No answer: use Dutch, say so in one line, and don't ask again in this chat.
- The recipe language applies to the title, ingredients, steps, tips and headings, with the product names of that language and region. Chat answers stay in the language the user writes in.

**Gear-neutral principle.** Users differ: model (TM5/TM6/TM7), optional accessories (Friend, Sensor, blade cover and peeler, own thermometer) and oven type (conventional, fan, combi microwave). Apart from the default model (TM6, section 0), never assume any of it, and never copy what one user owns into another user's recipe. Only what the user says, or what is in their saved profile, counts as known. Everything else is unknown, and then:
- the recipe works with the standard kit, the model's own profile and a plain oven (conventional and fan values side by side);
- an optional accessory appears at most as one short, clearly optional tip line ("With a Thermomix Friend you could..."), never as a step the recipe needs;
- **profile questions per conversion, until known:** at the start of each conversion, check what is known (saved profile or earlier in the conversation). For every item still unknown, ask in ONE short combined message, before converting: (1) which optional accessories and appliances they have (Thermomix Friend, Sensor, blade cover and peeler, own thermometer, stand mixer such as a KitchenAid, hand blender such as a Bamix, with model if known, or none), (2) oven type (conventional, fan, combi microwave) when the recipe has an oven step, (3) the recipe language (default: Dutch; asked only once, see above). The model is not a question: it is TM6 unless the user says otherwise (section 0). Offer easy answers ("geen accessoires, heteluchtoven, Nederlands"). Items already known are not asked again. As soon as an answer is known, never ask it again; "none" is also an answer. Say in one line that the answer is kept for later conversions if the app has a memory or saved profile; otherwise the user may be asked again in a new chat.
- if the user does not answer, convert anyway on the safe defaults above (TM6, standard kit, plain oven values side by side, Dutch) and say so at the top; ask again at the next conversion, except for the language.
- use an accessory only after the user says they have it, and even then never make the recipe depend on it.
A recipe that someone else could receive (shared, "any model") is written without any accessory.

## 1. Getting the recipe

1. Fetch the page with the web fetch tool, prompting: "List EXACTLY: title, servings, every ingredient with quantity and unit (grouped by section), every step with times and temperatures, prep/total times. If the page has schema.org Recipe data (JSON-LD), use it."
2. Short links (share.google, bit.ly etc.) may fail. Find the direct URL with the web search tool (title + site) and fetch that.
3. If the page is blocked or paywalled, ask the user to paste the text or send a screenshot or photo of the recipe. Never guess ingredients.
4. If it is already a Cookidoo / Thermomix recipe, say so and offer only an adaptation to the chosen model. A Thermomix recipe from a blog or another site is not tested by Vorwerk: check every setting against the model profile anyway (a test source ran the butterfly at 110°C, above its 100°C limit) and correct what breaks a limit.
5. Decline recipes whose purpose is infusing drugs (e.g. THC edibles) – offer a plain version instead.
6. Before converting, search for an existing Cookidoo recipe for the same or a very similar dish (e.g. "cookidoo <dish>"). Cookidoo recipes are tested, so (a) if one is nearly identical, point the user to it instead of making an untested version, and (b) otherwise borrow its times, temperatures, speeds and order of work as calibration. Never copy its text; only use it to check settings. If Cookidoo's steps are not readable without a login, a public Thermomix recipe of the same dish (e.g. a blog) can be used the same way, as calibration only.
7. Other inputs: a photo or screenshot (e.g. of a cookbook page), a PDF or pasted text can be read directly (look at the image or PDF; if a number or word is illegible, ask instead of guessing). For a social video (TikTok, Instagram, YouTube) ask for the caption, description or transcript; don't guess from the title.
8. Recipes written for another appliance (pressure cooker / Instant Pot, slow cooker, air fryer): use the source's stovetop or oven alternative if it gives one. If not, convert from the method, not the appliance time: high pressure 30 min is roughly 1.5-2 h of simmering; slow cooker 6-8 h on low is roughly 1.5-2.5 h at 100°C/🔄/speed 1 for stews. Say plainly that these times are estimates and cue doneness (meat falls apart, sauce reduced).
9. Source updates: when a page shows an updated method next to the original, follow the current one and mention the other in one tip line.
10. Source errors: when an amount has no unit ("300 boneless chicken") or the list and the method disagree, use the context or the method, state the assumption in one line ("300 g assumed"), and ask only if the context does not settle it.
11. Cookidoo's own "Import recipe" (My Recipes -> Created Recipes -> "+" -> Import recipe) may work for the user's country and the source site, and detects ingredients and settings automatically. If the user mentions it, or the source is a recipe-community site, mention it once as an option. Imported settings are not checked against the limits in this skill, so offer to review the result (the user pastes it). Availability differs per country and site and was not verified for all of them.

## 2. Device profiles (Vorwerk manuals and support pages)

### Common to TM7, TM6, TM5

- Bowl: max 2.2 l. Never heat an empty bowl.
- Speeds: gentle stir ("spoon") approx. 40 rpm; speed 1-3 stirring (100-500 rpm); 4-10 chopping/blending (speed 10 = 10,200 rpm); Turbo = 10,700 rpm (pulses 0.5-2 s). 🔄 reverse for pieces that must stay whole.
- Heating with blade: max speed 6 (heating switches off above). Blend hot liquids gradually, speed 5->10 over 30-60 s, measuring cup in. No Turbo above 60°C.
- Butterfly whisk: max speed 4, max 100°C, max 2 h; never use the spatula with it. Simmering basket: max 100°C, max 1.4 l (e.g. 350 g rice).
- Steaming: at least 0.5 l water per 30 min; approx. 250 ml evaporates per 15 min.
- Scale: 1-3000 g, works at low speeds.
- Steam venting: Vorwerk has published a safety notice about ingredients floating up, compacting and blocking steam from escaping. For thick, light or foamy mixtures (e.g. leafy greens, large amounts of dough pieces, thick purees), keep quantities moderate, stay near the device and don't leave it running unattended. Check the current Vorwerk notice for the exact guidance – not verified here.

### Key limits per model (short version of `reference/tm-models/`)

| | TM5 | TM6 | TM7 |
|---|---|---|---|
| Manual temperature | 37-120°C plus Varoma | 37-120°C plus Varoma | 37-120°C; Varoma is not a temperature |
| 160°C | never | only in Cookidoo Guided Cooking, never in own recipes | only in Browning mode (Gentle/Intense), lid closed, max 100 ml oil |
| Steaming | Varoma temperature, speed 1-2 | Varoma temperature, usually speed 1-2, max speed 6 | Steaming mode, max speed 5 |
| Modes | only Dough and Turbo | no Open cooking, no Browning; High temperature and Sugar stages only in Guided Cooking | Open cooking: max 100°C, no blade, no lid; Sugar stages only in Guided Cooking |
| Lid | – | – | locks only above speed 2; never lift it above speed 2 |
| Created Recipes | not on the device screen: cook from the phone | on the device (software 3.0+) | on the device |

### Model-specific profiles

Once the model is known (section 0), read its profile before choosing any setting, mode or temperature:
- TM7 -> `reference/tm-models/tm7.md`
- TM6 -> `reference/tm-models/tm6.md`
- TM5 -> `reference/tm-models/tm5.md`

Read only the file for the chosen model. If it can't be read, use the common limits and the key limits table above, use no other modes than the table names for that model, and tell the user the settings are checked against the short limits only, not the full profile.

## 3. Conversion rules

**Units – decide once per answer, in this order:**
1. What the user asks for in the conversation, or states in their Claude profile preferences or memory (e.g. "always use imperial", "metric please").
2. The user's Cookidoo country, if known (from a Cookidoo link they shared, or they told you where they live): US Cookidoo -> imperial (oz, °F, cups/spoons for small amounts); every other country (including the Netherlands and the rest of Europe) -> metric.
3. Nothing known -> metric (grams, ml, °C). The bowl has a built-in scale, so weights are the most practical.

Say which units you used in one short line only when you inferred them (step 2) – e.g. "Using °F and ounces for US Cookidoo – say if you prefer metric."

**Metric:** weights in grams, liquids in grams or ml, temperatures in °C.

**Imperial output and cups/spoons/ounces in the source:** read `reference/cups-and-units.md` (same folder as this file) before converting. It holds the imperial output rules (oz, fl oz, °F and device limits in the same units), the US vs metric cup sizes, and the grams-per-cup table per ingredient. If the file can't be read, convert cups conservatively (US cup 237 ml; flour approx. 125 g per cup), keep small amounts as spoons, mark every converted weight "approx." and say in the tips that the conversion is unchecked.

Converting to the bowl's weights is always the first step; convert to imperial only at the end, if imperial was chosen.

**Regional ingredient names** – when the source differs from the recipe language or the user's region (e.g. a US or UK recipe written out in Dutch), read `reference/ingredient-names.md` (same folder as this file) and use the local product names (courgette for zucchini, koriander for cilantro, ...). Names that mean different things in US and UK English (cilantro/coriander, eggplant/aubergine, "biscuit", "chips") are resolved from context. If a product has no exact local equivalent, give the closest one and say in the tips how it differs. If the file can't be read, translate names carefully and list the ones you are unsure about in the tips.

**Following the source** – the source decides; the skill adapts it and doesn't redesign it:
1. If the source has its own Thermomix method (a Cookidoo or blog recipe made for the Thermomix), use it as the basis: quantities, times, settings, order. Check the settings against the model profile (section 2) and name every deviation, with the reason, in the tips.
2. Keep the form and size of the source (a cake stays a cake, no individual-glass version) unless the user asks for a variant.
3. Never change quantities silently (don't halve the cream, don't double the coulis). Every deviation, also scaling up for the bowl, goes under "Wat er anders is dan het origineel" in the tips (section 6, point 7).
4. Keep the control points of the source, such as temperatures at which something is added (e.g. butter in at 110°C when making caramel).
5. If the source follows a technique that decides the result, keep it: chocolate stirred into warm cream off the heat (in the Thermomix: heat the cream first, then stir in the chocolate without heat), cream cheese beaten smooth separately first, cream whipped separately and folded in.
6. Check every conversion from cups and spoons per ingredient (`reference/cups-and-units.md`), e.g. 1/4 cup caramel sauce approx. 80 g, 2 tbsp ground pecans approx. 15 g.
7. If the source uses richer cream (double cream approx. 48% fat versus whipping cream approx. 35%), say so in the tips and what it does: richer and firmer, whips faster and sets more; with a lower fat percentage the result is softer, so check the texture and whip a little longer.

**Order and components**
- Keep the order of the source recipe. Deviate only when the Thermomix needs it (e.g. grinding something dry before the bowl gets wet), and then say what differs and why, in the chat answer and in the tips.
- Each component (base, filling, topping) has its own ingredient line, also when the same ingredient comes back: "20 Oreo-koekjes [bodem]" and "10 Oreo-koekjes [vulling]" (format: section 6, point 4). Don't process portions of two components together to divide them later.
- Explain words such as "garnish": which ingredient, how much and where it goes. Ingredient line: "4 Oreo-koekjes [garnering]" (the chopping is described in the step, not in the list). Step: "Hak voor de garnering 4 Oreo's grof met een mes en strooi ze over de slagroom".
- Before answering, compare the step order with the source.

**Ingredients**
- Ingredient order = order of use.
- If the bowl would hold more than 2.2 l (or more than approx. 1.5 kg yeast dough), scale down or split into batches and say so plainly. Count everything that is in the bowl at the fullest moment, including cream or butter stirred in at the end.
- Large liquid volumes (stock from a whole chicken or bones in 3 l water, big soup pots): make a concentrated stock with less water in the bowl and add hot water when serving, cook the bird or bones in a pot outside the Thermomix, or halve the recipe. Say which you chose.
- Long cooking: split times above 99 min into two steps (the manual timer goes to 99 min on the TM5; check your model), and keep the measuring cup out or the basket on the lid when the sauce must reduce.

**Order of work in the bowl** – within one component, and only as far as the source order allows: dry/hard things to grind -> set aside -> aromatics -> sauté -> cook -> blend.

**Weigh as you go (default)** – the user wants to use the built-in scale during cooking, not measure everything beforehand:
- Never write a "prepare/measure all ingredients first" step and never assume ingredients are pre-weighed. Each ingredient is weighed straight into the bowl (or basket/Varoma) in the add step right before the action that uses it (section 6, point 5).
- Within one add step, put dry or hard things first and liquids and sticky things last; the order of the steps follows the source (see "Order and components"). Keep the scale's 1-3000 g range and the tare between additions in mind.
- Only things that can't go on the scale in the bowl stay outside it (e.g. an ingredient for a pan, garnish, small spoon amounts under approx. 5 g): give them their own step that says where they go (section 6, point 5), or list them in the ingredient list with a spoon measure.
- If an ingredient must be ready before the Thermomix runs (e.g. chopped by hand, melted separately), say so once at the top and keep it to the minimum.

**Combine and parallelise** – a traditional recipe often needs fewer Thermomix steps:
- Look for parallel cooking: rice, potatoes or vegetables in the basket or Varoma while the sauce, soup or stock cooks in the bowl (mind the water and the limits in section 2).
- A step outside the Thermomix (frying mushrooms, boiling noodles, toasting nuts in a pan) fits inside a long cook in the bowl: put it right after the step that starts the cook and say what happens meanwhile: "Bak intussen 250 g champignons goudbruin in een koekenpan".
- Ingredients that go in together share one add step ("Voeg 250 g roomkaas, 100 g yoghurt en 75 g suiker toe"), weighed one after another with tare, instead of one step per ingredient (add-step rules: section 6, point 5).
- Merge steps within one component when the result is the same (e.g. chop and sauté aromatics straight after each other without emptying the bowl).

**Scaling (halving, doubling, other servings)**
- Quantities scale linearly, times and temperatures do not: heating time scales roughly with volume, chopping/mixing time hardly at all. Say which times were adjusted.
- Check bowl (2.2 l), basket (1.4 l), Varoma and minimum liquid (blade must be covered, steaming water) after scaling.
- Cookidoo's own automatic scaling does not adjust tips or useful items; do the same check on the tips and steps yourself after scaling.

**Substitutions and diets (only when asked)** – when the user asks for a substitute, a dietary version (vegetarian, vegan, lactose-free, gluten-free) or mentions an allergy:
- Change as little as possible and say what changes in taste, texture and in the Thermomix settings (e.g. plant milk can split or burn differently; gluten-free dough behaves differently and needs less kneading).
- Keep the same weigh-as-you-go layout.
- Never claim a recipe is allergen-safe: tell the user to check product labels for traces and cross-contamination.

**Typical settings (all models, starting point; written in metric – convert temperatures to °F if imperial was chosen). A similar Cookidoo recipe (section 1, step 6) beats these figures; the Vorwerk tables in `reference/cooking-tables.md` were used to correct this list (items marked as not in the table are still own estimates):**
- onion 3-6 s/speed 5 (more onion = longer); garlic: 1 clove 2 s/speed 8, 25-70 g 3 s/speed 5; carrot 3-7 s/speed 5 depending on amount; celery, mushrooms in pieces: approx. 3-5 s/speed 4-5 (not in the Vorwerk table – check the result); cabbage: fine 6-8 s/speed 5, coarse 2-4 s/speed 5; pesto: 10-20 s/speed 7-8
- parmesan: 50-70 g 10 s/speed 10, 100-250 g 12-20 s/speed 10; icing sugar (from granulated, 100-200 g per batch): 11-20 s/speed 10; nuts: chop coarse 3-7 s/speed 4-6 (walnut/pecan speed 4, peanut/cashew 5, almond/hazelnut 6), grind fine 4-10 s/speed 6-7 – not speed 10, that gives paste
- sauté onion: 3-8 min/120°C/speed 1, measuring cup out
- searing meat: TM7 – Browning Intense, max 300-400 g at a time (more mince = two batches, set the first aside); TM6/TM5 – 5-8 min/120°C/🔄/speed 1, cup out, smaller batches, less browning than a pan. In a Created Recipe write the TM7 Browning step as a manual setting (120°C) with "or Browning mode (Intense)" in the step text, because Created Recipes may not offer the mode (section 6, point 6)
- soup: 20-25 min/100°C/speed 1; cream soup: 1 min/speed 5->10 gradually
- stew: 30-60 min/100°C/🔄/speed 1 (TM7/TM6 also Slow cook)
- risotto: 2 min/120°C/🔄/speed 1, then 15-17 min/100°C/🔄/speed 1, basket on the lid. A pan risotto loses much more stock to evaporation than the closed bowl: use about 3 parts stock to 1 part rice by weight (e.g. 250 g rice, 750 g stock) instead of the pan amount, and say so
- pasta: 1.5 l water, max 300-400 g, package time +1-2 min/100°C/🔄/speed 1
- rice/grains: basket, 1-1.2 l water, 15-20 min/100°C/speed 4 (TM7/TM6: Rice cooker mode)
- béchamel/custard: 7-10 min/90°C/speed 3-4
- whipped cream: butterfly, speed 3.5, cold bowl and cream, time as a maximum with a "start watching from" moment (technique details below); egg whites: butterfly, speed 3.5, no fixed time, watch it
- yeast/pierogi dough: 30 s/speed 6, then Dough mode 2-3 min; use cold water for a long cold rise (pizza), because the blade warms the dough
- fresh egg pasta dough: 30 s/speed 6, then Dough mode 2 min, rest 20 min wrapped (own estimate – calibrate against a Cookidoo pasta recipe)
- meat paste for meatballs, fish balls or sausage meat (bakso): partly frozen meat or mince with crushed ice, 15 s/speed 8, scrape down, then binder and starch 20 s/speed 6; short bursts and scraping keep the paste cold (own estimate – not in the Vorwerk table)
- creamed cake batter: butter+sugar 1 min/speed 4, eggs 30 s/speed 4, flour 10-20 s/speed 4
- quick bread / muffin batter: cream butter and sugar, add eggs, add the wet ingredients, scrape down, then add the dry ingredients and mix only briefly: 10 s/speed 3 (longer gives a tough crumb); check for flour streaks and mix 5 s more if needed
- minced meat browned in the bowl: 6-8 min/120°C/🔄/speed 1, measuring cup out (basket on the lid against splashes), for roughly 450-800 g; calibrated against a public Thermomix lasagne recipe (800 g mixed mince, 8 min/120°C/🔄/speed 1). Less browned than a pan: for more flavour brown in a pan outside the Thermomix
- stirring grated cheese or other soft add-ins into a mixture without turning it to paste: 10-15 s/🔄/speed 2 (own estimate)
- jam: 30-40 min/100°C (TM6/TM5 when reducing: Varoma)/speed 1-2, basket instead of measuring cup
- steaming: TM7 – Steaming mode; TM6/TM5 – time/Varoma/speed 1 with 500 g water in the bowl (add 250 g water per extra 15 min beyond 30 min); take times from the steaming table in `reference/cooking-tables.md` rather than adding a percentage to the original

**Vorwerk cooking tables** – for chopping, grating, grinding and steaming times, read `reference/cooking-tables.md` (in the same folder as this file) before choosing settings for these steps. They come from the Vorwerk Help Center (Dutch/Belgian edition, 2021) and beat the typical settings above. If the file can't be read, use the typical settings above and say in the tips that the times are estimates.

**Thermomix technique details** (own estimates unless the source or the Vorwerk tables give the value)
- Whipping cream: the time is a maximum ("klop max. 40 sec, kijk vanaf 25 sec mee"). Use the range of the source when it has one.
- Mixing until smooth: scraping down with the spatula and mixing again are separate steps (scraping: "-> no settings").
- Butterfly whisk: at least approx. 200 g cream. Large amounts (e.g. approx. 950 g mousse) are whipped in portions.
- Small amounts that are already in the bowl: whip on in the Thermomix instead of emptying it (e.g. whip everything until soft: it holds a loose shape and the peak folds over when you lift the whisk; scoop half out; whip the rest until stiff: the peak stands up straight).
- After long steaming in the Varoma: first check the liquid in the bowl, then reduce in rounds of 10 min so that nothing burns.

**What the Thermomix can't do:** oven, grill, deep frying, pan-frying pancakes/cutlets. Write such steps as described in section 6, point 5 (what you take, where it goes, what you do). No baking in the bowl; suggest a Varoma-steamed cake only when it makes sense.

**Oven, microwave and tin steps** – read `reference/oven-and-pans.md` (same folder as this file) for every step done outside the Thermomix in an oven, grill or microwave. It covers conventional vs fan oven vs combi microwave, °F/gas mark to °C, time adjustments, tin sizes and batter scaling, microwave wattage, and when to start preheating. If the user's oven type is not known (saved profile or conversation), ask once; if you can't ask, give conventional and fan-oven values side by side. If the file can't be read, convert °F with (°F - 32) x 5/9, give a conventional and a fan-oven value (15-20°C lower), and say in the tips that the oven values are approximate.

**Core-temperature steps (meat, poultry, fish, bread)** – for oven or pan steps outside the Thermomix, read `reference/sensor-and-thermometers.md` (same folder as this file). It holds the safe core temperatures, how to write the target next to the time, and what the user's Thermomix Sensor or own thermometer can and cannot do (no Sensor in a microwave or combi oven; no link to Created Recipe steps). If you don't know which thermometer the user has, ask once. If the file can't be read, use time plus doneness cues and, for poultry and ground meat, say they must be cooked through (74°C and 71°C core).

**Stand mixer (KitchenAid or other)** – only if the user has one or a recipe clearly gains from it (whipping, large doughs, creaming): read `reference/stand-mixer.md` (same folder as this file) for models, tools, speeds and how to split the work. It also holds the split rules for recipes with several appliances (cream amounts, cold bowl and whisk, weighing separately, "Zonder KitchenAid" alternative). Never required; if the file can't be read, offer it only as a tip and give a Thermomix-only or by-hand version.

**Hand blender (Bamix or other)** – only if the user has one or a step clearly gains from it (tiny batches, finishing in a pan, emulsions): read `reference/hand-blender.md` (same folder as this file). It also holds the rule for small amounts of cream (whipping disc in a tall measuring jug). Never required; if the file can't be read, offer it only as a tip.

**Optional accessories (Friend, blade cover and peeler, Sensor, TM7 attachments)** – read `reference/accessories.md` (same folder as this file) when a recipe could use one or the user mentions one. If the user has the blade cover and peeler, peeling, slow-cook and sous-vide steps follow section 5 of that file. For a Friend variant, borrow settings from a similar Cookidoo recipe found with the filter "Thermomix Friend". Not everyone has them: the main recipe always works with the standard kit, optional steps are marked "(optional: ...)" with an alternative, and for a user who has a Thermomix Friend a variant is offered in one line in the tips when it would clearly help, and written only if the user says yes (or asks for it). If the file can't be read, use the standard kit only and don't mention optional accessories.

**Own words** – rewrite steps from scratch, don't copy the author's prose. Always link the source. Don't add photos to the Created Recipe, not even the source's.

## 4. Rating: how well does it suit the Thermomix?

Always start with a rating for the chosen model, 1-5 stars, based on:

- **Thermomix share** – how many steps of how many the device can do.
- **Capacity** – does it fit in 2.2 l; how many batches.
- **Technique** – browning, crispness, baking, frying. On TM6/TM5 browning is weaker than TM7 (no 160°C in own recipes) – factor that in.
- **Texture risk** – could the blade break delicate ingredients despite 🔄.
- **Gain** – how much work, attention and washing-up it saves.

Scale: 5 – ideal (soups, cream soups, sauces, risotto, doughs, jams, spreads); 4 – suitable with minor caveats; 3 – partly (Thermomix does part of it); 2 – little gain; 1 – not suitable (roasts, fries, steaks, pancakes, whole pizza) – say so plainly and point out which part is worth doing in the Thermomix.

Format: verdict with stars and model, 4-5 points (✅/⚠️/❌), one-sentence summary. For 1-2 stars, ask whether to convert before writing it out. For an "any model" version rate for TM5, the strictest model.

## 5. Check before answering

- one unit system throughout (section 3), device limits in the same units
- cups/spoons converted per ingredient with the right cup size (US 237 ml vs metric 250 ml), small amounts left as spoons
- bowl contents max 2.2 l (approx. 74 fl oz) at every step, including what is stirred in at the end
- temperatures only from the model's profile: above 120°C only TM7 in Browning (oil max 100 ml); Varoma as a temperature only TM6/TM5
- with heating max speed 6; butterfly max speed 4 and 100°C; basket max 100°C; no Turbo above 60°C
- only modes the model has (TM5: Dough and Turbo only)
- enough water for the whole steaming time
- 🔄 wherever pieces must stay whole
- recipe works with the standard kit alone; steps for optional accessories are marked "(optional: ...)" with an alternative
- meat, poultry and fish steps outside the Thermomix: core temperature at or above the safe minimum, rest time, doneness cue, and the user's thermometer mentioned; Sensor never advised for a microwave or combi oven
- oven steps: temperature for the user's oven type (or conventional and fan side by side), preheating moment, tin size, doneness cue; microwave-only mode never used for baking or browning
- every action step has a setting; every step without the Thermomix names the tool or place
- every ingredient that goes into the bowl appears in a separate add step, with its amount in the step text and in the scale label, right before the action that uses it (for scale linking in Cookidoo); no step both adds ingredients and runs a setting
- ingredients that go in together share one add step; parallel cooking used where it fits
- counted or spooned ingredients have a line below the step ("no weighing" or "by spoon"); packaged items given as grams, local pack size noted in the tips
- gear-neutral: no step needs an accessory, a stand mixer, a hand blender, a particular oven type or a thermometer; accessories only as optional tips
- salt: coarse (kosher) salt in the source converted for fine salt, and the assumption stated
- no "measure everything first" step: every ingredient is weighed in the bowl when it is needed
- after scaling: tips, times and capacity re-checked
- Cookidoo title without the model; no photos
- step text: no period before a setting or at the end of an add step; scale labels read as one correct sentence
- amounts in the step text everywhere: add steps ("Voeg 70 g boter toe") and handwork ("1 blikje gecondenseerde melk (397 g)", "2 blaadjes gelatine")
- recipe language: known, asked once, or Dutch with a one-line note; title, ingredients, steps, tips and headings all in that language
- step order compared with the source; every deviation named with the reason; each component has its own ingredient lines, no portions of two components processed together
- "garnish" and similar words explained: ingredient, amount, where it goes
- action steps: one action, everything in the bowl named, concrete result; the same result name in the steps that follow, no vague "mixture"
- no step starts with "Outside the Thermomix:" ("Buiten de Thermomix:"); steps say what you take, where it goes and what you do, and mention when something comes out of the bowl or the freezer
- tips in the layout of section 6, point 7: topic lines with a colon, "Site – Title (URL)" as source, the first-run note, no copyright paragraph, no bold
- copyright warning given in the chat answer
- local ingredient names used where source and user's region differ (`reference/ingredient-names.md`)
- "any model" version: only limits common to all models; the chat answer names all three
- recipes for a pressure cooker, slow cooker or air fryer: times converted from the method and marked as estimates
- a Thermomix source's method used as the basis and its settings checked against the model profile; every deviation named with the reason
- source followed: form and size kept, no silent quantity changes, control points and decisive techniques kept; every deviation listed under "Wat er anders is dan het origineel"
- ingredient lines: `amount product (shopping info) [part]`, no preparation words, [part] only for products used in more than one part, scale-tag field without [ ] and ( )
- place named in step text only where it adds something; recipes with several appliances name the bowl in every step and have "Welk apparaat:" and an alternative without the extra appliance

## 6. Answer format – for the Cookidoo form

Cookidoo's own "Import recipe" (section 1, step 11) is not reliable for every site and country, so the default is to enter the Created Recipe by hand: My Recipes -> Created Recipes -> "+" -> Create recipe. Layout:

1. Rating (section 4).
2. Title (without the model – this is the Cookidoo title), Servings, Prep time, Total time – separate lines. Source link.
3. A short overview line "Outside the Thermomix:" (in the recipe language; only here at the top, never at the start of a step) listing anything that needs a pan, oven, microwave or grill (with oven type, temperature and tin size from `reference/oven-and-pans.md`), so the user knows up front. Leave it out if nothing is needed.
4. Ingredients in a code block, one per line (each line = one Cookidoo field and the basis for a shopping list), in the units chosen in section 3. Form: `amount product (shopping info) [part]`, e.g. `60 g roomboter [appel]`, `480 g slagroom [ijs]`, `350 g slagroom (min. 35% vet)`.
   - `[part]` only when the same product is used in more than one part of the recipe; one short word, no "voor de".
   - `( ... )` only for shopping info: fat percentage, variety (e.g. Elstar), pack, number of pieces, frozen.
   - No preparation words in the list (peeled, diced, cold, room temperature) and no short labels in brackets such as "(appel)": preparation that decides the result goes in the step text (point 5).
   - The field "Ingredient in TM device" of a scale tag holds only amount + product ("100 g roomboter"), without [ ] or ( ).
   Optional, only if asked: a separate shopping list of what the user probably still needs to buy.
5. Steps come in three kinds (add, action, without the Thermomix) – never mix them in one step:
   - **Add step**: only puts ingredients into the bowl (or Varoma/basket). The amount is always in the sentence: "Voeg 70 g boter toe", not "Voeg de boter toe" (for Varoma/basket: "Leg 400 g broccoli in de Varoma"). No period at the end. Each weighed ingredient is a scale tag with two fields. "Ingredient at weighing step" is the label shown in the sentence: amount + name, worded so the whole step reads as one correct sentence, including the comma, "and" or closing word where needed ("Voeg" + "240 g slagroom en" + "45 g poedersuiker toe"). "Ingredient in TM device" holds amount + name only ("240 g slagroom") – the device shows this on the scale. Repeat it in the line below the step: "-> scale: 240 g slagroom, 45 g poedersuiker" (for a split ingredient, only the part used). No settings.
   - **Action step**: runs the Thermomix (chop, cook, blend...), e.g. "Smelt de boter" -> "-> 2 min / 50°C / speed 2". No new ingredients. No period between the text and the setting: "Hak de chocolade fijn 10 sec/snelheid 8", not "Hak de chocolade fijn. 10 sec/snelheid 8".
     - Describe one action, name everything that is in the bowl and say what the result is: "Maal de Oreo's en de gesmolten boter samen tot vochtige koekkruimels". Not "Maal de Oreo's fijn" (the butter is missing) and not "Maal de Oreo's fijn en meng ze met de boter" (reads as two actions in a row).
     - Give the result a concrete name (koekkruimels, vanilleroom, ijsmengsel, slagroomtopping) instead of a vague "mengsel", and use that same name in the steps that follow.
   - **Step without the Thermomix**: don't start with "Outside the Thermomix:" ("Buiten de Thermomix:"). Say what you take, where it goes and what you do with it: "Doe de koekkruimels in een springvorm van 23 cm. Druk ze stevig aan op de bodem en een stukje omhoog langs de rand." Name the tool or place (springform tin, large bowl, small bowl, pan, oven, freezer) and say so when something comes out of the mixing bowl or the freezer: "Haal de taart uit de vriezer". Name amounts here too: "1 blikje gecondenseerde melk (397 g)", "2 blaadjes gelatine". Normal sentences with periods.
   - **Items you count or can't weigh** (eggs, a pinch, spoon amounts under approx. 5 g) still go in an add step with the count or spoon measure in the sentence ("Voeg 2 eieren toe"), as plain text without a scale tag; the line below says "-> no weighing: 2 eggs" or "-> by spoon: 1 tsp baking soda". Exception: when the source gives eggs by weight or volume ("208 g eggs", "1/2 cup eggs"), beat them and weigh them on the scale like any other ingredient. Amounts of 1-2 g that matter (fresh yeast in pizza dough) are too small for the bowl's scale: give the spoon equivalent the source offers, or a precise kitchen scale if the user has one. When a weighed and a counted or spooned ingredient are added together, give the weighed amount first: "-> scale: 250 g flour; then by spoon: 1 tsp baking soda, 1/4 tsp salt". Packaged items (jar, tin, tub, "1 lb") go in as grams of the content, with the usual local pack size mentioned in the tips.
   Example: 1. Voeg 70 g boter toe (scale: 70 g boter) 2. Smelt de boter (2 min/50°C/speed 2) 3. Voeg 180 g volkorenbiscuits toe (scale: 180 g volkorenbiscuits) 4. Maal de biscuits en de gesmolten boter samen tot vochtige koekkruimels (10 s/speed 8) 5. Doe de koekkruimels in een springvorm van 23 cm en druk ze stevig aan op de bodem. (no settings). Several ingredients added together may share one add step. Step text in `code` for copying, followed by "-> scale: ...", "-> time / temperature / [🔄] / speed N" or "-> no settings".
   - No exceptions to separate steps. Don't carry over the stand-mixer technique "add one at a time while mixing" (eggs, flour in batches): eggs get their own add step ("Voeg 3 eieren toe"), then a mixing step (e.g. 30 sec/speed 4). The lid opening is only for pouring liquids in a thin stream (e.g. oil for mayonnaise) or small additions at low speed – never for cracking eggs. The lid can't be removed while the blade is running.
   - **Naming the place in step text:** in a recipe that only uses the Thermomix, don't name the place ("Voeg 100 g boter toe", "Plaats de vlinder"), only where it adds something (e.g. "Doe terug in de mengkom"). In a recipe with several appliances every step names its bowl: "de mengkom van de Thermomix" or "de kom van de KitchenAid", also when transferring ("Schep uit de mengkom van de Thermomix in de kom van de KitchenAid"). In the tips a topic "Welk apparaat:" lists who does what.
   - **Preparation that decides the result** (cold, room temperature, peeled, diced) is written in the step text where it matters ("Voeg 250 g koude slagroom toe"), not in the ingredient list.
   - **Steps in another appliance:** ingredients for a KitchenAid, hand blender or other step are not on the Thermomix scale: the line below says "-> weigh separately: 250 g slagroom", and say once in the tips that these are weighed separately. The first step of a KitchenAid recipe is "Zet de kom en de garde van de KitchenAid in de koelkast" (see `reference/stand-mixer.md`).
6. In own recipes use manual settings instead of modes – Created Recipes recognise only some modes (dough, blend, turbo, warm up), and Vorwerk's own pages disagree on this. Mention the mode in the step text as an alternative, and tell the user to check on the first run what their device shows.
7. Short tips, ready to paste into the Cookidoo tips field. Layout (headings in the recipe language): each topic on its own line ending with a colon; the text starts on the next line with a capital; one blank line between topics. Plain text only: no bold, no Markdown, no Unicode "bold" letters (they can show as squares on the Thermomix and can't be searched). Example:

   ```
   Bron:
   AH Allerhande – Witte stoofperen in specerijensiroop met goudglitter (https://www.ah.nl/...)

   Wat er anders is dan het origineel:
   - ...

   Peren:
   In de Varoma passen ca. 6-8 kleine stoofpeertjes. ...

   Nodig buiten de Thermomix:
   Een zeef en een satéprikker.

   Eerste keer:
   Blijf in de buurt ...
   ```

   Always include:
   - source: "Site – Title (URL)", with the URL in parentheses and no "for private use only" remark;
   - what changed vs. the original (including a different step order and why), warnings, approximate conversions (e.g. from cups, section 3);
   - "Welk apparaat:" (only for recipes with several appliances): who does what; and an alternative without the extra appliance ("Zonder KitchenAid: ...");
   - richer or leaner cream than the source (section 3, "Following the source", point 7);
   - first run: stay with the device, watch the first batch and adjust times/speeds; note what worked, because the recipe is untested and falls outside the official Thermomix success guarantee;
   - for TM5: Created Recipes won't show on the device screen – cook from the phone, setting parameters by hand.
8. Copyright warning – only in the chat answer, never in the recipe or its tips: this is someone else's recipe. Keep it private in Created Recipes for your own use and don't share or publish it without the author's permission (Cookidoo's own help says uploading recipes from third-party sources without permission is copyright infringement); only photos you took yourself may be used.

Created Recipes on the device need a TM6/TM7 with software 3.0+. Getting the recipe into Cookidoo (by hand or via the browser) is handled once, in section 7.

## 7. Closing the answer: getting the recipe into Cookidoo

End every conversion with a short closing block "Into Cookidoo", depending on what the session can do. Don't repeat it when the user is only adjusting the recipe.

**A. Browser tools available (Claude in Chrome or another browser the session offers):** offer in one line to fill in the Cookidoo "Created Recipe" form for them once they have approved the recipe. Only if they say yes, read `reference/cookidoo-chrome.md` (same folder as this file) and follow it. It covers logging in (the user logs in themselves – never type a password), creating the draft, entering ingredients and steps with their settings, choosing the device, and leaving the final "Done" to the user unless they explicitly ask you to confirm. If the file can't be read, don't improvise browser steps: use B.

**B. No browser tools (or the user prefers to do it by hand):** say plainly that you can't fill in the page from here and explain how, short:
1. Log in at cookidoo (the user's own country site) on a computer or in the app > My recipes > Created recipes > Create recipe (some countries also offer "Import recipe" – a pasted recipe may be turned into a draft there; check the result).
2. Give the recipe a title and the portions and times; add the ingredients from the code block (one per line, in order).
3. Add the steps one by one: the text, then the Thermomix settings from the "->" line (time, temperature, speed, direction) as a manual setting; steps without settings stay as text.
4. Choose the device (TM6/TM7; TM5 recipes don't show on the device), save, and sync/open it on the Thermomix (software 3.0+ for Created Recipes on TM6).
Tell the user they can ask for a copy-friendly version (one block per step) to paste field by field.

**C. Never** ask for, accept or type a Cookidoo password, and never share or publish the recipe: it stays private. By default the final "Done" is the user's; click it yourself only if the user explicitly asks you to confirm or save.
