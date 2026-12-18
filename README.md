# Twist & Tune Tower — Wind Project

**Live simulator: https://nanbonsmr.github.io/wind-tower/**

SIT Physics 1 project **"Design a Model Building to Withstand Wind."**
The model is 36 cm to the roof (43.7 cm with the spire) on a 24 × 24 cm footprint, at 1:200 scale. Its features:
- four tapered, flared buttresses with accent fins, X-bracing and a crown halo ring
- a glass core with floor slabs, mullions and a sky-garden band
- a glass lobby with a canopy
- a flared crown with a glass pyramid, a spire and an aviation beacon

**Default design: the Twist & Tune Tower**, our final design. It is a twisted glass tower styled after a twisting skyscraper photo, at the real build size, 19.2 cm (19.7 cm with the roof crown): a 3 cm pyramid base, 16 × 16 cm at the bottom, with the tower glued on top (no springs), 9 floor plates, X-bracing on levels 0–3, a 120° twist with taper above, dark glass, silver spiral corner fins, and a tuned pendulum in an oil cup under the top plate. The **Sway & tuned damper** panel simulates the sway of the frame and the pendulum as two coupled oscillators. It shows the best pendulum length, the vortex-resonance wind speed, and how fast a 1 cm push dies out with and without the damper. Use **Push top 1 cm** to watch it. Files: `export/tower_twist_tune_print_215mm.stl`, `tower_twist_tune.glb`; dimensions in `docs/twist_tune_22cm.md`.

Another design can be picked from **Building geometry → Design**: the **Setback spire tower**, in the style of the Burj Khalifa. It has three wings on a Y-shaped plan that step back in a spiral, white light bands at each setback, a telescoping top, a needle spire and a glowing podium. Its files are `export/tower_setback_spire_print_215mm.stl` and `tower_setback_spire.glb`. The design is 58.6 cm tall with the spire; the print files shrink it to 215 mm.

The simulator also has a landscaped plaza and a **Day/Night view**, where the windows, sky garden and fins light up.

```
web/index.html                 interactive 3D wind simulator (physics + 3D + chart + trial log + STL/GLB download)
blender/build_tower.py         Blender script: builds the simplified hand-build version (same buttress curve) and exports STL/GLB
export/                        ready-made files
  tower_twist_tune_print_215mm.stl      <- Twist & Tune Tower, 215 mm tall (98 % scale, our final design)
  tower_setback_spire_print_215mm.stl   <- Burj-style tower, 215 mm tall (37 % scale)
  tower_full_design_print_215mm.stl     <- buttressed tower, 215 mm tall (49 % scale)
  tower_no_bracing_*.stl, tower_core_only_*.stl   comparison models, same scale
  tower_*.glb                           open in Blender (File > Import > glTF), same print size
  Every file is 215 mm tall, spire included, so it fits a printer with a 22 cm build height.
docs/build_guide.md            materials, cut list, assembly, printing settings
docs/twist_tune_22cm.md        Twist & Tune Tower (and mixed Y-plan version), 19.7 cm overall, pyramid base, no springs
docs/buttress_template_*.svg   1:1 cutting templates (print at 100 %)
docs/buttress_profile_table.md buttress curve as numbers
docs/experiment_plan.md        hypotheses, variables, procedure, predictions
docs/report_template.md        report / poster structure following the course method
data/measurements_template.csv data sheet for your fan tests
tools/                         scripts that regenerate export/ and the templates
```

## 1. Open the simulator
Double-clicking `web/index.html` may show an empty page, because browsers block local module files. Start a tiny local server instead (needs Python, internet for the three.js library):

```powershell
python -m http.server 8765 --directory web
```
Then open **http://localhost:8765**.

What you can do there:
- Set the wind speed and direction, the model mass, ballast, C<sub>D</sub> and μ.
- Change the height, base and core width, and remove the buttresses or bracing.
- Read A, h<sub>cp</sub>, torques, the predicted sliding and tipping speeds, and the safety factor. The model visibly slides or tips when it fails.
- Record trials and export a CSV. Download an STL at any scale or a GLB of the current design.

## 2. Open it in Blender
- **Quick way (full detailed design):** File → Import → glTF 2.0 → `export/tower_full_design.glb`.
- **Editable way:** Scripting workspace → open `blender/build_tower.py` → change the parameters at the top → Run Script. It rebuilds the tower in named collections (1 unit = 1 cm) and writes new STL/GLB files to `export/`.

## 3. 3D-print it
Every STL is 215 mm tall, so it fits a 22 cm printer. In the simulator, **Fit printer** (the default) does the same for whatever you have designed. Open `export/tower_setback_spire_print_215mm.stl` or `export/tower_full_design_print_215mm.stl` in Cura / PrusaSlicer. Use PLA, 0.2 mm layers, 10–15 % infill, supports touching the build plate, and a 5 mm brim. See `docs/build_guide.md`.

## 4. Regenerate the files (optional)
The simulator, the exported STL/GLB and the templates all use the same geometry code (in `web/index.html`). After changing it:
```powershell
npm install
```
```powershell
npm run export
```
```powershell
node tools/make_templates.mjs
```

## Predicted results (300 g model, C<sub>D</sub> 1.1, μ 0.4)
| Config | Wind 0° | Wind 45° |
|---|---|---|
| Full design | slides at 5.7 m/s (would tip at 7.5) | slides at 5.1 m/s (tip 8.0) |
| No bracing | slides at 5.8 m/s (tip 7.6) | slides at 5.2 m/s (tip 8.1) |
| Core only | **tips at 5.9 m/s** | tips at 6.0 m/s |

Main insight: the buttresses help mostly by **more than doubling the lever arm** (12 cm vs 5.1 cm). They lower the centre of pressure only slightly (17.1 cm vs 18.6 cm). Because the full design is so hard to tip, **sliding** becomes its weak point, so add rubber pads or a sliding stop.
