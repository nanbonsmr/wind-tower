# Twist & Tune Tower at 22 cm: scaled-down dimensions

The original design is about 50 cm tall once the base and springs are added. This version keeps the same idea and the same 9 levels, but the **whole model, from the table to the top plate, is 19.2 cm tall** (19.7 cm with the roof crown). That fits a printer with a 22 cm build height and an ordinary desk fan.

The tower is scaled to **0.4×** (40 %). **There are no springs**: level 0 is glued onto the top of a **pyramid base**, 16 × 16 cm at the bottom, 7 × 7 cm on top and 3 cm tall. The base and pendulum are re-chosen rather than scaled, because those parts have to keep working physically.

## Height stack (table → top)

| Part | Thickness | Top of part above the table |
|---|---|---|
| Pyramid base: 16 × 16 cm bottom, 7 × 7 cm top, with a thin cap plate | 3.0 cm | 3.0 cm |
| Tower: 9 plates, 2.0 cm apart (level 0 → level 8) | 16.0 cm | 19.0 cm |
| Top plate thickness (2 mm) | 0.2 cm | **19.2 cm** |
| Roof crown (optional, styled after the reference photo) | 0.5 cm | 19.7 cm |

### The pyramid base
- **Why a pyramid:** it keeps the wide 16 cm footprint that resists tipping, but puts the material low and in the middle. It also spreads the load from the small 5.6 cm bottom plate out to the wide base, like a real tower's podium.
- **How to make it:**
  - **3D-print it hollow:** 2 mm walls, open at the bottom. 16 cm fits most printer beds; check yours.
  - **Or stack plywood squares** of 16, 13, 10 and 7 cm for a stepped pyramid.
- **Ballast:** a hollow pyramid holds about 400 cm³. Fill it with sand or coins (sand weighs about 1.5 g/cm³, so up to about 600 g) and tape a card over the bottom. Change the fill to test different masses in experiment 2.

The pendulum hangs *inside* the top floors, so it adds no height. The whole model is 19.7 cm with the crown, about 2 cm under the 22 cm limit.

## Floor plates: square version (as in the original doc)

Plates are 2 mm thick, which is easiest to 3D-print (PLA, 0.2 mm layers, 15–20 % infill). The largest plate is 5.6 cm, so they fit on any printer.

| Level | Height above level 0 (cm) | Above table (cm) | Side (cm) | Rotation | Zone |
|---|---|---|---|---|---|
| 8 | 16 | 19.0 | 4.0 | 120° | twist, pendulum pivot |
| 7 | 14 | 17.0 | 4.2 | 96° | twist, open centre |
| 6 | 12 | 15.0 | 4.4 | 72° | twist, open centre |
| 5 | 10 | 13.0 | 4.8 | 48° | twist, open centre |
| 4 | 8 | 11.0 | 5.0 | 24° | twist |
| 3 | 6 | 9.0 | 5.2 | 0° | X-braced |
| 2 | 4 | 7.0 | 5.4 | 0° | X-braced |
| 1 | 2 | 5.0 | 5.6 | 0° | X-braced |
| 0 | 0 | 3.0 | 5.6 | 0° | bottom plate, glued to the top of the pyramid |

Open centres: cut a 2.4 cm hole in each plate that the pendulum thread passes through. For the 2.8 cm pendulum that is only level 7.

### Columns
- **Material:** 2 mm bamboo skewers or round toothpicks. The 2.5–3 mm skewers in the original doc are too thick for 4–5.6 cm plates.
- **Position:** 0.25 cm in from each corner.
- **Count:** 32, as before.

| Between levels | Sideways shift of the corner | Column length |
|---|---|---|
| 0 → 1 | 0 | 1.8 cm |
| 1 → 2, 2 → 3 | 0.14 cm | 1.8 cm |
| 3 → 4 | 1.36 cm | 2.3 cm |
| 4 → 5 | 1.30 cm | 2.2 cm |
| 5 → 6 | 1.24 cm | 2.2 cm |
| 6 → 7, 7 → 8 | 1.1 cm | 2.1 cm |

The twisted columns lean, so they are longer than the 1.8 cm gap between plates. Dry-fit before gluing, as in the original doc.

**X-bracing:** stiff thread or 1 mm wire, 2 diagonals on each face of levels 0–3 (24 in all), as before.

## Floor plates: mixed Y-plan version (Burj + Twist & Tune)

Use the same heights and columns. Each plate is a Y: three wings around a small core, 1.6 cm wide, with rounded tips. The lengths are measured from the centre to the tip of each wing. A Y looks the same every 120°, so this version twists 60° in total, not 120°.

| Level | Wing A / B / C (cm) | Rotation | Zone |
|---|---|---|---|
| 8 | 1.8 / 1.8 / 1.8 | 60° | twist, pendulum pivot |
| 7 | 2.0 / 1.8 / 1.8 | 48° | twist + setback |
| 6 | 2.0 / 2.0 / 1.8 | 36° | twist + setback |
| 5 | 2.0 / 2.0 / 2.0 | 24° | twist + setback |
| 4 | 2.4 / 2.0 / 2.0 | 12° | twist + setback |
| 0–3 | 2.8 / 2.8 / 2.8 | 0° | straight, X-braced |

