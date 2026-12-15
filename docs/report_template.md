# Design a Model Building to Withstand Wind
### The Aerodynamic Buttressed Tower

**Course:** SIT Physics 1 — Labs and Projects, 1st Quarter 2026
**Group members:** _______________________
**Date:** _______________________

---

## Abstract
*(4–5 sentences, written last.)* We designed and tested a 36 cm model tower with four flared buttresses and X-bracing… The model failed by ______ at ______ ± ______ m/s, compared with a prediction of ______ m/s. The main design feature responsible for its stability was ______.

## 1. Observe a phenomenon
Tall buildings must resist wind. The wind pushes on the building face (drag) and this push acts high above the ground, so it creates a torque that can overturn the building or make it slide. *(Describe what you saw in the first fan test: did the model wobble, slide, lift one edge?)*

## 2. Research question
How do the flared buttresses, the bracing, the mass and the wind direction change the wind speed at which our model building fails (slides or tips over)?

## 3. Competing hypotheses
- **H1 — base width:** a wider base gives a longer lever arm L for the weight, so it resists tipping more.
- **H2 — shape:** the tapered shape lowers the centre of pressure h<sub>cp</sub>, reducing the overturning torque.
- **H3 — bracing:** bracing increases stiffness but hardly changes the tipping wind speed.
- **H4 — direction:** corner wind (45°) gives more area but a longer lever arm than face-on wind (0°).
- **H5 — drag law:** F<sub>D</sub> ∝ v².

*(For each: explain **why** you expect it, using forces and torques.)*

## 4. Design of the building
Insert: the architectural drawing (front/side elevation, top plan, foundation plan) and screenshots of the 3D model from the simulator.

| Feature | Physics purpose |
|---|---|
| Square 24 × 24 cm base with corner pads | long lever arm L for the restoring torque m g L |
| Four flared buttresses | widen the support polygon without adding much area facing the wind |
| X-bracing (triangles) | a triangle cannot change shape without changing side lengths, so the structure stays rigid (shear stiffness) |
| Open "venturi" gaps between core and buttresses | let air pass through, so less solid area faces the wind (tested in our data) |
| Swept crown | rounded/angled shapes reduce C<sub>D</sub> |
| Heavy foundation, light top | low centre of mass, all mass contributes to m g L |

## 5. Physical model (theory)
Drag force: F<sub>D</sub> = ½ ρ C<sub>D</sub> A v²

Treat the model as a rigid body on the table. Just before it tips, it pivots on its leeward edge. Taking torques about that edge:

- Overturning torque (wind): τ<sub>wind</sub> = F<sub>D</sub> · h<sub>cp</sub>
- Restoring torque (weight): τ<sub>weight</sub> = m g · L

The building tips when τ<sub>wind</sub> > τ<sub>weight</sub>:

  ½ ρ C<sub>D</sub> A v² · h<sub>cp</sub> = m g L  →  **v<sub>tip</sub> = √( 2 m g L / (ρ C<sub>D</sub> A h<sub>cp</sub>) )**

It slides when the drag exceeds static friction:

  ½ ρ C<sub>D</sub> A v² = μ m g  →  **v<sub>slide</sub> = √( 2 μ m g / (ρ C<sub>D</sub> A) )**

It fails by **whichever speed is lower**. Comparing the two: sliding happens first when μ < L / h<sub>cp</sub>.

For our design (face-on): A = 548 cm², h<sub>cp</sub> = 17.2 cm, L = 12.0 cm → L/h<sub>cp</sub> = 0.70. With μ ≈ 0.4 the model **slides first**.

h<sub>cp</sub> is the height of the centroid of the silhouette (the area the wind sees). For a rectangle it is H/2; for our tower the simulator measures it from the 3D silhouette.

## 6. Experiment design
*(Copy and adapt from `experiment_plan.md`: variables, setup sketch/photo, procedure, number of repetitions, how you measured v, m and μ.)*

## 7. Data
Table 1 — wind calibration v(fan setting, distance).
Table 2 — critical wind speed for each configuration (3 trials, mean, uncertainty).
Table 3 — ballast series: m vs v<sub>tip</sub>.
*(Use `data/measurements_template.csv`.)*

## 8. Analysis
- Graph 1: critical wind speed by configuration with error bars.
- Graph 2: v<sub>tip</sub>² vs m → straight line? slope = 2 g L / (ρ C<sub>D</sub> A h<sub>cp</sub>) → experimental C<sub>D</sub> = ______.
- Graph 3 (force sensor): F<sub>D</sub> vs v² → slope = ½ ρ C<sub>D</sub> A → C<sub>D</sub> = ______.
- Predicted vs measured critical speed: % difference = ______.

Example uncertainty propagation (F ∝ v²): δF/F = 2 δv/v. If v = 6.0 ± 0.3 m/s, then δF/F = 10 %.

## 9. Evaluate the model
- **How well does it fit?** *(compare numbers)*
- **Assumptions:** rigid body; uniform wind over the whole height; constant C<sub>D</sub>; static (no gusts, no oscillation); the wind acts at the silhouette centroid.
- **Largest uncertainty:** usually the wind speed (non-uniform fan flow) and μ.
- **Systematic errors:** the fan jet is narrower than the model or stronger in the middle; airflow can lift the light top; the table may not be level.
- **When does the model fail?** For flexible models (they bend before they tip), for gusty wind, and at resonance (vortex shedding makes the building oscillate).

## 10. Design decisions and final structure
Explain which features you kept or removed to **minimise material** while still surviving the required airflow. Support each decision with a measurement, e.g. *"Removing the core X-bracing saved 6 g and did not change v<sub>tip</sub> within uncertainty."*

## 11. Limits of scaling a 36 cm model to a 72 m building
- **Forces and weight scale differently:** wind force ∝ length², weight ∝ length³. At the same wind speed, a 200× larger building is relatively much heavier, so real buildings rarely tip over as a whole. Their problem is **strength and sway**, not overturning.
- **Reynolds number:** Re = vℓ/ν is about 10⁵ for our model and about 10⁸ for the real building. Sharp-edged shapes keep a similar C<sub>D</sub>, but rounded shapes can behave very differently.
- **Wind profile:** real wind increases with height (atmospheric boundary layer), while our fan gives roughly uniform, turbulent wind.
- **Dynamics:** real towers are designed against vortex-induced vibration and resonance, and for occupant comfort (acceleration), which a static tipping test cannot show.
- **Foundations:** real buildings are anchored in the ground (piles), so "sliding" and "tipping" become forces in the foundation.

## 12. Conclusion
Answer the research question in 3–5 sentences, with numbers and uncertainties.

## References
- SIT Physics 1 Labs and Projects handout, 1st Quarter 2026 — "Design a Model Building to Withstand Wind".
- Any textbook used for drag, torque and equilibrium (e.g. Serway & Jewett, *Physics for Scientists and Engineers*).
