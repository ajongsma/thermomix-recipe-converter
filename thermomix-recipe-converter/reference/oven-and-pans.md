# Oven, microwave and pan conversions

Used by the thermomix-recipe-converter skill (SKILL.md, section 3) for every step that happens outside the Thermomix in an oven, grill, combi microwave or baking tin. All values are general guidance, rounded to what ovens can be set to; the user's own manual and doneness checks (colour, skewer, internal temperature) always win over the time given.

## 1. Which oven does the user have?

Decide this first for any oven step:
1. Use the oven type the user stated or has saved (conventional, fan oven, combi microwave).
2. If unknown and the recipe has an oven step, ask it as part of the profile question at the start of the conversion (SKILL.md, gear-neutral principle), until answered: "Do you have a conventional oven (top/bottom heat), a fan oven, or a combi microwave?" Then give the values for that type.
3. If you can't ask, give conventional and fan-oven values side by side.

| Oven type | What it does | How to adapt |
|---|---|---|
| Conventional (top/bottom heat) | The usual reference for written recipes | Use the recipe temperature as written (convert °F/gas mark, section 2) |
| Fan oven (hetelucht) | Hot air circulates, cooks faster and browns more | Conventional recipe: 15-20°C lower and check 5-10 min earlier (or about 10% shorter). If the recipe already says "fan" or "convection", use it as written and add 15-20°C for a conventional oven |
| Combi microwave (microwave + hot air + grill) | Several modes in a small cavity | See below |

### Combi microwave – what is different
- **Microwave-only mode does not brown or crisp.** Never use it as a replacement for baking or roasting. It is fine for melting, softening, reheating, steaming vegetables and cooking fish gently.
- **For baking and roasting use the hot-air mode** with the fan-oven adjustment above. Use combined microwave + hot air or grill modes only if the manual or recipe says so, and follow the manual's power levels.
- **Small cavity and turntable:** measure the cavity and the turntable before choosing a tin. The pan must be able to rotate freely. Scale the batter to the smaller pan (section 4) and check earlier.
- **Metal:** metal tins and foil are usually only allowed in hot-air or grill mode, not when the microwave is on. Check the manual before using them.
- **Maximum temperature** is often lower than in a full-size oven. For recipes that need very high heat (pizza, some breads), say that the result will be less crisp or take longer.
- **Preheating** is usually faster than in a full-size oven; check the manual.
- **Thermometers:** the Thermomix Sensor is not allowed in microwaves or combination ovens (Vorwerk FAQ). See `reference/sensor-and-thermometers.md` for alternatives.

## 2. Temperature conversions

°C = (°F - 32) x 5/9. Round to a setting the oven offers (usually steps of 5 or 10).

| °F | Conventional °C | Fan oven °C |
|---|---|---|
| 300 | 150 | 130-135 |
| 325 | 165 | 145-150 |
| 350 | 175-180 | 160 |
| 375 | 190 | 170-175 |
| 400 | 200 | 180-185 |
| 425 | 220 | 200 |
| 450 | 230 | 210 |
| 475 | 245-250 | 225-230 |
| 500 | 260 | 240 |

UK gas marks (approx.): 1 = 140°C, 2 = 150°C, 3 = 160°C, 4 = 180°C, 5 = 190°C, 6 = 200°C, 7 = 220°C, 8 = 230°C, 9 = 240°C.

Home ovens often deviate from the set temperature; for baking an oven thermometer is worth recommending once.

## 3. Time

- Conventional: use the recipe time as a range, check at the early end.
- Fan oven or combi hot-air mode: check 5-10 min earlier, or about 10% shorter for long bakes.
- Always give a doneness cue next to the time (golden brown, skewer comes out clean, juices run clear, internal temperature for meat if the source gives one).

## 4. Tins and pans

| US size | Metric |
|---|---|
| 8-inch round | 20 cm |
| 9-inch round | 23 cm |
| 10-inch round | 25 cm |
| 12-inch round | 30 cm |
| 8 x 8 inch square | 20 x 20 cm |
| 9 x 13 inch | 23 x 33 cm |
| 9 x 5 inch loaf | 23 x 13 cm |
| 1 inch | 2.54 cm |

If the user's tin differs from the recipe's (especially in a small combi microwave):
- Scale the batter by area: factor = new area / old area (round: pi x r x r; rectangle: length x width). Example: 23 cm round (approx. 415 cm2) to 20 cm round (approx. 314 cm2) = factor 0.76.
- Keep the batter depth about the same and fill cake tins no more than about half to two-thirds, to leave room to rise.
- A deeper layer needs longer and a slightly lower temperature, a thinner layer less time. Say that you adjusted and check early.
- After scaling the batter, check the Thermomix steps too (bowl capacity, section 3 scaling rules in SKILL.md).

## 5. Microwave power

Recipes for the microwave state a wattage. Time for your oven = recipe time x recipe watts / your watts. Example: 3 min at 1000 W becomes about 3 min 45 s at 800 W. Use short intervals and check, since microwaves differ.

## 6. Putting it in the recipe

- In the step before the Thermomix step that ends shortly before the oven is needed, add: "Verwarm intussen de oven voor op X°C (type)." A full-size oven usually needs about 10-15 min; a combi microwave is often faster – check the manual.
- Write the oven step with the user's oven type first and the alternative in brackets, for example: "Zet de springvorm in het midden van de oven en bak de cake 30-35 min op 160-165°C (hetelucht) [180°C boven- en onderwarmte], tot een satéprikker er schoon uitkomt." Don't start the step with "Outside the Thermomix:" (SKILL.md section 6, point 5).
- Mention the tin size and, if it was adjusted, the batter scaling factor.
- Put every oven-related temperature in the unit system chosen in SKILL.md section 3.
