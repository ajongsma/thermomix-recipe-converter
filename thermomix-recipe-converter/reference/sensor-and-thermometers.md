# Core temperature: Thermomix Sensor and own thermometers

Used by the thermomix-recipe-converter skill (SKILL.md, section 3) for steps outside the Thermomix where doneness is better judged by core temperature than by time: meat, poultry, fish, bread, and some sweet work. The Thermomix itself only measures the bowl, so a probe is the right tool for oven and pan steps.

## 1. What the user may have

The Sensor is an optional accessory: never assume it (see `reference/accessories.md`).

Check the user's saved profile or the conversation. If still unknown after the profile question at the start of the conversion (SKILL.md, gear-neutral principle), write time plus doneness cue as the main instruction and one line with the core temperature target for "a thermometer, if you have one". The possibilities are:
- **Thermomix Sensor** (Vorwerk's Bluetooth probe),
- **a separate thermometer** (instant-read pen or leave-in probe),
- neither (then use time plus the doneness cues).

## 2. Thermomix Sensor – facts (from Vorwerk's FAQ pages, a stored copy; check the current manual)

- Bluetooth thermometer with **two measuring points**: a core sensor about 2 cm from the tip (inside the food) and an ambient sensor in the black ceramic edge.
- For oven, pan, grill and barbecue, also outside the bowl.
- **Limits:** the ambient sensor must not exceed 275°C; the core sensor must not be heated above 100°C (so it is for food cores, not for hot fat or direct heat).
- **Not allowed in microwaves, combination ovens or pressure cookers** (Vorwerk FAQ). For a combi microwave this means: don't put the Sensor in it, even in hot-air mode, unless the manual says it is allowed.
- A steel pot is fine unless closed with a steel lid (blocks the signal); a covered baking dish needs a non-metallic lid.
- **TM6:** full Guided Cooking support via Sensor Mode. **Other models:** the Cooking Center app (any model; the TM5 has no Bluetooth, so app only). The pages I read do not mention the TM7; the TM7 profile in this skill lists a Sensor mode – check the manual for your model.
- **Created Recipes: no direct integration.** A step in a Created Recipe cannot start Sensor Mode. So write the target in the step text and tell the user to start Sensor Mode (TM6) or the Cooking Center app separately.
- **Placement:** the reference notch must be inside the food, the core sensor in the thickest part of the meat (not touching bone or the pan). For rising dough keep the notch about 1 cm below the surface of the batter; use the silicone holder for liquid batter.
- Battery lasts up to about 24 h; a full charge takes about 2 h. Keep the charger within 1 m of the probe (it repeats the signal); the TM6 can be 1-50 m away. Only one Sensor can be paired with the TM6 at a time (Settings > Connecting devices). Cookidoo can be filtered for recipes that use the Sensor (product page: thermomix.com/pages/thermomixsensor).
- Cleaning: probe and holder are dishwasher safe, but hand-washing the probe is recommended; never put the charger in the dishwasher or water.

## 3. Own thermometer (instant-read pen or leave-in probe)

- Insert into the thickest part, tip in the centre, not touching bone, fat pockets or the pan.
- Instant-read pens are usually **not oven-safe**: read quickly with the oven door open, and take the pen out. Only leave-in probes designed for ovens stay in.
- Check the thermometer once in ice water: it should read about 0°C. A pen that is off should be corrected for, or replaced.
- Microwave: don't put a metal probe in a microwave or combi microwave while the microwave is on.

## 4. Target temperatures

Food-safety minimums (US federal guidance, foodsafety.gov, which also lists the rest times; I did not find an equivalent °C table from Belgian or Dutch authorities, so use these as a safe baseline and follow local guidance if the user quotes it):

| Food | Core temperature | Rest |
|---|---|---|
| Beef, veal, lamb, goat: steaks, roasts, chops | 63°C (145°F) | 3 min |
| Pork: steaks, roasts, chops; raw ham | 63°C (145°F) | 3 min |
| Ground meat and sausage | 71°C (160°F) | – |
| Poultry (all cuts, ground, stuffing) | 74°C (165°F) | – |
| Fish, whole or fillet | 63°C (145°F), or flesh opaque and flakes with a fork | – |
| Egg dishes (frittata, quiche) | 71°C (160°F) | – |
| Casseroles, leftovers (reheated) | 74°C (165°F) | – |
| Rabbit, venison | 71°C (160°F) | – |

- Shellfish: cook until opaque, mussels and clams until the shells open.
- Cooking to a lower "doneness" (rare, medium) is the user's own choice and lies below these minimums for some meats. Mention that this is their decision; never present a lower value as the safe default, and don't suggest it for poultry, ground meat, pregnant, elderly, young or ill eaters.
- Carry-over: the core often rises a few degrees while resting. For steaks and roasts the pull temperature can be a bit below the final one, but state the final target and the rest time.

Other common guidelines (typical baking and sugar-work values, approximate, not verified here; always keep the time and the visual cue as well):
- Lean bread (baguette, country loaf): about 96-99°C in the centre; enriched bread (brioche, milk bread): about 88-93°C.
- Jam setting point: about 104-105°C (also useful in the Thermomix bowl).
- Egg custard (crème anglaise): about 82-85°C, don't boil.

## 5. How to write it in the recipe

- Write the target next to the time, never instead of it: "Outside the Thermomix: Roast about 25-30 min at 180°C (fan oven 160-165°C) until the core reaches 74°C (poultry), checked with your Sensor or thermometer in the thickest part."
- Add the rest time and a doneness cue (juices run clear, flesh flakes, golden crust).
- If the user has the Thermomix Sensor: add one line that it can't be linked to a Created Recipe step; the user starts Sensor Mode (TM6) or the Cooking Center app separately and sets the same target there.
- If the oven is a combi microwave: say once that Vorwerk does not allow the Sensor in microwaves or combination ovens (section 2) and suggest an oven-safe thermometer or time plus cue instead. If the user says they already use the Sensor in the oven (hot-air) mode without problems, don't repeat the warning every recipe and don't forbid it; it is their choice, and it is their own responsibility. Never advise it yourself, and never when a microwave mode is on (metal probe, microwave radiation). Always keep time and doneness cue in the text as well, because a metal cavity can disturb the Bluetooth signal.
- If imperial was chosen, give °F first and the same value in °C in brackets.
