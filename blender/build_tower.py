"""
Aerodynamic Buttressed Tower - procedural Blender model (Blender 3.6 / 4.x)
SIT Physics 1 project: "Design a Model Building to Withstand Wind"

HOW TO USE
  1. Open Blender -> "Scripting" workspace -> Text > Open... -> pick this file
     (or paste it into a new text block).
  2. Change the parameters below if you want, then press "Run Script" (Alt+P).
  3. The tower is built in the "Tower" collection (1 Blender unit = 1 cm) and
     exported to the EXPORT_DIR folder as:
        tower_blender_print_215mm.stl  millimetres, scaled to 215 mm tall: fits a 22 cm printer
        tower_blender.glb             for sharing / the web viewer
  Command line alternative:
        blender --background --python build_tower.py

This script builds the SIMPLIFIED hand-build version (same buttress curve, core,
crown, ties and bracing as the physical foam-board model). For the full detailed
design (tapered buttresses with fins, floor slabs, sky garden, lobby, glass
pyramid, spire, crown halo) import export/tower_full_design.glb instead.
"""
import math
import os

import bpy
from mathutils import Vector

# ----------------------------------------------------------------- parameters (cm)
HEIGHT = 36.0          # total height
BASE = 24.0            # square footprint width
CORE_WIDTH = 9.0       # central glass core
FLARE = 2.2            # buttress flare exponent (higher = flare concentrated near the ground)
BRACE_LEVELS = 4       # X-brace panels between buttress and core
FOUNDATION_H = 1.2
PRINT_MAX_MM = 215.0   # every exported STL is scaled to this height (printer limit 22 cm)
PAD_SIZE = 5.0
INCLUDE_BUTTRESSES = True
INCLUDE_BRACING = True
INCLUDE_CORE_BRACING = True
EXPORT = True


def default_export_dir():
    here = None
    try:
        if os.path.isfile(__file__):
            here = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        pass
    if here:
        return os.path.join(os.path.dirname(here), "export")
    if bpy.data.filepath:
        return os.path.join(os.path.dirname(bpy.data.filepath), "export")
    return os.path.join(os.path.expanduser("~"), "Desktop", "3D", "export")


EXPORT_DIR = default_export_dir()

# ----------------------------------------------------------------- derived values
H, B, C, F, PAD = HEIGHT, BASE, CORE_WIDTH, FOUNDATION_H, PAD_SIZE
CORE_TOP = H - 3
S2 = math.sqrt(2)
RC = (C / 2) * S2                      # core corner distance from the axis
R_BASE = (B / 2 - PAD / 2) * S2        # buttress foot (centre of corner pad)
PIL = 1.6
FLARE_TOP = F + (H - F) * 0.8
CURL_START = H - 6


def r_outer(y):
    """Buttress centre-line distance from the vertical axis at height y."""
    t = min(1.0, max(0.0, (y - F) / (FLARE_TOP - F)))
    r = RC + PIL + (R_BASE - RC - PIL) * (1 - t) ** FLARE
    if y > CURL_START:
        u = (y - CURL_START) / 6
        r += 2.2 * u * u
    return r


# Geometry is written in the same Y-up frame as the web version, then converted:
# web (x, y, z) -> Blender (x, -z, y).  Front entrance (+Z web) faces -Y in Blender (Front view).
def to_blender(v):
    return Vector((v.x, -v.z, v.y))


# ----------------------------------------------------------------- mesh builders
class MeshBuilder:
    def __init__(self):
        self.verts, self.faces = [], []

    def add_box(self, w, h, d, x, y, z):
        x0, x1, y0, y1, z0, z1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2, z - d / 2, z + d / 2
        pts = [Vector(p) for p in [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1),
                                   (x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)]]
        self._hexa(pts)

    def add_frustum_square(self, half_bottom, half_top, y0, y1):
        """Square frustum (crown). Corners on the diagonals, like the web version."""
        b, t = half_bottom, half_top
        pts = [Vector(p) for p in [(-b, y0, -b), (b, y0, -b), (b, y0, b), (-b, y0, b),
                                   (-t, y1, -t), (t, y1, -t), (t, y1, t), (-t, y1, t)]]
        self._hexa(pts)

    def _hexa(self, p):
        i = len(self.verts)
        self.verts.extend(p)
        for f in [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]:
            self.faces.append(tuple(i + k for k in f))

    def sweep_rect(self, points, w, t, side_hint=None):
        """Closed rectangular tube along a polyline."""
        up = Vector((0, 1, 0))
        start = len(self.verts)
        n = len(points)
        for i in range(n):
            a, b = points[max(0, i - 1)], points[min(n - 1, i + 1)]
            T = (b - a).normalized()
            s = side_hint.copy() if side_hint is not None else T.cross(up)
            if s.length < 1e-6:
                s = Vector((1, 0, 0))
            s = (s - T * s.dot(T)).normalized()
            nn = s.cross(T).normalized()
            P = points[i]
            sw, nt = s * (w / 2), nn * (t / 2)
            self.verts.extend([P + sw + nt, P - sw + nt, P - sw - nt, P + sw - nt])
        for i in range(n - 1):
            for k in range(4):
                a = start + i * 4 + k
                b = start + i * 4 + (k + 1) % 4
                c = start + (i + 1) * 4 + (k + 1) % 4
                d = start + (i + 1) * 4 + k
                self.faces.append((a, d, c, b))
        s0, sl = start, start + (n - 1) * 4
        self.faces.append((s0, s0 + 1, s0 + 2, s0 + 3))
        self.faces.append((sl, sl + 3, sl + 2, sl + 1))

    def to_object(self, name, material, collection):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([to_blender(v) for v in self.verts], [], self.faces)
        mesh.validate()
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        obj.data.materials.append(material)
        collection.objects.link(obj)
        # make sure all normals point outwards (needed for clean 3D printing)
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(mesh)
        bm.free()
        return obj


