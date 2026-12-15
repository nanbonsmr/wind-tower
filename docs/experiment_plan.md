# Experiment Plan — Wind Resistance of the Aerodynamic Buttressed Tower

## 1. Research question
**How do the flared buttresses, the bracing, the mass and the wind direction change the wind speed at which our model building fails (slides or tips over)?**

## 2. Competing hypotheses
| # | Hypothesis | Prediction you can test |
|---|---|---|
| H1 | **Base width dominates.** Stability comes mainly from the lever arm L (centre → leeward edge). | Core-only model fails at a much lower wind speed than the full design, even though it has less area. |
| H2 | **Shape dominates.** The tapered tower lowers the centre of pressure h<sub>cp</sub>, so the overturning torque is smaller. | Measured h<sub>cp</sub> is clearly below H/2 = 18 cm. *(Simulator: 17.1 cm, only ~5 % lower — this hypothesis is expected to be weak.)* |
| H3 | **Bracing matters for stiffness, not for overturning.** | With/without bracing gives about the same tipping speed, but the unbraced model sways/twists more. |
| H4 | **Corner wind (45°) is different from face-on wind (0°).** | At 45° the area is larger (more drag) but the lever arm is also larger (√2 × L) — tipping speed rises, sliding speed falls. |
| H5 | **Drag grows with v².** | F<sub>D</sub> vs v² is a straight line through the origin. |

## 3. Variables
| Type | Variable | How we measure / control it |
|---|---|---|
| Independent | configuration (full / no bracing / core only) | build 3 models or remove parts |
| Independent | wind direction (0°, 45°) | rotate the model on a marked base |
| Independent | ballast mass (0, 100, 200, 300 g) | coins taped in the foundation |
| Independent | wind speed | fan distance and fan setting |
| Dependent | **critical wind speed** at which the model slides or tips | anemometer / phone app at the model position |
| Dependent | drag force F<sub>D</sub> (if a force sensor is available) | force sensor tied to the model at h<sub>cp</sub> with a thread |
| Dependent | sway at the top (optional) | ruler behind the model + phone video |
| Controlled | table surface, fan model, room (doors/windows closed), base position, air temperature | same setup for all trials |

## 4. Equipment
Fan (with several speed settings), anemometer or a phone anemometer app, balance (±1 g), ruler / tape, protractor, masking tape, coins/washers for ballast, phone for video, optional force sensor, optional thin wooden strip as a sliding stop.

## 5. Setup
```
   FAN  ────── d ──────►   [ model ]        d = fan-to-model distance (mark on the table)
   │                          │
   └─ same height centre      └─ base on a marked square, front face towards the fan (0°)
```
1. **Calibrate the wind:** without the model, measure wind speed at the model position for each fan setting and each distance (e.g. 30, 45, 60, 80, 100 cm). Make a calibration table v(setting, d). Repeat 3×.
2. **Measure μ:** put the model on the test table and tilt the table slowly until it starts sliding. μ = tan θ. Repeat 5×.
3. **Measure the mass** of each model on the balance.

## 6. Procedure (each trial)
1. Place the model on the marked square at the chosen direction (0° or 45°).
2. Start with the fan far away (low wind). Move it closer step by step (or increase the setting), waiting 10 s at each step.
3. Record the **first wind speed at which the model slides ≥ 2 mm or lifts its windward edge**, and which failure happened (slide / tip / none).
4. Repeat **3 times** per condition and take the mean and the spread (uncertainty = half the range, or the standard deviation).

### Trial matrix (minimum)
| Config | Direction | Ballast | Repeats |
|---|---|---|---|
| Full design | 0°, 45° | 0, 100, 200 g | 3 |
| No bracing | 0°, 45° | 0 g | 3 |
| Core only | 0°, 45° | 0 g | 3 |
| Full design + sliding stop | 0° | 0 g | 3 |

## 7. Predictions from the simulator (300 g, C<sub>D</sub> = 1.1, μ = 0.4)
| Config | Dir | Frontal area A (cm²) | h<sub>cp</sub> (cm) | L (cm) | v<sub>slide</sub> (m/s) | v<sub>tip</sub> (m/s) | Fails first by |
|---|---|---|---|---|---|---|---|
| Full design | 0° | 556 | 17.1 | 12.0 | 5.67 | 7.50 | sliding |
| Full design | 45° | 686 | 17.3 | 17.0 | 5.10 | 7.99 | sliding |
| No bracing | 0° | 537 | 17.4 | 12.0 | 5.76 | 7.57 | sliding |
| No bracing | 45° | 655 | 17.5 | 17.0 | 5.22 | 8.13 | sliding |
| Core only | 0° | 352 | 18.6 | 5.1 | 7.12 | **5.89** | **tipping** |
| Core only | 45° | 489 | 18.5 | 7.2 | 6.04 | **5.96** | **tipping** |

> These use the same 300 g for every configuration so they can be compared. **Enter each model's real mass** in the simulator before comparing with your measurements; a core-only model is lighter, so it will tip even earlier.

Key formulas:
- Drag: F<sub>D</sub> = ½ ρ C<sub>D</sub> A v² with ρ = 1.2 kg/m³
- Tipping: F<sub>D</sub> h<sub>cp</sub> = m g L  →  v<sub>tip</sub> = √(2 m g L / (ρ C<sub>D</sub> A h<sub>cp</sub>))
- Sliding: F<sub>D</sub> = μ m g  →  v<sub>slide</sub> = √(2 μ m g / (ρ C<sub>D</sub> A))

## 8. Analysis
1. Plot **critical wind speed vs configuration** (bar chart with error bars).
2. Plot **v<sub>tip</sub>² vs total mass m** (ballast series). Theory says a straight line through the origin with slope 2 g L / (ρ C<sub>D</sub> A h<sub>cp</sub>). From the slope, **find your model's real C<sub>D</sub>**.
3. With a force sensor: plot F<sub>D</sub> vs v². The slope = ½ ρ C<sub>D</sub> A → another value of C<sub>D</sub>. Do the two C<sub>D</sub> values agree?
4. Compare measured and predicted critical speeds (percent difference). Put your measured μ and mass into the simulator first.
5. Decide which hypotheses are supported.

## 9. Uncertainty and errors to discuss
- Wind from a fan is **not uniform**: it is turbulent, swirls, and is stronger in the centre. Measure v at several heights and use the average.
- Anemometer reading ±0.2–0.5 m/s, which becomes ±(2 × relative error) in force (F ∝ v²).
- μ varies with the surface and dust. Measure it on the real test table.
- The model is not perfectly rigid. It can bend before tipping.
- Sudden gusts: report the speed at which failure *starts*, not the peak.

## 10. Safety
Keep fingers and paper away from fan blades, use a fan with a guard, and use a stable table. Do not use hot-glue guns near the fan. Hot glue and craft knives need care when building.
