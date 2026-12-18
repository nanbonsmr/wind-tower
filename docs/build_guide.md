# Build Guide — Aerodynamic Buttressed Tower (physical model)

Model size: **36 cm tall, 24 cm × 24 cm footprint** (1:200 scale of a 72 m building).
You can build it in **foam board / balsa / cardboard** (the classic project route) or **3D-print** it from the files in `export/`.

---

## Option A — Hand-built model (foam board + balsa)

### Materials
| Item | Amount | Used for |
|---|---|---|
| Foam board, 5 mm (A3 sheets) | 2 sheets | buttresses, core walls, crown |
| Corrugated cardboard or 3 mm MDF, 26 × 26 cm | 1 | base board (makes testing repeatable) |
| Balsa or BBQ skewers / coffee stirrers (≈3–5 mm) | ~3 m total | ties and X-bracing |
| Clear acetate / overhead film (optional) | 1 A4 | glass core effect |
| Hot-glue gun or PVA wood glue | — | joints |
| Craft knife, steel ruler, cutting mat | — | cutting |
| Coins / washers / sand bag | 0–500 g | ballast tests |

### Cut list (all in cm)
| Part | Qty | Size | Notes |
|---|---|---|---|
| Base board | 1 | 26 × 26 | optional; mark a 24 × 24 square on it |
| Corner pads | 4 | 5 × 5 | foam board, glue at the 4 corners of the 24 cm square |
| Base frame bars | 4 | 15 × 1.2 | foam board strips between pads |
| Core footing | 1 | 10.2 × 10.2 | centre of the base |
| Core walls | 4 | 9 × 31.8 | two walls 9 cm, two walls 8 cm (so they box together with 5 mm board) |
| Floor bands (optional) | 10 | 9.3 × 0.35 strips | draw or glue every 3 cm |
| Buttresses | 4 | from template | **print `docs/buttress_template_A_lower.svg` and `..._B_upper.svg` at 100 %** |
| Horizontal ties | 4 × 6 | see table below | balsa / skewer |
| X-braces | 4 × 8 | measure on the model | balsa / skewer, cut to fit diagonally between ties |
| Crown | 1 | square frustum 9 cm → 13.4 cm, 2.4 cm tall | 4 trapezoids, top 13.4 cm, bottom 9 cm |
| Skylight cross | 2 | 8.8 × 0.5 | thin strips on the roof |

**Tie levels** (height above the base, same for all 4 buttresses): 3.7, 9.8, 15.9, 21.9, 28.0 and 32.2 cm.
The distance from the core corner to the buttress at each height is in `docs/buttress_profile_table.md`.

### Assembly
1. **Base:** glue the 4 corner pads and the 4 frame bars on the base board, then the core footing in the centre. Check the diagonals are equal (square).
2. **Core:** glue the 4 core walls into a 9 × 9 cm tube, 31.8 cm tall. Add acetate "glass" or draw the window grid. Glue it on the footing.
3. **Buttresses:** print both template pages at 100 % (check the 50 mm scale bar), tape them together on the green ALIGN line, then cut 4 buttresses from foam board.
4. **Stand the buttresses** on the 4 diagonals: the foot sits on the centre of a corner pad, the top curls past the core corner. Use a set-square to keep each one vertical in its diagonal plane.
5. **Ties first:** glue the horizontal ties between the core corner and each buttress at the 6 tie levels. These hold the buttresses in place.
6. **X-bracing:** glue two diagonal braces in each panel between consecutive ties (inner tie end → outer end of the next tie). Leave this step out for your *no bracing* test model.
7. **Core X-bracing:** one X on each core face between 13.7 cm and 24.5 cm height.
8. **Crown + skylight:** glue the frustum on top of the core (wide end up), then the skylight cross.
9. **Weigh the finished model** and write down the mass. Put this value into the simulator.

> Build **three test versions** if you can: full design, no bracing, core only. The comparison is your main result.

---

## Option B — 3D-printed model

| File | Use |
|---|---|
| `export/tower_full_design_print_215mm.stl` | **Recommended.** 215 mm tall with the spire (177 mm to the roof), 118 × 118 mm base, 49 % scale. Fits a 22 cm printer |
| `export/tower_setback_spire_print_215mm.stl` | Burj-style tower, 215 mm tall, 78 × 90 mm base, 37 % scale |
| `export/tower_no_bracing_*.stl`, `tower_core_only_*.stl` | the comparison models |
| `export/tower_full_design.glb` | open in Blender / any 3D viewer |

Slicer settings (Cura / PrusaSlicer, PLA):
- Layer height 0.2 mm, 2 walls, **10–15 % infill** (the core is a solid block in the model, so low infill keeps the mass realistic).
- Supports **on** ("touching build plate" is enough for the canopy and crown overhang). The curved buttresses print without support up to ~45°.
- Brim 5 mm to stop the thin foundation frame from warping.
- **Weigh the print** and enter the mass into the simulator. A 50 % print will typically be 60–120 g depending on infill.

> The print is about 50 % scale. If you print at 50 %, every length halves. Area goes down 4× and mass roughly 8×, so the model tips at a **different wind speed** than the 36 cm model. Set Height 18 cm / Base 12 cm / Core 4.5 cm in the simulator (the spire stays full size there, so untick it for this comparison), or use the scaling formula in the report.

---

## Ballast and anchoring
- Ballast goes **in the foundation** (tape coins under the corner pads or the core footing). Low mass does not change the tipping torque from wind, but it increases the restoring torque m g L.
- The simulator predicts the full design **slides at ≈5.7 m/s before it tips at ≈7.5 m/s** (300 g, μ = 0.4). Decide with your instructor whether sliding counts as failure:
  - To test only **tipping**, put a thin wooden strip (a "sliding stop") taped to the table on the downwind side of the base and tick *Sliding stop* in the simulator.
  - To increase sliding resistance, glue rubber pads or sandpaper under the corner pads (higher μ).