# ----------------------------------------------------------------- scene setup
def get_collection(name, parent=None):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(col)
    return col


def clear_collection(col):
    for child in list(col.children):
        clear_collection(child)
        bpy.data.collections.remove(child)
    for obj in list(col.objects):
        bpy.data.objects.remove(obj, do_unlink=True)


def make_material(name, rgba, roughness=0.6, metallic=0.0, alpha=1.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Alpha"].default_value = alpha
    mat.diffuse_color = rgba
    if alpha < 1.0:
        try:
            mat.blend_method = "BLEND"
        except Exception:
            pass
    return mat


def build():
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.01      # 1 Blender unit = 1 cm
    scene.unit_settings.length_unit = "CENTIMETERS"

    root = get_collection("Tower")
    clear_collection(root)
    cols = {n: get_collection(n, root) for n in
            ["Foundation", "Core", "Buttresses", "Bracing", "Crown", "Entrance"]}

    concrete = make_material("Concrete", (0.94, 0.93, 0.90, 1), 0.75)
    glass = make_material("Glass", (0.25, 0.5, 0.77, 1), 0.1, 0.3, alpha=0.85)
    steel = make_material("Steel", (0.85, 0.87, 0.9, 1), 0.45, 0.2)
    found = make_material("Foundation", (0.6, 0.62, 0.65, 1), 0.9)
    door = make_material("DarkGlass", (0.1, 0.16, 0.23, 1), 0.25, 0.3)

    diagonals = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    names = ["NE", "NW", "SW", "SE"]

    # ---- foundation
    if INCLUDE_BUTTRESSES:
        o = B / 2 - PAD / 2
        for (sx, sz), nm in zip(diagonals, names):
            mb = MeshBuilder(); mb.add_box(PAD, F, PAD, sx * o, F / 2, sz * o)
            mb.to_object("Foundation_Pad_" + nm, found, cols["Foundation"])
        mb = MeshBuilder()
        ln = B - 2 * PAD + 0.8
        mb.add_box(ln, 0.8, 1.2, 0, 0.4, o); mb.add_box(ln, 0.8, 1.2, 0, 0.4, -o)
        mb.add_box(1.2, 0.8, ln, o, 0.4, 0); mb.add_box(1.2, 0.8, ln, -o, 0.4, 0)
        for sx, sz in diagonals:
            d = Vector((sx, 0, sz)).normalized()
            a = d * (RC - 0.5); a.y = 0.4
            b = d * R_BASE; b.y = 0.4
            mb.sweep_rect([a, b], 0.8, 1.2, Vector((0, 1, 0)))
        mb.to_object("Base_Frame", found, cols["Foundation"])
    mb = MeshBuilder(); mb.add_box(C + 1.2, F, C + 1.2, 0, F / 2, 0)
    mb.to_object("Core_Footing", found, cols["Foundation"])

    # ---- glass core
    core_h = CORE_TOP - F
    mb = MeshBuilder(); mb.add_box(C - 0.2, core_h, C - 0.2, 0, F + core_h / 2, 0)
    mb.to_object("Core_Glass", glass, cols["Core"])
    mb = MeshBuilder()
    for sx, sz in diagonals:
        mb.add_box(0.9, core_h, 0.9, sx * (C / 2 - 0.4), F + core_h / 2, sz * (C / 2 - 0.4))
    mb.to_object("Core_Columns", concrete, cols["Core"])
    mb = MeshBuilder()
    y = F + 3
    while y < CORE_TOP - 0.5:
        mb.add_box(C + 0.3, 0.35, C + 0.3, 0, y, 0)
        y += 3
    for nx, nz in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        for off in (-C / 6, C / 6):
            x = nx * (C / 2 - 0.05) if nx else off
            z = nz * (C / 2 - 0.05) if nz else off
            mb.add_box(0.3, core_h, 0.3, x, F + core_h / 2, z)
    mb.to_object("Floor_Bands_Mullions", steel, cols["Core"])

    # ---- crown + skylight
    mb = MeshBuilder(); mb.add_frustum_square(C / 2, C / 2 + 2.2, CORE_TOP, CORE_TOP + 2.4)
    mb.to_object("Crown", concrete, cols["Crown"])
    mb = MeshBuilder(); mb.add_box(C - 0.6, 0.3, C - 0.6, 0, CORE_TOP + 2.55, 0)
    mb.to_object("Skylight_Glass", glass, cols["Crown"])
    mb = MeshBuilder()
    mb.add_box(C - 0.2, 0.45, 0.5, 0, CORE_TOP + 2.6, 0); mb.add_box(0.5, 0.45, C - 0.2, 0, CORE_TOP + 2.6, 0)
    mb.to_object("Skylight_Bars", steel, cols["Crown"])

    # ---- entrance (front)
    mb = MeshBuilder(); mb.add_box(3, 3.6, 0.4, 0, F + 1.8, C / 2 + 0.1)
    mb.to_object("Entrance_Doors", door, cols["Entrance"])
    mb = MeshBuilder(); mb.add_box(4.6, 0.4, 2.0, 0, F + 3.9, C / 2 + 0.9)
    mb.to_object("Entrance_Canopy", concrete, cols["Entrance"])

    # ---- buttresses, ties and X-bracing
    if INCLUDE_BUTTRESSES:
        n_l = max(1, BRACE_LEVELS)
        ya, yb = F + 2.5, CORE_TOP - 5
        levels = [ya + (yb - ya) * k / n_l for k in range(n_l + 1)] + [CORE_TOP - 0.8]
        bracing = MeshBuilder()
        for (sx, sz), nm in zip(diagonals, names):
            d = Vector((sx, 0, sz)).normalized()
            side = Vector((-d.z, 0, d.x))

            def at(r, yy):
                v = d * r; v.y = yy; return v

            pts, N, y0, y1 = [], 56, F - 0.4, H - 0.5
            for j in range(N + 1):
                yy = y0 + (y1 - y0) * j / N
                pts.append(at(r_outer(yy), yy))
            mb = MeshBuilder(); mb.sweep_rect(pts, 2.0, 1.6, side)
            for yy in levels:      # horizontal ties are part of the buttress system
                mb.sweep_rect([at(RC - 0.4, yy), at(r_outer(yy), yy)], 0.7, 0.7, side)
            mb.to_object("Buttress_" + nm, concrete, cols["Buttresses"])
            if INCLUDE_BRACING:
                for k in range(n_l):
                    yA, yB = levels[k], levels[k + 1]
                    bracing.sweep_rect([at(RC - 0.4, yA), at(r_outer(yB), yB)], 0.6, 0.6, side)
                    bracing.sweep_rect([at(r_outer(yA), yA), at(RC - 0.4, yB)], 0.6, 0.6, side)
        if bracing.faces:
            bracing.to_object("XBracing_Buttress", steel, cols["Bracing"])

    if INCLUDE_CORE_BRACING:
        mb = MeshBuilder()
        yA, yB, e, o = H * 0.38, H * 0.68, C / 2 - 0.6, C / 2 + 0.2
        for nx, nz in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            n = Vector((nx, 0, nz)); t = Vector((-nz, 0, nx))

            def P(u, yy):
                v = n * o + t * u; v.y = yy; return v

            mb.sweep_rect([P(-e, yA), P(e, yB)], 0.5, 0.6, n)
            mb.sweep_rect([P(e, yA), P(-e, yB)], 0.5, 0.6, n)
        mb.to_object("XBracing_Core", steel, cols["Bracing"])
    return root


# ----------------------------------------------------------------- export
def select_tower(root):
    bpy.ops.object.select_all(action="DESELECT")
    objs = list(root.all_objects)
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    return objs


def export_stl(path, scale):
    try:      # Blender 4.1+
        bpy.ops.wm.stl_export(filepath=path, export_selected_objects=True,
                              global_scale=scale, use_scene_unit=False)
    except (AttributeError, TypeError, RuntimeError):
        bpy.ops.export_mesh.stl(filepath=path, use_selection=True,
                                global_scale=scale, use_scene_unit=False)


def export_all(root):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    select_tower(root)
    # 1 BU = 1 cm. Scale the whole model so it is PRINT_MAX_MM tall: it fits a 22 cm printer.
    top = max((o.matrix_world @ Vector(c)).z for o in root.all_objects if o.type == "MESH" for c in o.bound_box)
    export_stl(os.path.join(EXPORT_DIR, "tower_blender_print_215mm.stl"), PRINT_MAX_MM / top)
    try:
        bpy.ops.export_scene.gltf(filepath=os.path.join(EXPORT_DIR, "tower_blender.glb"),
                                  export_format="GLB", use_selection=True)
    except Exception as exc:          # glTF add-on disabled
        print("GLB export skipped:", exc)
    print("Exported to", EXPORT_DIR)


if __name__ == "__main__":
    tower_root = build()
    # frame the model in the viewport (when running with a UI)
    for area in getattr(bpy.context.screen, "areas", []) or []:
        if area.type == "VIEW_3D":
            area.spaces[0].clip_end = 10000
    if EXPORT:
        export_all(tower_root)
