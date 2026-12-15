# Aerodynamic Buttressed Tower — Wind Project

**Live simulator: https://nanbonsmr.github.io/wind-tower/**

SIT Physics 1 project **"Design a Model Building to Withstand Wind."**
The model is 36 cm tall with a 24 × 24 cm footprint (1:200 scale). It has four flared buttresses, X-bracing, a glass core and a swept crown.

```
web/index.html                 interactive 3D wind simulator (physics + 3D + chart + trial log + STL/GLB download)
blender/build_tower.py         Blender script: builds the model and exports STL/GLB
export/                        ready-made files
  tower_full_design_50pct_mm.stl     <- print this one (180 mm tall)
  tower_full_design_100pct_mm.stl    full size 360 mm
  tower_no_bracing_*.stl, tower_core_only_*.stl   comparison models
  tower_full_design.glb              open in Blender (File > Import > glTF)
docs/build_guide.md            materials, cut list, assembly, printing settings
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
- **Quick way:** File → Import → glTF 2.0 → `export/tower_full_design.glb`.
- **Editable way:** Scripting workspace → open `blender/build_tower.py` → change the parameters at the top → Run Script. It rebuilds the tower in named collections (1 unit = 1 cm) and writes new STL/GLB files to `export/`.

## 3. 3D-print it
Open `export/tower_full_design_50pct_mm.stl` in Cura / PrusaSlicer. Use PLA, 0.2 mm layers, 10–15 % infill, supports touching the build plate, and a 5 mm brim. See `docs/build_guide.md`.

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
| Full design | slides at 5.7 m/s (would tip at 7.5) | slides at 5.2 m/s (tip 8.2) |
| No bracing | slides at 5.8 m/s (tip 7.6) | slides at 5.4 m/s (tip 8.4) |
| Core only | **tips at 6.0 m/s** | fails at 6.2 m/s |

Main insight: the buttresses help mostly by **more than doubling the lever arm** (12 cm vs 5.1 cm). They lower the centre of pressure only slightly (17.2 cm vs 18.1 cm). Because the full design is so hard to tip, **sliding** becomes its weak point, so add rubber pads or a sliding stop.
