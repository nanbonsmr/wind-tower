# Twist & Tune Tower at 22 cm: scaled-down dimensions

The original design is about 50 cm tall once the base and springs are added. This version keeps the same idea and the same 9 levels, but the **whole model, from the table to the top plate, is 21.4 cm tall**. That fits a printer with a 22 cm build height and an ordinary desk fan.

The tower is scaled to **0.4×** (40 %). The base, springs and pendulum are re-chosen rather than scaled, because those parts have to keep working physically.

## Height stack (table → top)

| Part | Thickness | Top of part above the table |
|---|---|---|
| Base board, 10 × 10 cm, 10 mm plywood | 1.0 cm | 1.0 cm |
| Lower spring clamp block | 0.6 cm | 1.6 cm |
| Two steel leaf springs, **3.0 cm free length** | 3.0 cm | 4.6 cm |
| Upper clamp block, glued under level 0 | 0.6 cm | 5.2 cm |
| Tower: 9 plates, 2.0 cm apart (level 0 → level 8) | 16.0 cm | 21.2 cm |
| Top plate thickness (2 mm) | 0.2 cm | **21.4 cm** |

The pendulum hangs *inside* the top floors, so it adds no height. The simulator's version adds a low roof crown in the style of the reference photo (0.5 cm), which brings the total to **21.9 cm**, still under 22 cm.

## Floor plates: square version (as in the original doc)

Plates are 2 mm thick, which is easiest to 3D-print (PLA, 0.2 mm layers, 15–20 % infill). The largest plate is 5.6 cm, so they fit on any printer.

| Level | Height above level 0 (cm) | Above table (cm) | Side (cm) | Rotation | Zone |
|---|---|---|---|---|---|
| 8 | 16 | 21.2 | 4.0 | 120° | twist, pendulum pivot |
| 7 | 14 | 19.2 | 4.2 | 96° | twist, open centre |
| 6 | 12 | 17.2 | 4.4 | 72° | twist, open centre |
| 5 | 10 | 15.2 | 4.8 | 48° | twist, open centre |
| 4 | 8 | 13.2 | 5.0 | 24° | twist |
| 3 | 6 | 11.2 | 5.2 | 0° | X-braced |
| 2 | 4 | 9.2 | 5.4 | 0° | X-braced |
| 1 | 2 | 7.2 | 5.6 | 0° | X-braced |
| 0 | 0 | 5.2 | 5.6 | 0° | bottom plate, on the springs |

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

## Springs

- **Material:** two **0.2 mm steel feeler-gauge blades** (about 12.7 mm wide), cut 4.2 cm long, so 3.0 cm is free and 0.6 cm is clamped at each end. Steel rulers are far too stiff at this length.
- **Arrangement:** mount the blades side by side, parallel, so the tower sways in **one** direction only. File the cut edges.
- **Expected sway:** a rough estimate for a 40 g tower is **about 3 Hz**. This is only an estimate; measure it (build step 9 in the original doc).
- **If the tower flops and won't come back upright,** the springs are too soft. Shorten them slightly or use 0.25 mm blades.
- **If it barely moves,** the springs are too stiff. Use thinner blades, or lengthen them by a few millimetres while staying under 22 cm overall.

## Ballast for the base

Assumptions:
- Same as the doc: air density 1.2 kg/m³, C_D = 1.3, safety factor 1.5.
- Frontal area 0.070 × 0.4² = **0.0112 m²**.
- The wind's push acts **12.7 cm above the table**: the area centroid, 7.5 cm above level 0, plus the 5.2 cm lift from the springs.
- The **10 cm base** tips about its edge, a lever arm of 5 cm.

| Airflow (m/s) | Minimum total mass to not tip, tower + base + ballast (g) | Minimum mass to not slide, μ = 0.4 (g) |
|---|---|---|
| 3 | 31 | 20 |
| 4 | 54 | 36 |
| 5 | 85 | 56 |
| 6 | 122 | 80 |
| 7 | 167 | 109 |

The 10 × 10 cm plywood board weighs about 50–60 g on its own, so at low speeds little or no ballast is needed. Recalculate once you know the professor's airflow speed and your tower's real mass.

## Tuned pendulum

There is about 6 cm of room inside levels 5–8, so the pendulum can be at most about **5 cm** long. Its length from the pivot to the centre of the weight is L = g / (2πf)².

| Measured sway (Hz) | Pendulum length (cm) |
|---|---|
| 2.5 | 4.0 |
| 3.0 | 2.8 |
| 3.5 | 2.0 |
| 4.0 | 1.6 |

If the tower sways slower than about 2.2 Hz, the needed pendulum won't fit. Stiffen the springs.

- **Weight:** 5–10 % of the swaying tower without base and ballast. For a 30–50 g tower that is **2–4 g**: an M6 nut or two or three small washers.
- **String:** thin thread, adjustable by about 1 cm.
- **Damping:** the weight dips into a bottle cap with a few drops of oil or syrup. Fix the cap to the highest plate below the weight; for a 2.8 cm pendulum that is level 6. Raise the cap on a spacer so the weight just dips in.

## Experiments: what changes at this size

- **Experiment 5 (tuning):** test **1.5 cm, 2.8 cm and 4.5 cm** pendulums instead of 3, 6 and 12 cm.
- **Release distance:** push the top **1 cm** instead of 2 cm, and time how long the sway takes to fall to **0.2 cm** instead of 0.5 cm.
- **Vortex sway:** the tower is only about 5 cm wide, so vortices shed about 2.6 times per second at 1 m/s (f = St·v/D, with St ≈ 0.13 for a square). They match a 3 Hz sway at about **1.1 m/s** (0.75 m/s if St ≈ 0.2). Sweep slowly through the **lowest fan speeds**; that is where the twist and the damper should show the biggest difference.
- **Vortices push across the wind.** The springs only let the tower sway front to back, so for the vortex test blow from the **side** (90° to the sway direction). For the push-and-release and steady-wind tests, blow along the sway direction.
- **Fan position:** aim the fan's centre at about **13 cm above the table**, where the wind's push acts.
- **Other experiments** stay the same: bracing, ballast, angle, twist (0°, 60° and 120°) and damping.

## Limits of shrinking (add to the report)

- **Wind force shrinks faster than size.** At 0.4× size, the frontal area, and so the wind force at the same speed, is 0.16× the original.
- **Weight shrinks faster still.** Weight falls to about 0.064× if the materials stay the same. The small tower is relatively light for its area, so it relies more on its base.
- **Air behaves differently.** The Reynolds number is 0.4× smaller, so C_D and vortex behaviour are further from a real building than in the 40 cm model.
- **Joints matter more.** Glue blobs and skewer joints are relatively larger, so the frame is relatively stiffer or more uneven than the drawing suggests. Weigh and measure everything rather than trusting the scaled numbers.