The Y plates are small. **Print them** rather than cutting them by hand.

## No springs: what changes

- **The tower is glued straight onto the pyramid base.** Only the skewer frame and the walls flex, so the tower is much **stiffer**. It sways faster and only a little.
- **It can sway in any direction**, not just front to back.
- **The tuned pendulum gets harder.** A stiff frame sways fast, maybe around 10 Hz (a guess; measure it). A pendulum tuned to 10 Hz would be only **2.5 mm** long, too short to build. With a normal 2–5 cm pendulum the damper is out of tune and does very little. See the table under "Tuned pendulum".
- **If you want the damper to work,** the tower has to sway slowly (about 2.2–4 Hz). Either put the springs back, or leave the X-bracing and walls off the twisted floors so the upper frame is softer. Then measure again.

## Ballast for the base

Assumptions:
- Same as the doc: air density 1.2 kg/m³, C_D = 1.3, safety factor 1.5.
- Frontal area 0.070 × 0.4² = **0.0112 m²**.
- The wind's push acts **about 10.5 cm above the table**: the area centroid, 7.5 cm above level 0, plus the 3 cm pyramid. (The pyramid itself also catches some wind, so this is slightly on the safe side.)
- The **16 cm pyramid** tips about its bottom edge, a lever arm of 8 cm.

| Airflow (m/s) | Minimum total mass to not tip, tower + base + ballast (g) | Minimum mass to not slide, μ = 0.4 (g) |
|---|---|---|
| 3 | 16 | 20 |
| 4 | 28 | 36 |
| 5 | 44 | 56 |
| 6 | 63 | 80 |
| 7 | 86 | 109 |

With the wide pyramid and no springs, **sliding comes before tipping**. Tower plus an empty printed pyramid is roughly 100–150 g, which covers everything up to about 6 m/s; add sand inside the pyramid for higher speeds or a bigger safety margin. Rubber feet under the board raise μ and stop sliding even sooner. Recalculate once you know the professor's airflow speed and your tower's real mass.

## Tuned pendulum

There is about 6 cm of room inside levels 5–8, so the pendulum can be at most about **5 cm** long. Its length from the pivot to the centre of the weight is L = g / (2πf)².

| Measured sway (Hz) | Pendulum length (cm) |
|---|---|
| 2.5 | 4.0 |
| 3.0 | 2.8 |
| 3.5 | 2.0 |
| 4.0 | 1.6 |

| 10 | 0.25 (too short) |

If the tower sways slower than about 2.2 Hz, the needed pendulum won't fit. If it sways faster than about 5 Hz, which is likely without springs, the pendulum would be under 1 cm and won't work well.

- **Weight:** 5–10 % of the swaying tower without base and ballast. For a 30–50 g tower that is **2–4 g**: an M6 nut or two or three small washers.
- **String:** thin thread, adjustable by about 1 cm.
- **Damping:** the weight dips into a bottle cap with a few drops of oil or syrup. Fix the cap to the highest plate below the weight; for a 2.8 cm pendulum that is level 6. Raise the cap on a spacer so the weight just dips in.

## Experiments: what changes at this size

- **Experiment 5 (tuning):** test **1.5 cm, 2.8 cm and 4.5 cm** pendulums instead of 3, 6 and 12 cm.
- **Release distance:** push the top **1 cm** instead of 2 cm, and time how long the sway takes to fall to **0.2 cm** instead of 0.5 cm.
- **Vortex sway:** the tower is only about 5 cm wide, so vortices shed about 2.6 times per second at 1 m/s (f = St·v/D, with St ≈ 0.13 for a square). Resonance happens at v = f·D/St: about **1.1 m/s for a 3 Hz sway, or about 3.8 m/s for 10 Hz**. Sweep slowly through the fan speeds and watch for a speed where the top suddenly shakes more.
- **Vortices push across the wind.** Watch for side-to-side shaking, not just the lean along the wind.
- **Fan position:** aim the fan's centre at about **10.5 cm above the table**, where the wind's push acts.
- **Other experiments** stay the same: bracing, ballast, angle, twist (0°, 60° and 120°) and damping.

## Limits of shrinking (add to the report)

- **Wind force shrinks faster than size.** At 0.4× size, the frontal area, and so the wind force at the same speed, is 0.16× the original.
- **Weight shrinks faster still.** Weight falls to about 0.064× if the materials stay the same. The small tower is relatively light for its area, so it relies more on its base.
- **Air behaves differently.** The Reynolds number is 0.4× smaller, so C_D and vortex behaviour are further from a real building than in the 40 cm model.
- **Joints matter more.** Glue blobs and skewer joints are relatively larger, so the frame is relatively stiffer or more uneven than the drawing suggests. Weigh and measure everything rather than trusting the scaled numbers.
