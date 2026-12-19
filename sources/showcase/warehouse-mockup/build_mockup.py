"""Low-fidelity lit mock-up of the Warehouse of Illusions scene.

Run:  blender --background --factory-startup --python build_mockup.py -- [--preview] [--only hero]
Reads layout.json (placement registry), builds the shell and flat-albedo stand-ins,
adds the planned fixtures, and renders the judged cameras for afternoon and evening.
"""
import bpy, json, math, os, sys
from mathutils import Vector, Matrix, Euler, Quaternion
from math import radians, sin, cos, tan, pi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "mockup")
RENDERS = os.path.join(OUT, "renders")
os.makedirs(RENDERS, exist_ok=True)
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
PREVIEW = "--preview" in argv
ONLY = argv[argv.index("--only") + 1] if "--only" in argv else None
STATES = argv[argv.index("--state") + 1].split(",") if "--state" in argv else ["afternoon", "evening"]

with open(os.path.join(HERE, "layout.json")) as f:
    LAYOUT = json.load(f)
H = LAYOUT["hall"]

# ---------- materials ----------
MATS = {}
def mat(name, color, rough=0.8, metal=0.0, trans=0.0, emit=None, emit_strength=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if trans > 0:
        bsdf.inputs["Transmission Weight"].default_value = trans
        bsdf.inputs["IOR"].default_value = 1.45
    if emit is not None:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    m["_base"] = list(color)
    MATS[name] = m
    return m

def define_materials():
    MATS.clear()
    mat("brick", (0.30, 0.155, 0.105), 0.88)
    mat("plaster_panel", (0.44, 0.235, 0.085), 0.9)
    mat("brick_arch", (0.36, 0.20, 0.135), 0.86)
    mat("brick_pale", (0.46, 0.38, 0.30), 0.9)
    mat("brick_blind", (0.26, 0.132, 0.09), 0.9)
    mat("door_navy", (0.028, 0.035, 0.058), 0.72)
    mat("door_navy_panel", (0.045, 0.055, 0.085), 0.7)
    mat("door_frame", (0.018, 0.02, 0.028), 0.78)
    mat("rope", (0.29, 0.22, 0.115), 0.93)
    mat("rope_dark", (0.19, 0.135, 0.068), 0.95)
    mat("roofdeck", (0.115, 0.075, 0.045), 0.82)
    mat("roofslat", (0.21, 0.14, 0.085), 0.86)
    mat("timber", (0.145, 0.09, 0.052), 0.72)
    mat("floor", (0.46, 0.28, 0.13), 0.58)
    mat("stagewood", (0.21, 0.14, 0.085), 0.62)
    mat("velvet", (0.31, 0.022, 0.03), 0.94)
    mat("velvet_dark", (0.17, 0.015, 0.02), 0.95)
    mat("velvet_red", (0.42, 0.07, 0.055), 0.9)
    mat("wood_furn", (0.165, 0.085, 0.045), 0.48)
    mat("black", (0.018, 0.018, 0.022), 0.84)
    mat("cloth_black", (0.007, 0.007, 0.009), 0.96, 0.0)
    mat("steel_grey", (0.34, 0.37, 0.42), 0.5, 0.45)
    cb = MATS["cloth_black"].node_tree.nodes["Principled BSDF"]
    if "Specular IOR Level" in cb.inputs:
        cb.inputs["Specular IOR Level"].default_value = 0.05
    mat("brass", (0.58, 0.38, 0.12), 0.32, 0.95)
    mat("leather", (0.23, 0.105, 0.05), 0.6)
    mat("leather_pale", (0.52, 0.40, 0.25), 0.7)
    mat("trunk_teal", (0.055, 0.15, 0.16), 0.6)
    mat("trunk_dark", (0.026, 0.05, 0.045), 0.58)
    _trunk_mat = mat("trunk_leather_dark", (0.029, 0.011, 0.0045), 0.90)
    if "Specular IOR Level" in _trunk_mat.node_tree.nodes["Principled BSDF"].inputs:
        _trunk_mat.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.22
    mat("crate_green", (0.16, 0.20, 0.17), 0.62)
    mat("trunk_red", (0.22, 0.05, 0.04), 0.62)
    mat("magenta_trim", (0.16, 0.030, 0.085), 0.82)
    mat("lining_purple", (0.085, 0.018, 0.050), 0.9)
    mat("canvas", (0.52, 0.43, 0.30), 0.86)
    mat("canvas_red", (0.36, 0.13, 0.11), 0.85)
    mat("canvas_blue", (0.14, 0.24, 0.34), 0.85)
    mat("canvas_green", (0.16, 0.24, 0.15), 0.85)
    mat("canvas_tan", (0.42, 0.28, 0.15), 0.84)
    mat("canvas_teal", (0.07, 0.23, 0.26), 0.86)
    mat("canvas_teal_pale", (0.24, 0.41, 0.41), 0.86)
    mat("canvas_teal_deep", (0.05, 0.16, 0.22), 0.86)
    mat("canvas_rose", (0.40, 0.15, 0.18), 0.86)
    mat("canvas_cream", (0.70, 0.64, 0.52), 0.88)
    mat("canvas_cream_stain", (0.38, 0.30, 0.20), 0.9)
    mat("canvas_ochre", (0.42, 0.24, 0.10), 0.86)
    mat("canvas_ochre_rose", (0.38, 0.16, 0.11), 0.86)
    mat("paper_roll", (0.80, 0.74, 0.58), 0.84)
    mat("paper_roll_dark", (0.42, 0.35, 0.24), 0.88)
    mat("wood_pale", (0.62, 0.52, 0.38), 0.8)
    mat("wood_weathered", (0.40, 0.34, 0.25), 0.86)
    mat("wood_open_box", (0.05, 0.032, 0.018), 0.88)
    mat("wood_rail", (0.065, 0.036, 0.020), 0.86)
    mat("alum", (0.60, 0.62, 0.64), 0.35, 0.85)
    mat("steel", (0.55, 0.56, 0.58), 0.35, 0.9)
    mat("tin", (0.68, 0.69, 0.70), 0.4)
    mat("slate", (0.07, 0.08, 0.09), 0.55)
    mat("iron", (0.055, 0.055, 0.06), 0.5, 0.9)
    mat("iron_worn", (0.11, 0.10, 0.085), 0.6, 0.75)
    mat("glass", (0.9, 0.95, 0.95), 0.04, 0.0, 0.96)
    mat("crystal", (0.9, 0.95, 0.95), 0.04, 0.0, 0.96)
    mat("bronze", (0.20, 0.13, 0.07), 0.55, 0.55)
    mat("trunk_blue", (0.030, 0.045, 0.080), 0.58)
    mat("trunk_brown", (0.14, 0.065, 0.035), 0.60)
    mat("gilt", (0.62, 0.50, 0.24), 0.45, 0.55)
    mat("cloth_tan", (0.11, 0.055, 0.035), 0.92)
    mat("cloth_tan_light", (0.24, 0.14, 0.085), 0.92)
    mat("cloth_tan_shadow", (0.030, 0.014, 0.009), 0.94)
    mat("paper", (0.78, 0.73, 0.58), 0.8)
    mat("mannequin", (0.55, 0.55, 0.55), 0.8)
    mat("doorwood", (0.12, 0.075, 0.045), 0.75)
    mat("candle", (0.82, 0.77, 0.62), 0.7)

def state_mats(state):
    afternoon = state == "afternoon"
    mat("sky_pane", (0.75, 0.85, 1.0) if afternoon else (0.05, 0.08, 0.16), 0.5, 0.0, 0.0,
        emit=(0.55, 0.72, 1.0) if afternoon else (0.12, 0.2, 0.42),
        emit_strength=1.6 if afternoon else 0.25)
    mat("flame", (1.0, 0.55, 0.2), 0.5, 0.0, 0.0, emit=(1.0, 0.52, 0.08), emit_strength=0.0 if afternoon else 9.0)
    mat("bulb_off", (0.12, 0.11, 0.10), 0.45)
    mat("bulb_on", (1.0, 0.75, 0.4), 0.4, 0.0, 0.0, emit=(1.0, 0.42, 0.04), emit_strength=0.0 if afternoon else 130.0)
    MATS["bulb_on"]["_on"] = not afternoon
    mat("lens_on", (1.0, 0.8, 0.55), 0.3, 0.0, 0.0, emit=(1.0, 0.50, 0.08), emit_strength=0.0 if afternoon else 1.3)
    mat("bulb_lamp", (0.03, 0.03, 0.03), 0.8, 0.0, 0.0, emit=(1.0, 0.74, 0.44), emit_strength=0.0 if afternoon else 0.5)
    mat("bulb_table", (1.0, 0.75, 0.4), 0.4, 0.0, 0.0, emit=(1.0, 0.40, 0.08), emit_strength=0.0 if afternoon else 4.0)
    mat("bulb_work", (1.0, 0.75, 0.4), 0.4, 0.0, 0.0, emit=(1.0, 0.44, 0.20), emit_strength=0.0 if afternoon else 85.0)
    mat("glass_work", (0.9, 0.95, 0.95), 0.04, 0.0, 0.96)
    MATS["bulb_lamp"]["_on"] = not afternoon
    MATS["lens_on"]["_on"] = not afternoon
    if not afternoon:
        # warm translucent lantern glass, soft highlights: keeps panes under the clip ceiling
        gb = MATS["glass"].node_tree.nodes["Principled BSDF"]
        gb.inputs["Base Color"].default_value = (0.39, 0.25, 0.13, 1.0)
        gb.inputs["Roughness"].default_value = 0.38
        gb.inputs["Transmission Weight"].default_value = 0.16
        gb.inputs["Specular IOR Level"].default_value = 0.12
        gwb = MATS["glass_work"].node_tree.nodes["Principled BSDF"]
        gwb.inputs["Base Color"].default_value = (0.22, 0.16, 0.12, 1.0)
        gwb.inputs["Roughness"].default_value = 0.42
        gwb.inputs["Transmission Weight"].default_value = 0.10
        gwb.inputs["Specular IOR Level"].default_value = 0.10
        # softer evening brass sheen: keeps point-light glints under the clip ceiling
        MATS["brass"].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.62

# ---------- mesh builder ----------
class MB:
    def __init__(self, name):
        self.name = name
        self.v = []
        self.f = []
        self.m = []
        self.mats = []
        self.mat_index = {}
    def _mi(self, m):
        if m.name not in self.mat_index:
            self.mat_index[m.name] = len(self.mats)
            self.mats.append(m)
        return self.mat_index[m.name]
    def raw(self, verts, faces, m):
        o = len(self.v); mi = self._mi(m)
        self.v.extend(verts); self.f.extend([tuple(i + o for i in f) for f in faces])
        self.m.extend([mi] * len(faces))
    def box(self, c, s, m, rot=None):
        cx, cy, cz = c; sx, sy, sz = s
        pts = [Vector((x * sx / 2, y * sy / 2, z * sz / 2)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        if rot is not None:
            R = Euler(rot).to_matrix()
            pts = [R @ p for p in pts]
        pts = [(p.x + cx, p.y + cy, p.z + cz) for p in pts]
        faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        self.raw(pts, faces, m)
    def cyl(self, c, r, h, m, axis='z', segs=12, r2=None):
        r2 = r if r2 is None else r2
        cx, cy, cz = c
        ring1, ring2 = [], []
        for i in range(segs):
            a = 2 * pi * i / segs
            ca, sa = cos(a), sin(a)
            if axis == 'z':
                ring1.append((cx + r * ca, cy + r * sa, cz - h / 2))
                ring2.append((cx + r2 * ca, cy + r2 * sa, cz + h / 2))
            elif axis == 'y':
                ring1.append((cx + r * ca, cy - h / 2, cz + r * sa))
                ring2.append((cx + r2 * ca, cy + h / 2, cz + r2 * sa))
            else:
                ring1.append((cx - h / 2, cy + r * ca, cz + r * sa))
                ring2.append((cx + h / 2, cy + r2 * ca, cz + r2 * sa))
        pts = ring1 + ring2
        faces = []
        for i in range(segs):
            j = (i + 1) % segs
            faces.append((i, j, segs + j, segs + i))
        faces.append(tuple(range(segs - 1, -1, -1)))
        faces.append(tuple(range(segs, 2 * segs)))
        self.raw(pts, faces, m)
    def sphere(self, c, r, m, segs=10, rings=6, scale=(1, 1, 1)):
        cx, cy, cz = c; sx, sy, sz = scale
        pts = [(cx, cy, cz + r * sz)]
        for j in range(1, rings):
            th = pi * j / rings
            for i in range(segs):
                ph = 2 * pi * i / segs
                pts.append((cx + r * sx * sin(th) * cos(ph), cy + r * sy * sin(th) * sin(ph), cz + r * sz * cos(th)))
        pts.append((cx, cy, cz - r * sz))
        faces = []
        for i in range(segs):
            faces.append((0, 1 + i, 1 + (i + 1) % segs))
        for j in range(rings - 2):
            for i in range(segs):
                a = 1 + j * segs + i; b = 1 + j * segs + (i + 1) % segs
                c2 = 1 + (j + 1) * segs + i; d = 1 + (j + 1) * segs + (i + 1) % segs
                faces.append((a, c2, d, b))
        last = len(pts) - 1; base = 1 + (rings - 2) * segs
        for i in range(segs):
            faces.append((last, base + (i + 1) % segs, base + i))
        self.raw(pts, faces, m)
    def torus(self, c, R, r, m, axis='z', segs=14, sides=5):
        cx, cy, cz = c
        pts = []
        for i in range(segs):
            a = 2 * pi * i / segs
            for j in range(sides):
                b = 2 * pi * j / sides
                rr = R + r * cos(b)
                if axis == 'z':
                    pts.append((cx + rr * cos(a), cy + rr * sin(a), cz + r * sin(b)))
                elif axis == 'y':
                    pts.append((cx + rr * cos(a), cy + r * sin(b), cz + rr * sin(a)))
                else:
                    pts.append((cx + r * sin(b), cy + rr * cos(a), cz + rr * sin(a)))
        faces = []
        for i in range(segs):
            ni = (i + 1) % segs
            for j in range(sides):
                nj = (j + 1) % sides
                faces.append((i * sides + j, ni * sides + j, ni * sides + nj, i * sides + nj))
        self.raw(pts, faces, m)
    def arc_torus(self, c, R, r, m, a0, a1, axis='x', segs=12, sides=5):
        cx, cy, cz = c
        pts = []
        for i in range(segs + 1):
            a = a0 + (a1 - a0) * i / segs
            for j in range(sides):
                b = 2 * pi * j / sides
                rr = R + r * cos(b)
                if axis == 'z':
                    pts.append((cx + rr * cos(a), cy + rr * sin(a), cz + r * sin(b)))
                elif axis == 'y':
                    pts.append((cx + rr * cos(a), cy + r * sin(b), cz + rr * sin(a)))
                else:
                    pts.append((cx + r * sin(b), cy + rr * cos(a), cz + rr * sin(a)))
        faces = []
        for i in range(segs):
            for j in range(sides):
                nj = (j + 1) % sides
                faces.append((i * sides + j, (i + 1) * sides + j, (i + 1) * sides + nj, i * sides + nj))
        self.raw(pts, faces, m)
    def cyl_between(self, p1, p2, r, m, segs=12):
        p1 = Vector(p1); p2 = Vector(p2); d = p2 - p1
        if d.length < 1e-6: return
        z = d.normalized()
        ref = Vector((0, 0, 1)) if abs(z.z) < 0.9 else Vector((1, 0, 0))
        x = z.cross(ref).normalized(); y = z.cross(x).normalized()
        ring1, ring2 = [], []
        for i in range(segs):
            a = 2 * pi * i / segs
            off = x * (cos(a) * r) + y * (sin(a) * r)
            ring1.append(tuple(p1 + off)); ring2.append(tuple(p2 + off))
        pts = ring1 + ring2
        faces = [tuple(reversed(range(segs))), tuple(range(segs, 2 * segs))]
        for i in range(segs):
            j = (i + 1) % segs
            faces.append((i, j, segs + j, segs + i))
        self.raw(pts, faces, m)
    def beam(self, p1, p2, w, h, m):
        p1 = Vector(p1); p2 = Vector(p2)
        d = p2 - p1; length = d.length
        mid = (p1 + p2) / 2
        q = d.to_track_quat('X', 'Z')
        R = q.to_matrix()
        pts = []
        for x in (-0.5, 0.5):
            for y in (-0.5, 0.5):
                for z in (-0.5, 0.5):
                    p = R @ Vector((x * length, y * w, z * h)) + mid
                    pts.append((p.x, p.y, p.z))
        faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        self.raw(pts, faces, m)
    def finish(self, pos=(0, 0, 0), yaw=0.0, tilt_x=0.0, tilt_y=0.0):
        if tilt_x or tilt_y:
            R = Euler((radians(tilt_x), radians(tilt_y), 0.0)).to_matrix()
            self.v = [tuple(R @ Vector(v)) for v in self.v]
        mesh = bpy.data.meshes.new(self.name)
        mesh.from_pydata(self.v, [], self.f)
        mesh.update()
        for m in self.mats:
            mesh.materials.append(m)
        for i, poly in enumerate(mesh.polygons):
            poly.material_index = self.m[i]
            poly.use_smooth = False
        obj = bpy.data.objects.new(self.name, mesh)
        bpy.context.collection.objects.link(obj)
        obj.location = pos
        obj.rotation_euler = (0, 0, radians(yaw))
        return obj

# ---------- shell ----------
def build_shell():
    W = H["width"]; L = H["length"]; E = H["wall_top"]; PT = H["post_top"]; R = H["ridge"]
    hw = W / 2; hl = L / 2
    # floor and walls
    mb = MB("shell_floor")
    mb.box((0, 0, -0.05), (W + 0.4, L + 0.4, 0.1), MATS["floor"])
    # plank seams running the hall length at 0.4 m centres
    for i in range(1, 35):
        x = -hw + i * (W / 35.0)
        mb.box((x, 0, 0.001), (0.012, L, 0.002), MATS["timber"])
    # staggered butt joints across individual plank lanes
    for i in range(35):
        xc = -hw + (i + 0.5) * (W / 35.0)
        for j in range(2):
            yj = -hl + ((i * 7.3 + j * 11.9 + 3.1) % 26.0) + 1.0
            mb.box((xc, yj, 0.001), (W / 35.0, 0.012, 0.002), MATS["timber"])
    mb.finish()
    mb = MB("shell_walls")
    for sx in (-1, 1):
        # side wall in three courses; the middle band is set back 0.13 for the S04 wall-plate rebate z 2.46..2.72
        mb.box((sx * (hw + 0.2625), 0, 1.23), (0.475, L + 0.5, 2.46), MATS["brick"])
        ys = [-hl + H["bay_length"] * k for k in range(H["trusses"])]
        for k in range(len(ys) - 1):
            ya, yb = ys[k] + 0.26, ys[k + 1] - 0.26
            ym = 0.5 * (ya + yb)
            for ci, (c0, c1) in enumerate(((ya, ym - 0.025), (ym + 0.025, yb))):
                for zi, (z0, z1) in enumerate(((0.06, 0.84), (0.89, 1.63), (1.68, 2.40))):
                    matn = "plaster_panel" if (k + ci + zi) % 2 == 0 else "brick"
                    mb.box((sx * (hw + 0.0125), 0.5 * (c0 + c1), 0.5 * (z0 + z1)), (0.025, c1 - c0, z1 - z0), MATS[matn])
        mb.box((sx * (hw + 0.315), 0, 2.59), (0.37, L + 0.5, 0.26), MATS["brick"])
        mb.box((sx * (hw + 0.25), 0, 2.815), (0.5, L + 0.5, 0.19), MATS["brick"])
    mb.box((0, -(hl + 0.25), E / 2), (W + 0.5, 0.5, E), MATS["brick"])
    mb.box((0, (hl + 0.25), E / 2), (W + 0.5, 0.5, E), MATS["brick"])
    # gables
    for sy in (-1, 1):
        y = sy * (hl + 0.25)
        verts = [(-hw - 0.25, y - 0.25, E), (hw + 0.25, y - 0.25, E), (0, y - 0.25, R),
                 (-hw - 0.25, y + 0.25, E), (hw + 0.25, y + 0.25, E), (0, y + 0.25, R)]
        faces = [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]
        if sy > 0:
            faces = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
        mb.raw(verts, faces, MATS["brick_pale" if sy < 0 else "brick"])
    # stage flank openings: blue-grey vertical plank panel on the right wall,
    # vertical dark boards on the left wall, both in dark timber frames
    for sx in (1, -1):
        yc = -11.2
        xf = sx * (hw - 0.03)
        for dy in (-0.70, 0.70):
            mb.box((xf, yc + dy, 1.45), (0.06, 0.10, 2.90), MATS["door_frame"])
        mb.box((xf, yc, 2.85), (0.06, 1.50, 0.10), MATS["door_frame"])
        mb.box((sx * (hw - 0.0225), yc, 1.45), (0.025, 1.30, 2.70), MATS["door_navy"])
        if sx < 0:
            mb.box((sx * (hw - 0.028), yc, 1.45), (0.02, 1.28, 2.64), MATS["black"])
            for i in range(5):
                by = yc - 0.51 + i * 0.26
                mb.box((sx * (hw - 0.045), by, 1.45), (0.035, 0.24, 2.64), MATS["door_navy_panel"])
            mb.box((sx * (hw - 0.02), yc, 2.86), (0.08, 1.56, 0.14), MATS["timber"])
        else:
            mb.box((sx * (hw - 0.028), yc, 1.45), (0.02, 1.28, 2.64), MATS["black"])
            for i in range(5):
                by = yc - 0.51 + i * 0.26
                mb.box((sx * (hw - 0.045), by, 1.45), (0.035, 0.24, 2.64), MATS["door_navy"])
    # shallow blind same-brick arch on the right wall behind the workbench
    x = -(hw - 0.015)
    mb.box((x, 0.2, 1.15), (0.03, 1.5, 2.0), MATS["brick_blind"])
    mb.cyl((x, 0.2, 2.15), 0.75, 0.03, MATS["brick_blind"], axis='x', segs=18)
    # plain brick pilasters to the plate underside at every truss line on both side walls
    for k in range(H["trusses"]):
        yt = -hl + H["bay_length"] * k
        for sx in (-1, 1):
            mb.box((sx * (hw - 0.075), yt, 1.36), (0.15, 0.35, 2.72), MATS["brick"])
    mb.finish()

    # roof slopes with window openings
    SL = math.hypot(hw, R - E)
    def p_on(sign, s, y, off=0.06):
        x = sign * (hw - hw * s / SL)
        z = E + (R - E) * s / SL
        # outward normal
        nx = sign * (R - E) / SL
        nz = hw / SL
        return (x + nx * off, y, z + nz * off)
    mb = MB("shell_roof")
    rw = H["roof_window"]
    s0, s1 = rw["s0"], rw["s1"]
    nper = rw.get("per_bay", 3)
    half = rw["width"] / 2
    centres = [-hl + H["bay_length"] * (k + (j + 0.5) / nper) for k in range(H["bays"]) for j in range(nper)]
    sbands = [(0, s0, "full"), (s0, s1, "holes"), (s1, SL, "full")]
    for sign in (-1, 1):
        for (sa, sb, mode) in sbands:
            if mode == "full":
                ya, yb = -hl, hl
                quad = [p_on(sign, sa, ya), p_on(sign, sb, ya), p_on(sign, sb, yb), p_on(sign, sa, yb)]
                if sign < 0:
                    quad = quad[::-1]
                mb.raw(quad, [(0, 1, 2, 3)], MATS["roofdeck"])
            else:
                edges = [-hl]
                for c in centres:
                    edges += [c - half, c + half]
                edges.append(hl)
                for i in range(0, len(edges), 2):
                    ya, yb = edges[i], edges[i + 1]
                    if yb - ya < 1e-4:
                        continue
                    quad = [p_on(sign, sa, ya), p_on(sign, sb, ya), p_on(sign, sb, yb), p_on(sign, sa, yb)]
                    if sign < 0:
                        quad = quad[::-1]
                    mb.raw(quad, [(0, 1, 2, 3)], MATS["roofdeck"])
        # single round-arched timber-framed windows, 3x3 panes with 2 vertical and 2 horizontal iron bars
        fr = rw.get("frame", 0.12)
        s_spring = s1 - half
        for c in centres:
            # timber sill, jambs and arch ring on the roof plane
            mb.beam(p_on(sign, s0 + fr / 2, c - half, 0.03), p_on(sign, s0 + fr / 2, c + half, 0.03), 0.10, fr, MATS["timber"])
            for sv in (-1, 1):
                v = sv * (half - fr / 2)
                mb.beam(p_on(sign, s0, c + v, 0.03), p_on(sign, s_spring, c + v, 0.03), 0.10, fr, MATS["timber"])
            nseg = 12
            for i in range(nseg):
                a0 = math.pi * i / nseg
                a1 = math.pi * (i + 1) / nseg
                rm = half - fr / 2
                p1 = p_on(sign, s_spring + rm * math.sin(a0), c + rm * math.cos(a0), 0.03)
                p2 = p_on(sign, s_spring + rm * math.sin(a1), c + rm * math.cos(a1), 0.03)
                mb.beam(p1, p2, 0.10, fr, MATS["timber"])
            # spandrel panels fill the deck rectangle outside the arch
            for sv in (-1, 1):
                corner = p_on(sign, s1, c + sv * half, 0.065)
                pts = [corner]
                for i in range(nseg + 1):
                    a = math.pi / 2 * i / nseg
                    pts.append(p_on(sign, s_spring + half * math.sin(a), c + sv * half * math.cos(a), 0.065))
                if sign > 0:
                    pts = pts[::-1]
                faces = [(0, i, i + 1) for i in range(1, len(pts) - 1)]
                mb.raw(pts, faces, MATS["roofdeck"])
            # 2 vertical iron bars (3 columns)
            inner = half - fr
            vbar = half / 3.0
            for sv in (-1, 1):
                v = sv * vbar
                s_top = s_spring + math.sqrt(max(inner * inner - v * v, 0.0))
                mb.beam(p_on(sign, s0 + fr, c + v, 0.02), p_on(sign, s_top, c + v, 0.02), 0.06, 0.06, MATS["iron"])
            # 2 horizontal iron bars (3 rows)
            straight_h = (s_spring - (s0 + fr))
            for hf in (1.0 / 3.0, 2.0 / 3.0):
                sh = (s0 + fr) + straight_h * hf
                mb.beam(p_on(sign, sh, c - inner, 0.02), p_on(sign, sh, c + inner, 0.02), 0.06, 0.06, MATS["iron"])
        # slatted soffit boards across the slope between the common rafters, with dark gaps
        slat_w = 0.09; slat_t = 0.035; slat_pitch = 0.15
        nx = sign * (R - E) / SL; nz = hw / SL
        tx = -sign * hw / SL; tz = (R - E) / SL
        for i in range(int(SL / slat_pitch)):
            s = (i + 0.5) * slat_pitch
            if s + slat_w / 2 <= s0 or s - slat_w / 2 >= s1:
                segs = [(-hl, hl)]
            elif s - slat_w / 2 >= s0 and s + slat_w / 2 <= s1:
                segs = []
                for k in range(H["bays"]):
                    y0 = -hl + H["bay_length"] * k
                    ya = y0 + 0.02
                    for j in range(nper):
                        c = y0 + H["bay_length"] * (j + 0.5) / nper
                        segs.append((ya, c - half - 0.02))
                        ya = c + half + 0.02
                    segs.append((ya, y0 + H["bay_length"] - 0.02))
                segs = [(a, b) for (a, b) in segs if b - a > 0.05]
            else:
                continue
            mx = sign * (hw - hw * s / SL); mz = E + (R - E) * s / SL
            cx = mx + nx * (-0.025); cz = mz + nz * (-0.025)
            for (ya, yb) in segs:
                ym = 0.5 * (ya + yb); hy = 0.5 * (yb - ya)
                pts = []
                for dy in (-hy, hy):
                    for dt in (-slat_w / 2, slat_w / 2):
                        for dn in (-slat_t / 2, slat_t / 2):
                            pts.append((cx + tx * dt + nx * dn, ym + dy, cz + tz * dt + nz * dn))
                faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
                mb.raw(pts, faces, MATS["roofslat"])
    mb.finish()

    # trusses, purlins, braces: low brick walls (top 2.91), post heads at 5.2,
    # ridge 10.2; tie beams span post to post only; rafters pass through post heads
    WT = H["wall_top"]; PT = H["post_top"]
    mb = MB("shell_trusses")
    for k in range(H["trusses"]):
        y = -hl + H["bay_length"] * k
        # tie beam post to post
        mb.beam((-4.8, y, 5.1), (4.8, y, 5.1), 0.26, 0.3, MATS["timber"])
        # principal rafters low eaves to ridge through post heads
        mb.beam((-hw, y, WT), (0, y, R), 0.22, 0.26, MATS["timber"])
        mb.beam((hw, y, WT), (0, y, R), 0.22, 0.26, MATS["timber"])
        # king post
        mb.beam((0, y, 5.05), (0, y, R - 0.15), 0.2, 0.22, MATS["timber"])
        # struts rooted on the king post just above the tie, rising outward to the principal rafters
        for sx in (-1, 1):
            mb.beam((sx * 0.08, y, 5.41), (sx * 2.50, y, 7.41), 0.12, 0.16, MATS["timber"])
        # inboard posts with a sloping head seat cut to the principal rafter underside, and base blocks
        for sx in (-1, 1):
            px = sx * 4.8
            xin, xout = px - sx * 0.18, px + sx * 0.18
            S = H.get("x_scale", 1.0)
            z_in = 10.012 - 1.3352 * abs(xin * S)
            z_out = 10.012 - 1.3352 * abs(xout * S)
            y0, y1 = y - 0.18, y + 0.18
            pv = [(xin, y0, 0.0), (xout, y0, 0.0), (xout, y1, 0.0), (xin, y1, 0.0),
                  (xin, y0, z_in), (xout, y0, z_out), (xout, y1, z_out), (xin, y1, z_in)]
            pf = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
            mb.raw(pv, pf, MATS["timber"])
            # upper post extension above the tie/rafter joint
            mb.box((px, y, 6.00), (0.36, 0.36, 1.60), MATS["timber"])
            mb.box((px, y, 0.08), (0.5, 0.5, 0.16), MATS["timber"])
            # two longitudinal knee braces per post, +y and -y, springing to the S22 girder underside
            for sy in (-1, 1):
                if sy < 0:
                    side = 1.0 if px > 0 else -1.0
                    mb.beam((px - side * 0.18, y - 0.10, 3.59), (px - side * 0.02, y - 0.95, 4.69), 0.16, 0.20, MATS["timber"])
                else:
                    mb.beam((px, y + 0.10, 3.59), (px, y + 0.95, 4.69), 0.16, 0.20, MATS["timber"])
    # dense common rafters at 0.4 m centres; those crossing a window run only below and above it
    def slope_pt(sign, s, yy):
        return (sign * (hw - hw * s / SL), yy, E + (R - E) * s / SL)
    for k in range(H["bays"]):
        y0 = -hl + H["bay_length"] * k
        win_c = [y0 + H["bay_length"] * (j + 0.5) / nper for j in range(nper)]
        for m in range(1, 14):
            y = y0 + H["bay_length"] * m / 14.0
            in_win = any(abs(y - c) < half + 0.02 for c in win_c)
            for sign in (-1, 1):
                if in_win:
                    mb.beam((sign * hw, y, E), slope_pt(sign, s0, y), 0.07, 0.10, MATS["timber"])
                    mb.beam(slope_pt(sign, s1, y), (0, y, R), 0.07, 0.10, MATS["timber"])
                else:
                    mb.beam((sign * hw, y, E), (0, y, R), 0.07, 0.10, MATS["timber"])
    # wall plates close the eaves junction; post-line plates link frame heads along the hall
    for sx in (-1, 1):
        # eaves closure strip seals the roof deck edge onto the brick wall top
        mb.box((sx * 7.15, 0, 2.93), (0.30, L, 0.14), MATS["timber"])
        # S04 wall plate lower chord, half let into the brick face rebate
        mb.box((sx * 7.00, 0, 2.59), (0.26, L, 0.26), MATS["timber"])
        # S22 blocked post-line girder: top sill chord, lower chord and 8 spacer blocks per bay
        mb.box((sx * 4.8, 0, 4.89), (0.26, L, 0.12), MATS["timber"])
        mb.box((sx * 4.8, 0, 4.66), (0.26, L, 0.20), MATS["timber"])
        for k in range(H["bays"]):
            y0 = -hl + H["bay_length"] * k
            for m in range(8):
                if m == 0 and k > 0:
                    continue  # shared truss-line block already built with the previous bay
                yb = y0 + H["bay_length"] * m / 7.0
                mb.box((sx * 4.8, yb, 4.79), (0.24, 0.16, 0.15), MATS["timber"])
    # purlins and ridge; ridge cap closes the deck apex
    mb.beam((0, -hl, R - 0.2), (0, hl, R - 0.2), 0.18, 0.18, MATS["timber"])
    mb.box((0, 0, R + 0.09), (0.5, L, 0.14), MATS["timber"])
    for sign in (-1, 1):
        for s, dep in ((1.20, 0.11), (2.45, 0.14), (5.35, 0.14), (6.80, 0.11)):
            x = sign * (hw - hw * s / SL); z = E + (R - E) * s / SL - 0.171
            mb.beam((x, -hl, z), (x, hl, z), dep, dep, MATS["timber"])
    mb.finish()

    # gable windows (sky panes with dark frames)
    mb = MB("shell_gable_windows")
    for (wx, wz, ww, wh, wy) in []:
        mb.box((wx, wy, wz), (ww, 0.04, wh), MATS["sky_pane"])
        mb.box((wx, wy - (0.03 if wy < 0 else -0.03), wz), (0.05, 0.05, wh), MATS["iron"])
        for fz in (-0.3, 0.3):
            mb.box((wx, wy - (0.03 if wy < 0 else -0.03), wz + fz * wh), (ww, 0.05, 0.05), MATS["iron"])
    mb.finish()

    # stage
    st = H["stage"]
    sw, fy, by, sh = st["width"], st["front_y"], st["back_y"], st["height"]
    mb = MB("shell_stage")
    mb.box((0, (fy + by) / 2, sh / 2), (sw, fy - by, sh), MATS["stagewood"])
    # board-and-batten skirt on the room face: narrow vertical battens and a top nosing
    for i in range(19):
        mb.box((-3.6 + 0.4 * i, fy + 0.0175, 0.26), (0.06, 0.035, 0.42), MATS["stagewood"])
    mb.box((0, fy + 0.025, sh - 0.04), (sw, 0.05, 0.08), MATS["stagewood"])
    # two flanking stair flights, 1.39 wide inset 0.50 from the stage ends
    for sx in (-1, 1):
        cx = sx * 2.505
        mb.box((cx, fy + 0.3, 0.1833 / 2), (1.39, 0.6, 0.1833), MATS["stagewood"])
        mb.box((cx, fy + 0.15, 0.3667 / 2), (1.39, 0.3, 0.3667), MATS["stagewood"])
    mb.finish()

    # curtains: pleated back curtain, swagged pelmet with pale fringe, and
    # gathered side legs tied back at the front corners with gold cord/tassel
    mb = MB("shell_curtains")
    for x in [i * 0.24 - 3.48 for i in range(30)]:
        mb.box((x, -13.68 + (0.025 if int((x + 4) / 0.24) % 2 else -0.025), 1.925), (0.2, 0.05, 2.75), MATS["velvet"])
    # gathered heading strip under the rail (no swagged pelmet)
    mb.box((0, -13.66, 3.22), (7.15, 0.1, 0.16), MATS["velvet_dark"])
    # curtain rail spanning the stage opening, bracketed back to the gable
    mb.beam((-3.56, -13.78, 3.42), (3.56, -13.78, 3.42), 0.06, 0.06, MATS["iron"])
    for sx in (-1, 1):
        mb.beam((sx * 3.5, -13.78, 3.42), (sx * 3.5, -13.95, 3.42), 0.06, 0.06, MATS["iron"])
    # scalloped valance trim under the heading and a slim lower rod
    for i in range(15):
        x = -3.36 + i * 0.48
        mb.cyl((x, -13.70, 3.10), 0.20, 0.08, MATS["canvas"], segs=8, r2=0.04)
        mb.cyl((x, -13.70, 3.045), 0.035, 0.03, MATS["rope"], segs=6)
    mb.beam((-3.50, -13.58, 3.13), (3.50, -13.58, 3.13), 0.04, 0.04, MATS["iron"])
    # iron rings over the rail and standards with brass finials at the opening
    for i in range(17):
        mb.torus((-3.36 + i * 0.42, -13.78, 3.42), 0.075, 0.014, MATS["iron"], axis='x', segs=10, sides=4)
    for sx in (-1, 1):
        mb.cyl((sx * 3.56, -13.78, 1.985), 0.035, 2.87, MATS["iron"], segs=8)
        mb.sphere((sx * 3.56, -13.78, 3.50), 0.06, MATS["brass"], segs=10, rings=6)
        mb.box((sx * 3.56, -13.78, 0.57), (0.16, 0.16, 0.04), MATS["iron"])
    # pull cord hanging from the rail with a brass tassel
    mb.cyl((3.40, -13.70, 2.22), 0.02, 2.40, MATS["rope"], segs=6)
    mb.cyl((3.40, -13.70, 0.96), 0.055, 0.14, MATS["brass"], segs=8, r2=0.025)
    for sx in (-1, 1):
        # gathered leg: wide at the rail, drawn in to the tie-back knot, then
        # flaring and sweeping outward to the flank at the stage deck
        mb.cyl((sx * 3.25, -10.1, 2.44), 0.19, 1.62, MATS["velvet"], segs=10, r2=0.34)
        mb.cyl((sx * 3.36, -10.1, 1.0875), 0.31, 1.075, MATS["velvet"], segs=10, r2=0.19)
        # 5 fluted folds per side: fan from the rail to the knot, then hook and sweep to the flank
        for a in (-0.95, -0.48, 0.0, 0.48, 0.95):
            top = (sx * (3.25 + 0.32 * sin(a)), -10.1 + 0.24 * cos(a), 3.20)
            knot = (sx * (3.25 + 0.05 * sin(a)), -9.87 + 0.03 * cos(a), 1.48)
            mid = (sx * (3.36 + 0.30 * sin(a)), -10.1 + 0.26 * cos(a), 1.10)
            bot = (sx * (3.40 + 0.34 * sin(a)), -10.1 + 0.28 * cos(a), 0.56)
            mb.cyl_between(top, knot, 0.060, MATS["velvet"], segs=6)
            mb.cyl_between(knot, mid, 0.060, MATS["velvet"], segs=6)
            mb.cyl_between(mid, bot, 0.065, MATS["velvet"], segs=6)
        # taut gold cord from the flank anchorage down to the tie-back knot
        mb.beam((sx * 3.46, -9.80, 2.02), (sx * 3.25, -9.80, 1.45), 0.030, 0.030, MATS["rope"])
        mb.sphere((sx * 3.25, -9.80, 1.45), 0.055, MATS["rope"], segs=8, rings=5)
        # gold tassel hanging immediately below the knot, bottom z 0.95
        mb.cyl((sx * 3.25, -9.76, 1.38), 0.035, 0.12, MATS["rope"], segs=6)
        mb.cyl((sx * 3.25, -9.76, 1.29), 0.050, 0.06, MATS["brass"], segs=8)
        mb.cyl((sx * 3.25, -9.76, 1.105), 0.038, 0.31, MATS["rope"], segs=8, r2=0.060)
    mb.finish()

    # loading doors: closed dark oak leaves with notices, kick rails, latch plates and
    # a radial brick arch ring
    mb = MB("shell_doors")
    for sx in (-1, 1):
        cx = sx * 1.4
        raw = hl - 0.03
        mb.box((cx, raw, 1.15), (2.2, 0.1, 2.3), MATS["doorwood"])
        mb.cyl((cx, raw, 2.3), 1.1, 0.1, MATS["doorwood"], axis='y', segs=16)
        for i in range(1, 8):
            x = cx - 1.1 + i * 2.2 / 8.0
            mb.box((x, raw - 0.052, 1.15), (0.035 if i == 4 else 0.01, 0.012, 2.3), MATS["black"])
        mb.box((cx, raw - 0.045, 0.15), (2.2, 0.03, 0.30), MATS["timber"])
        for lx in (-0.55, 0.55):
            mb.box((cx + lx, raw - 0.08, 0.37), (1.06, 0.06, 0.10), MATS["wood_pale"])
        mb.box((cx, raw - 0.070, 1.32), (0.07, 0.04, 1.96), MATS["iron"])
        for lx in (-0.30, 0.30):
            mb.box((cx + lx, raw - 0.0625, 0.21), (0.13, 0.025, 0.10), MATS["iron"])
        nvb = 17
        for i in range(nvb):
            phi = (i + 0.5) * pi / nvb
            bx = cx + 1.25 * cos(phi); bz = 2.3 + 1.25 * sin(phi)
            mb.box((bx, hl - 0.02, bz), (0.30, 0.08, 0.20), MATS["brick_arch"], rot=(0, -phi, 0))
        notices = {1: [(0.72, 1.70, 0.20, 0.28), (0.40, 1.30, 0.12, 0.18),
                       (-0.78, 1.42, 0.16, 0.22), (-0.30, 1.55, 0.22, 0.30), (-0.55, 1.02, 0.12, 0.16)],
                   -1: [(0.55, 1.62, 0.20, 0.28),
                        (-0.20, 1.28, 0.12, 0.18), (-0.65, 1.50, 0.16, 0.22), (0.35, 1.10, 0.12, 0.16)]}
        for (dx, nz, nw, nh) in notices[sx]:
            mb.box((cx + dx, raw - 0.059, nz), (nw, 0.018, nh), MATS["paper"])
    mb.finish()

def build_human(pos, yaw=0):
    mb = MB("human_scale_figure")
    m = MATS["mannequin"]
    mb.cyl((-0.1, 0, 0.44), 0.075, 0.88, m); mb.cyl((0.1, 0, 0.44), 0.075, 0.88, m)
    mb.box((0, 0, 1.18), (0.42, 0.24, 0.62), m)
    mb.cyl((-0.26, 0, 1.18), 0.055, 0.62, m); mb.cyl((0.26, 0, 1.18), 0.055, 0.62, m)
    mb.sphere((0, 0, 1.66), 0.115, m, segs=10, rings=6)
    mb.finish(pos, yaw)

# ---------- item builders ----------
ALLOWED_IDS = {
    'arch_lantern',
    'armchair',
    'backdrops_bundle',
    'boards_right',
    'planks_right',
    'canvas_panel_right',
    'box_on_stand',
    'trestle_right',
    'floor_strap_pile',
    'open_flat_case',
    'beam_rope_left',
    'beam_rope_right',
    'bench_jug_left',
    'bench_open_box_left',
    'bench_tools_left',
    'bench_tools_right',
    'birdcage_hanging_left_entrance',
    'birdcage_hanging_left_mid',
    'birdcage_hanging_right',
    'owl_hanging_right',
    'birdcage_resting',
    'birdcage_resting_right',
    'bay_stack_boxes',
    'bay_stack_chest',
    'bay_stack_trunk',
    'cabinet_clock',
    'can_oil_prop',
    'candlestick_a',
    'candlestick_b',
    'candlestick_c',
    'cape_rack',
    'case_red_left',
    'chains_floor_left',
    'chains_floor_right',
    'chains_left',
    'chains_left_b',
    'chains_left_b_figure8',
    'chains_left_b_manacles',
    'chains_left_manacles_p01',
    'chains_left_manacles_p02',
    'chains_right_b',
    'chains_right_b_manacles',
    'chair_left',
    'chair_left_2',
    'crate_left_1',
    'crate_left_2',
    'crate_left_3',
    'crate_left_4',
    'crate_right_1',
    'crate_right_2',
    'crate_rope_left',
    'crate_stage_left',
    'crate_under_prop',
    'curved_board_left',
    'crystal_ball',
    'diamond_box',
    'diamond_side_panel',
    'door_lantern_left',
    'door_lantern_right',
    'drawer_cabinet_left',
    'easel_left',
    'entrance_chest_contents_p01',
    'entrance_chest_contents_p02',
    'entrance_chest_contents_p03',
    'entrance_chest_table',
    'entrance_chest_table_chest',
    'entrance_chest_table_trunk',
    'flight_case_right',
    'fortune_table',
    'frames_left',
    'canvas_stretcher_left',
    'boards_wall_left',
    'frames_left_b',
    'frames_right',
    'frames_right_b',
    'hanging_lantern_aisle_a',
    'hanging_lantern_aisle_b',
    'hanging_lantern_entrance',
    'hanging_lantern_stage',
    'hanging_lantern_work',
    'hook_rail_chains_left_a_pieces_p01',
    'hook_rail_chains_left_a_pieces_p02',
    'hook_rail_chains_left_a_pieces_p03',
    'hook_rail_chains_left_a_pieces_p04',
    'hook_rail_chains_left_a_pieces_p05',
    'hook_rail_chains_left_a_pieces_p06',
    'hook_rail_chains_left_b_pieces_p01',
    'hook_rail_chains_left_b_pieces_p02',
    'hook_rail_chains_left_b_pieces_p03',
    'hook_rail_chains_left_b_pieces_p04',
    'hook_rail_chains_left_b_pieces_p05',
    'hook_rail_chains_left_b_pieces_p06',
    'hook_rail_chains_right_b_pieces_p01',
    'hook_rail_chains_right_b_pieces_p02',
    'hook_rail_chains_right_b_pieces_p03',
    'hook_rail_chains_right_b_pieces_p04',
    'hook_rail_chains_right_b_pieces_p05',
    'hook_rail_chains_right_b_pieces_p06',
    'hooks_wall_left',
    'hooks_wall_left_b',
    'hooks_wall_left_b_figure8',
    'hooks_wall_left_b_horseshoe',
    'hooks_wall_left_manacles',
    'hooks_wall_right',
    'hoop_right',
    'human_scale_figure',
    'ladder_left',
    'ladder_stage_left',
    'ladder_right',
    'ladder_right_b',
    'ladder_short_left',
    'levitation_box',
    'pier_lantern',
    'pier_lantern_left_stage',
    'pier_lantern_right',
    'pier_lantern_right_stage',
    'plank_left',
    'post_chain_ring_right',
    'post_ladle_left',
    'post_rope',
    'post_rope_left',
    'post_rope_left_stage',
    'post_rope_right_b',
    'prop_table',
    'prop_table_boxes_p01',
    'prop_table_boxes_p02',
    'prop_table_frame',
    'pulley_right',
    'rolled_poles_left',
    'rope_coil_left',
    'rope_coil_right',
    'rope_floor_left',
    'rope_floor_right',
    'side_table',
    'side_table_ladder',
    'side_table_panel',
    'side_table_board',
    'side_table_book',
    'slatted_container_right',
    'stage_spotlight_left',
    'stage_spotlight_right',
    'stave_bin_prop',
    'stool_right_a',
    'stool_right_b',
    'suitcase_a',
    'suitcase_upright',
    'suitcase_b',
    'table_beads',
    'table_lantern',
    'tall_chest_left',
    'tarot_cards',
    'trunk_a',
    'trunk_b',
    'trunk_brown_left',
    'trunk_c',
    'trunk_d',
    'trunk_e',
    'trunk_f',
    'trunk_g',
    'trunk_h',
    'trunk_i',
    'trunk_under_prop',
    'truss_joint_straps_p01',
    'truss_joint_straps_p02',
    'truss_joint_straps_p03',
    'truss_joint_straps_p04',
    'truss_joint_straps_p05',
    'truss_joint_straps_p06',
    'truss_joint_straps_p07',
    'truss_joint_straps_p08',
    'truss_joint_straps_p09',
    'truss_joint_straps_p10',
    'truss_joint_straps_p11',
    'truss_joint_straps_p12',
    'truss_joint_straps_p13',
    'truss_joint_straps_p14',
    'truss_joint_straps_p15',
    'truss_joint_straps_p16',
    'truss_joint_straps_p17',
    'truss_joint_straps_p18',
    'truss_joint_straps_p19',
    'truss_joint_straps_p20',
    'truss_joint_straps_p21',
    'truss_joint_straps_p22',
    'truss_joint_straps_p23',
    'truss_joint_straps_p24',
    'truss_joint_straps_p25',
    'truss_joint_straps_p26',
    'truss_joint_straps_p27',
    'truss_joint_straps_p28',
    'truss_joint_straps_p29',
    'truss_joint_straps_p30',
    'truss_joint_straps_p31',
    'truss_joint_straps_p32',
    'truss_joint_straps_p33',
    'truss_joint_straps_p34',
    'truss_joint_straps_p35',
    'truss_joint_straps_p36',
    'truss_joint_straps_p37',
    'truss_joint_straps_p38',
    'truss_joint_straps_p39',
    'truss_joint_straps_p40',
    'truss_joint_straps_p41',
    'truss_joint_straps_p42',
    'truss_joint_straps_p43',
    'truss_joint_straps_p44',
    'truss_joint_straps_p45',
    'truss_joint_straps_p46',
    'truss_joint_straps_p47',
    'truss_joint_straps_p48',
    'truss_joint_straps_p49',
    'truss_joint_straps_p50',
    'truss_joint_straps_p51',
    'truss_joint_straps_p52',
    'truss_joint_straps_p53',
    'truss_joint_straps_p54',
    'truss_joint_straps_p55',
    'truss_joint_straps_p56',
    'truss_joint_straps_p57',
    'truss_joint_straps_p58',
    'truss_joint_straps_p59',
    'truss_joint_straps_p60',
    'truss_joint_straps_p61',
    'truss_joint_straps_p62',
    'tub_left',
    'tub_right',
    'crate_under_side_table',
    'vanishing_cabinet',
    'vanishing_cabinet_curios_p01',
    'vanishing_cabinet_curios_p02',
    'vanishing_cabinet_curios_p03',
    'vanishing_cabinet_curios_p04',
    'vanishing_cabinet_curios_p05',
    'vanishing_cabinet_curios_p06',
    'vanishing_cabinet_curios_p07',
    'vanishing_cabinet_curios_p08',
    'vanishing_cabinet_curios_p09',
    'vanishing_cabinet_curios_p10',
    'vanishing_cabinet_curios_p11',
    'vanishing_cabinet_curios_p12',
    'vanishing_cabinet_curios_p13',
    'vanishing_cabinet_curios_p14',
    'vanishing_cabinet_curios_p15',
    'vanishing_cabinet_curios_p16',
    'vanishing_cabinet_curios_p17',
    'vanishing_cabinet_curios_p18',
    'vanishing_cabinet_curios_p19',
    'vanishing_cabinet_curios_p20',
    'wall_shelf_left_a',
    'wall_shelf_left_a_contents_p01',
    'wall_shelf_left_a_contents_p02',
    'wall_shelf_left_a_contents_p03',
    'wall_shelf_left_a_contents_p04',
    'wall_shelf_left_a_contents_p05',
    'wall_shelf_left_a_contents_p06',
    'wall_shelf_left_a_contents_p07',
    'wall_shelf_left_a_contents_p08',
    'wall_shelf_left_a_contents_p09',
    'wall_shelf_left_a_contents_p10',
    'wall_shelf_left_a_contents_p11',
    'wall_shelf_left_a_contents_p12',
    'wall_shelf_left_b',
    'wall_shelf_left_b_contents_p01',
    'wall_shelf_left_b_contents_p02',
    'wall_shelf_left_b_contents_p03',
    'wall_shelf_left_b_contents_p04',
    'wall_shelf_left_b_contents_p05',
    'wall_shelf_left_b_contents_p06',
    'wall_shelf_left_b_contents_p07',
    'wall_shelf_left_b_contents_p08',
    'wall_shelf_left_b_contents_p09',
    'wall_shelf_left_b_contents_p10',
    'wall_shelf_left_b_contents_p11',
    'wall_shelf_left_b_contents_p12',
    'wall_shelf_right_a',
    'wall_shelf_right_a_contents_p01',
    'wall_shelf_right_a_contents_p02',
    'wall_shelf_right_a_contents_p03',
    'wall_shelf_right_a_contents_p04',
    'wall_shelf_right_a_contents_p05',
    'wall_shelf_right_a_contents_p06',
    'wall_shelf_right_a_contents_p07',
    'wall_shelf_right_a_contents_p08',
    'wall_shelf_right_b',
    'wall_shelf_right_b_contents_p01',
    'wall_shelf_right_b_contents_p02',
    'wall_shelf_right_b_contents_p03',
    'wall_shelf_right_b_contents_p04',
    'wall_shelf_right_b_contents_p05',
    'wall_shelf_right_b_contents_p06',
    'wall_shelf_right_b_contents_p07',
    'wall_shelf_right_b_contents_p08',
    'workbench_kettle_left',
    'workbench_kettle_right',
    'workbench_lamp',
    'workbench_left',
    'workbench_left_lower_contents_p01',
    'workbench_left_lower_contents_p02',
    'workbench_left_lower_contents_p03',
    'workbench_left_lower_contents_p04',
    'workbench_left_lower_contents_p05',
    'workbench_left_top_clutter_p01',
    'workbench_left_top_clutter_p02',
    'workbench_left_top_clutter_p03',
    'workbench_left_top_clutter_p04',
    'workbench_left_top_clutter_p05',
    'workbench_left_top_clutter_p06',
    'workbench_left_top_clutter_p07',
    'workbench_left_top_clutter_p08',
    'workbench_left_top_clutter_p09',
    'workbench_left_top_clutter_p10',
    'workbench_right',
    'workbench_right_lower_contents_p01',
    'workbench_right_lower_contents_p02',
    'workbench_right_lower_contents_p03',
    'workbench_right_lower_contents_p04',
    'workbench_right_lower_contents_p05',
    'workbench_right_lower_contents_p06',
    'workbench_right_lower_contents_p07',
    'workbench_right_lower_contents_p08',
    'workbench_right_top_clutter_p01',
    'workbench_right_top_clutter_p02',
    'workbench_right_top_clutter_p03',
    'workbench_right_top_clutter_p04',
    'workbench_right_top_clutter_p05',
    'workbench_right_top_clutter_p06',
    'workbench_right_top_clutter_p07',
    'workbench_right_top_clutter_p08',
    'workbench_right_top_clutter_p09',
    'workbench_right_top_clutter_p10',
    'workbench_right_top_clutter_p11',
    'workbench_right_top_clutter_p12',
    'workbench_right_top_clutter_p13',
    'workbench_right_top_clutter_p14',
    'workbench_right_top_clutter_p15',
    'workbench_right_top_clutter_p16',
    'horn_right',
}

BUILT_IDS = set()


def build_cage(mb, M, base_z):
    """Brass wire birdcage: solid base band and rings, dense fine bars, rounded ribbed dome, door latch, feeder."""
    brass = M["brass"]
    mb.cyl((0, 0, base_z + 0.01), 0.205, 0.02, brass, segs=18)
    mb.cyl((0, 0, base_z + 0.04), 0.20, 0.06, brass, segs=18)
    mb.torus((0, 0, base_z + 0.022), 0.193, 0.006, brass, axis='z', segs=24, sides=4)
    mb.torus((0, 0, base_z + 0.076), 0.194, 0.006, brass, axis='z', segs=24, sides=4)
    for k in range(4):
        a = pi / 4 + pi / 2 * k
        mb.box((0.175 * cos(a), 0.175 * sin(a), base_z + 0.003), (0.04, 0.04, 0.012), brass)
    nb = 32
    bar_w = 0.0045
    for i in range(nb):
        a = 2 * pi * i / nb
        mb.beam((0.19 * cos(a), 0.19 * sin(a), base_z + 0.07), (0.19 * cos(a), 0.19 * sin(a), base_z + 0.44), bar_w, bar_w, brass)
    for zz, wr in ((0.25, 0.005), (0.36, 0.005), (0.44, 0.008)):
        mb.torus((0, 0, base_z + zz), 0.191, wr, brass, axis='z', segs=24, sides=4)
    dome = []
    for j in range(6):
        t_ang = (pi / 2 * 0.78) * j / 5.0
        dome.append((0.19 * cos(t_ang), 0.44 + 0.158 * sin(t_ang)))
    dome[-1] = (0.040, 0.592)
    for i in range(nb):
        a = 2 * pi * i / nb
        for (r1, z1), (r2, z2) in zip(dome[:-1], dome[1:]):
            mb.beam((r1 * cos(a), r1 * sin(a), base_z + z1), (r2 * cos(a), r2 * sin(a), base_z + z2), bar_w, bar_w, brass)
    mb.torus((0, 0, base_z + 0.585), 0.050, 0.006, brass, axis='z', segs=16, sides=4)
    mb.cyl((0, 0, base_z + 0.592), 0.04, 0.025, brass, segs=12, r2=0.02)
    mb.sphere((0, 0, base_z + 0.608), 0.016, brass, segs=8, rings=5)
    mb.torus((0, 0, base_z + 0.612), 0.024, 0.005, brass, axis='y', segs=12, sides=4)
    # curved brass swing/perch wire suspended across the interior: two hanger wires and a U-shaped seat wire
    for sx_sw in (-1, 1):
        mb.beam((sx_sw * 0.10, 0.0, base_z + 0.44), (sx_sw * 0.10, 0.0, base_z + 0.27), 0.005, 0.005, brass)
    mb.arc_torus((0.0, 0.0, base_z + 0.27), 0.10, 0.004, brass, pi, 2 * pi, axis='y', segs=12, sides=4)
    dx = -0.194
    for zz in (0.11, 0.27):
        mb.box((dx, 0.0, base_z + zz), (0.008, 0.085, 0.007), brass)
    for yy in (-0.042, 0.042):
        mb.box((dx, yy, base_z + 0.19), (0.008, 0.007, 0.16), brass)
    mb.box((dx - 0.006, -0.055, base_z + 0.18), (0.015, 0.03, 0.035), brass)
    for yy in (0.085, 0.135):
        mb.box((dx, yy, base_z + 0.10), (0.008, 0.006, 0.07), brass)
    mb.box((dx, 0.11, base_z + 0.132), (0.008, 0.056, 0.006), brass)
    mb.box((dx, 0.11, base_z + 0.068), (0.008, 0.056, 0.006), brass)


def build_item(it):
    name = it["id"]; pos = it["pos"]; yaw = it.get("yaw", 0)
    BUILT_IDS.add(name)
    mb = MB(name)
    M = MATS
    if name.startswith("vanishing_cabinet_curios_"):
        idx = name[-3:]
        sx, sy, sz = it["size"]
        if idx == "p01":
            # compact brass urn/candelabra: base, stem, cup and prong crown, scaled to fit the shelf clear height
            k = sz / 0.357
            z0 = -sz / 2
            mb.cyl((0, 0, z0 + 0.015 * k), 0.075 * k, 0.03 * k, M["brass"], segs=12)
            mb.sphere((0, 0, z0 + 0.07 * k), 0.035 * k, M["brass"], segs=10, rings=5)
            mb.cyl((0, 0, z0 + 0.105 * k), 0.028 * k, 0.15 * k, M["brass"], segs=10)
            mb.cyl((0, 0, z0 + 0.20 * k), 0.06 * k, 0.07 * k, M["brass"], segs=12, r2=0.075 * k)
            for a in range(4):
                ang = pi / 2 * a
                mb.beam((0.04 * k * cos(ang), 0.04 * k * sin(ang), z0 + 0.245 * k), (0.065 * k * cos(ang), 0.065 * k * sin(ang), z0 + 0.34 * k), 0.012 * k, 0.012 * k, M["brass"])
            mb.sphere((0, 0, z0 + 0.335 * k), 0.022 * k, M["brass"], segs=8, rings=5)
        elif idx == "p02":
            # dark glass bottle/vase with narrow neck
            mb.cyl((0, 0, -sz / 2 + 0.07), 0.055, 0.14, M["trunk_dark"], segs=12, r2=0.04)
            mb.cyl((0, 0, -sz / 2 + 0.17), 0.022, 0.09, M["trunk_dark"], segs=10)
            mb.cyl((0, 0, -sz / 2 + 0.22), 0.03, 0.025, M["trunk_dark"], segs=10)
        elif idx == "p03":
            # rapier lying diagonally flat on the top shelf board: steel blade, leather grip, brass guard and pommel
            d = Vector((0.10, 0.59, 0.0)).normalized()
            tip = Vector((-0.035, -0.30, 0.0105))
            hilt = tip + d * 0.60
            grip_end = hilt + d * 0.085
            mb.cyl_between(tuple(tip), tuple(hilt), 0.010, M["steel"], segs=6)
            mb.cyl_between(tuple(hilt), tuple(grip_end), 0.014, M["leather"], segs=8)
            perp = Vector((-d.y, d.x, 0.0))
            gc = hilt + d * 0.015 + Vector((0, 0, 0.004))
            mb.beam(tuple(gc - perp * 0.075), tuple(gc + perp * 0.075), 0.028, 0.020, M["brass"])
            pom = grip_end + d * 0.015
            mb.sphere((pom.x, pom.y, pom.z), 0.022, M["brass"], segs=8, rings=5)
        elif idx == "p04":
            # dark round hat/bowl with flat brim and rounded crown
            mb.cyl((0, 0, -sz / 2 + 0.025), 0.13, 0.05, M["trunk_dark"], segs=16)
            mb.cyl((0, 0, -sz / 2 + 0.075), 0.095, 0.05, M["trunk_dark"], segs=16, r2=0.085)
        elif idx == "p05":
            # brass goblet with stem and flared bowl
            mb.cyl((0, 0, -sz / 2 + 0.015), 0.045, 0.03, M["brass"], segs=10)
            mb.cyl((0, 0, -sz / 2 + 0.08), 0.015, 0.10, M["brass"], segs=8)
            mb.cyl((0, 0, -sz / 2 + 0.17), 0.04, 0.08, M["brass"], segs=12, r2=0.055)
        elif idx == "p06":
            # round brass basin/bowl with rolled rim
            mb.cyl((0, 0, -sz / 2 + 0.06), 0.10, 0.11, M["brass"], segs=16, r2=0.14)
            mb.torus((0, 0, -sz / 2 + 0.115), 0.135, 0.012, M["brass"], axis='z', segs=16, sides=4)
        elif idx == "p07":
            # stacked dark books/boxes
            mb.box((0, 0, -sz / 2 + 0.04), (0.20, 0.26, 0.08), M["trunk_dark"])
            mb.box((0.01, 0.01, -sz / 2 + 0.11), (0.17, 0.22, 0.06), M["leather"])
            mb.box((-0.01, 0, -sz / 2 + 0.15), (0.14, 0.18, 0.03), M["trunk_dark"])
        elif idx == "p08":
            # printed cards/papers stack
            mb.box((0, 0, -sz / 2 + 0.02), (0.16, 0.22, 0.04), M["paper"])
            mb.box((0.01, 0.0, -sz / 2 + 0.055), (0.13, 0.18, 0.03), M["paper"], rot=(0, 0, 0.12))
            mb.box((-0.01, 0, -sz / 2 + 0.085), (0.10, 0.14, 0.02), M["trunk_red"])
        elif idx == "p09":
            # small brass hand bell with loop handle
            mb.cyl((0, 0, -0.035), 0.03, 0.05, M["brass"], segs=12, r2=0.02)
            mb.cyl((0, 0, -0.003), 0.021, 0.014, M["brass"], segs=12)
            mb.cyl((0, 0, 0.019), 0.006, 0.03, M["brass"], segs=8)
            mb.torus((0, 0, 0.04), 0.014, 0.006, M["brass"], axis='x', segs=12, sides=4)
        elif idx == "p10":
            # small dark lacquer box with two brass bands
            mb.box((0, 0, 0), (0.094, 0.074, 0.08), M["trunk_dark"])
            mb.box((0, 0, 0.028), (0.10, 0.08, 0.01), M["brass"])
            mb.box((0, 0, -0.028), (0.10, 0.08, 0.01), M["brass"])
        elif idx == "p11":
            # small pewter ink bottle with brass collar and stopper
            mb.cyl((0, 0, -0.05), 0.035, 0.02, M["tin"], segs=12)
            mb.cyl((0, 0, -0.01), 0.028, 0.06, M["tin"], segs=12, r2=0.024)
            mb.torus((0, 0, 0.018), 0.022, 0.004, M["brass"], axis='z', segs=12, sides=4)
            mb.cyl((0, 0, 0.035), 0.012, 0.03, M["tin"], segs=10)
            mb.sphere((0, 0, 0.05), 0.01, M["brass"], segs=8, rings=4)
        elif idx == "p12":
            # small wooden trinket box with lid seam and brass clasp on the room face
            mb.box((0, 0, -0.01), (0.106, 0.096, 0.08), M["wood_furn"])
            mb.box((0, 0, 0.035), (0.11, 0.10, 0.03), M["wood_furn"])
            mb.box((-0.053, 0, -0.005), (0.004, 0.03, 0.025), M["brass"])
        elif idx == "p13":
            # miniature brass oil lamp with glass chimney
            mb.cyl((0, 0, -0.075), 0.04, 0.02, M["brass"], segs=14)
            mb.cyl((0, 0, -0.04), 0.03, 0.05, M["brass"], segs=14)
            mb.cyl((0, 0, -0.005), 0.02, 0.02, M["brass"], segs=12)
            mb.cyl((0, 0, 0.035), 0.02, 0.06, M["glass"], segs=12)
            mb.cyl((0, 0, 0.075), 0.024, 0.02, M["brass"], segs=12)
        elif idx == "p14":
            # stack of three small books
            mb.box((0, 0, -0.02), (0.12, 0.10, 0.03), M["trunk_red"])
            mb.box((0, 0, 0.005), (0.11, 0.09, 0.03), M["leather"])
            mb.box((0, 0, 0.0275), (0.095, 0.075, 0.015), M["paper"])
        elif idx == "p15":
            # small cut-glass scent bottle with brass collar and stopper
            mb.cyl((0, 0, -0.015), 0.03, 0.07, M["crystal"], segs=12)
            mb.torus((0, 0, 0.018), 0.016, 0.004, M["brass"], axis='z', segs=12, sides=4)
            mb.cyl((0, 0, 0.032), 0.014, 0.03, M["crystal"], segs=10)
            mb.sphere((0, 0, 0.04), 0.01, M["brass"], segs=8, rings=4)
        elif idx == "p16":
            # small bronze statuette on a square plinth
            mb.box((0, 0, -0.055), (0.06, 0.06, 0.02), M["bronze"])
            mb.cyl((0, 0, -0.005), 0.018, 0.08, M["bronze"], segs=10, r2=0.014)
            mb.sphere((0, 0, 0.045), 0.02, M["bronze"], segs=8, rings=4)
        elif idx == "p17":
            # small dark glass bottle with brass cap
            mb.cyl((0, 0, -0.005), 0.03, 0.13, M["trunk_dark"], segs=12, r2=0.022)
            mb.cyl((0, 0, 0.055), 0.018, 0.03, M["brass"], segs=10)
        elif idx == "p18":
            # small painted wooden box with brass clasp on the room face
            mb.box((0, 0, -0.005), (0.094, 0.094, 0.07), M["trunk_red"])
            mb.box((0, 0, 0.03), (0.10, 0.10, 0.02), M["trunk_red"])
            mb.box((-0.048, 0, 0.005), (0.004, 0.04, 0.03), M["brass"])
        elif idx == "p19":
            # small brass cup/measure with rolled rim
            mb.cyl((0, 0, -0.03), 0.028, 0.06, M["brass"], segs=14, r2=0.032)
            mb.cyl((0, 0, 0.03), 0.032, 0.06, M["brass"], segs=14, r2=0.035)
            mb.torus((0, 0, 0.048), 0.032, 0.003, M["brass"], axis='z', segs=14, sides=4)
        elif idx == "p20":
            # two stacked small books
            mb.box((0, 0, -0.02), (0.12, 0.08, 0.03), M["leather"])
            mb.box((0.004, 0, 0.005), (0.11, 0.075, 0.03), M["paper"])
            mb.box((0.004, 0, 0.0275), (0.095, 0.065, 0.015), M["trunk_red"])
        else:
            raise RuntimeError(f"no cabinet curio branch for {name}")
        mb.finish(pos, yaw)
        return
    if name in ("chains_left_manacles_p01", "chains_left_manacles_p02", "chains_left_b_manacles",
                "chains_right_b_manacles", "hooks_wall_left_manacles"):
        py = -0.06 if name.startswith("chains_right_b") else 0.06
        if name == "hooks_wall_left_manacles":
            for dmx in (-0.035, 0.035):
                mb.torus((dmx, py, 0), 0.036, 0.011, M["iron"], axis='y', segs=12, sides=4)
        else:
            for dmx in (-0.045, 0.045):
                mb.torus((dmx, py, 0), 0.042, 0.012, M["iron"], axis='y', segs=12, sides=4)
            mb.box((0, py, -0.05), (0.09, 0.02, 0.02), M["iron"])
        mb.finish(pos, yaw)
        return
    if name in ("chains_left_b_figure8", "hooks_wall_left_b_figure8"):
        py = 0.06
        for dz in (-0.036, 0.036):
            mb.torus((0, py, dz), 0.036, 0.011, M["iron"], axis='y', segs=12, sides=4)
        mb.finish(pos, yaw)
        return
    if name == "hooks_wall_left_b_horseshoe":
        mb.arc_torus((0, 0.06, 0), 0.060, 0.016, M["iron"], radians(125), radians(415), axis='y', segs=12, sides=5)
        mb.box((0, 0.06, -0.062), (0.05, 0.02, 0.025), M["iron"])
        mb.finish(pos, yaw)
        return
    if it.get("piece"):
        shape = it.get("shape", "box")
        sx, sy, sz = it.get("build_size", it["size"]); mat = M[it["material"]]
        if name.startswith("wall_shelf_left_b_contents_p"):
            idx = int(name[-2:]) - 1
            kinds = ["chest", "labelbox", "docbox", "trunk_r", "twine", "satchel",
                     "darktrunk", "emboss", "trunk2", "cabinet", "case", "panel"]
            kind = kinds[idx]
            fx = -sx * 0.5
            mb.box((0, 0, 0), (sx, sy, sz), mat)
            if kind in ("chest", "trunk_r", "darktrunk", "emboss", "trunk2", "case"):
                mb.box((0, 0, sz * 0.18), (sx * 1.01, sy * 1.01, 0.012), M["wood_furn"] if mat.name != "wood_furn" else M["brass"])
                for ey in (-sy * 0.28, sy * 0.28):
                    mb.box((fx - 0.008, ey, sz * 0.18), (0.02, 0.045, 0.055), M["brass"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx + 0.02, ey * sy * 0.46, ez * sz * 0.45), (0.03, 0.04, 0.045), M["brass"])
            if kind == "chest":
                mb.box((0, 0, sz * 0.46), (sx * 0.99, sy * 0.99, 0.025), M["wood_furn"])
                for ey in (-sy * 0.25, sy * 0.25):
                    mb.box((fx - 0.006, ey, sz * 0.30), (0.018, 0.02, 0.025), M["brass"])
            elif kind == "labelbox":
                mb.box((fx - 0.008, 0, 0), (0.02, sy * 0.5, sz * 0.75), M["wood_furn"])
                mb.box((fx - 0.014, 0, 0), (0.012, sy * 0.30, sz * 0.16), M["brass"])
                for k in range(3):
                    mb.box((fx - 0.01, 0, sz * 0.30 - k * 0.045), (0.012, sy * 0.56, 0.012), M["wood_pale"])
            elif kind == "docbox":
                mb.box((fx - 0.008, 0, 0), (0.02, sy * 0.36, sz * 0.72), M["trunk_dark"])
                mb.box((0, 0, -sz * 0.44), (sx * 1.01, sy * 1.01, 0.02), M["wood_furn"])
            elif kind == "twine":
                mb.box((0, 0, sz * 0.16), (sx * 1.01, sy * 1.01, 0.016), M["wood_furn"])
                for ey in (-sy * 0.22, sy * 0.22):
                    mb.box((fx - 0.008, ey, sz * 0.16), (0.02, 0.045, 0.06), M["brass"])
                mb.beam((fx - 0.012, -sy * 0.08, sz * 0.16), (fx - 0.012, sy * 0.08, sz * 0.16), 0.022, 0.025, M["leather"])
                for ey in (-sy * 0.38, sy * 0.38):
                    mb.box((0, ey, 0), (sx * 1.02, 0.012, sz), M["rope"])
                mb.box((0, 0, 0), (sx * 1.02, sy * 1.02, 0.012), M["rope"])
            elif kind == "satchel":
                mb.box((fx + 0.02, 0, sz * 0.12), (0.02, sy * 0.85, sz * 0.55), M["leather"])
                mb.box((fx - 0.006, 0, sz * 0.05), (0.02, 0.04, 0.04), M["brass"])
            elif kind == "emboss":
                mb.torus((fx - 0.006, 0, -sz * 0.05), 0.045, 0.008, M["wood_furn"], axis='x', segs=12, sides=4)
            elif kind == "cabinet":
                for k in range(2):
                    zc = -sz * 0.22 + k * sz * 0.44
                    mb.box((fx - 0.008, 0, zc), (0.02, sy * 0.82, sz * 0.36), M["wood_pale"])
                    mb.sphere((fx - 0.025, 0, zc), 0.018, M["wood_furn"], segs=8, rings=5)
            elif kind == "panel":
                mb.box((fx - 0.006, 0, 0), (0.012, sy * 0.8, sz * 0.86), M["canvas_red"])
                for ey in (-sy * 0.42, sy * 0.42):
                    mb.box((fx, ey, 0), (sx * 1.06, 0.035, sz * 1.02), M["wood_furn"])
            mb.finish(pos, yaw)
            return
        if name.startswith("workbench_left_top_clutter_p"):
            idx = int(name[-2:])
            if idx in (5, 6, 8, 9, 10):
                sx, sy, sz = it.get("build_size", it["size"])
            if idx == 1:
                # red-brown wooden chest with lid seam, brass latch and edge strips
                mb.box((0, 0, -sz * 0.10), (sx * 0.96, sy * 0.96, sz * 0.80), mat)
                mb.box((0, 0, sz * 0.40), (sx, sy, sz * 0.20), mat)
                mb.box((0, 0, sz * 0.30), (sx * 1.005, sy * 1.005, 0.012), M["wood_furn"])
                mb.box((-sx * 0.5 - 0.010, 0, sz * 0.28), (0.020, 0.055, 0.070), M["brass"])
                mb.box((-sx * 0.5 - 0.018, 0, sz * 0.25), (0.012, 0.032, 0.040), M["brass"])
                for ey in (-sy * 0.42, sy * 0.42):
                    mb.box((0, ey, sz * 0.30), (sx * 1.01, 0.030, 0.020), M["brass"])
                mb.finish(pos, yaw)
                return
            if idx == 2:
                # wooden box with pale lid seam
                mb.box((0, 0, -sz * 0.06), (sx * 0.96, sy * 0.96, sz * 0.88), mat)
                mb.box((0, 0, sz * 0.42), (sx, sy, sz * 0.16), mat)
                mb.box((0, 0, sz * 0.34), (sx * 1.006, sy * 1.006, 0.012), M["wood_pale"])
                mb.finish(pos, yaw)
                return
            if idx == 3:
                # leather-covered box with lid seam and brass clasp on the room face (-x)
                sx, sy, sz = it.get("build_size", it["size"])
                mb.box((0, 0, -sz * 0.08), (sx * 0.97, sy * 0.97, sz * 0.84), mat)
                mb.box((0, 0, sz * 0.40), (sx * 1.005, sy * 1.005, sz * 0.20), mat)
                mb.box((0, 0, sz * 0.30), (sx * 1.01, sy * 1.01, 0.010), M["wood_furn"])
                mb.box((-sx * 0.5 - 0.008, 0, sz * 0.10), (0.020, 0.055, 0.060), M["brass"])
                mb.finish(pos, yaw)
                return
            if idx == 4:
                # shallow round dark metal pan with rolled rim and side handle
                mb.cyl((0, 0, -sz * 0.12), sx * 0.46, sz * 0.76, mat, segs=18)
                mb.torus((0, 0, sz * 0.30), sx * 0.48, 0.010, mat, axis='z', segs=18, sides=4)
                mb.beam((sx * 0.44, 0, sz * 0.16), (sx * 0.66, 0, sz * 0.16), 0.035, 0.018, mat)
                mb.finish(pos, yaw)
                return
            if idx == 5:
                # tall brass cup/measure with rolled lip and side handle
                mb.cyl((0, 0, -sz * 0.06), sx * 0.36, sz * 0.88, mat, segs=14, r2=sx * 0.40)
                mb.cyl((0, 0, sz * 0.415), sx * 0.44, sz * 0.09, mat, segs=14)
                mb.torus((0, 0, sz * 0.46), sx * 0.40, 0.004, mat, axis='z', segs=14, sides=4)
                mb.beam((sx * 0.22, 0, sz * 0.14), (sx * 0.45, 0, sz * 0.14), 0.005, 0.005, mat)
                mb.beam((sx * 0.45, 0, sz * 0.14), (sx * 0.45, 0, -sz * 0.34), 0.005, 0.005, mat)
                mb.beam((sx * 0.45, 0, -sz * 0.34), (sx * 0.22, 0, -sz * 0.34), 0.005, 0.005, mat)
                mb.finish(pos, yaw)
                return
            if idx == 6:
                # small dark metal cup with rolled lip and side handle
                mb.cyl((0, 0, -sz * 0.09), sx * 0.30, sz * 0.82, mat, segs=12, r2=sx * 0.40)
                mb.cyl((0, 0, sz * 0.35), sx * 0.46, sz * 0.12, mat, segs=12)
                mb.torus((0, 0, sz * 0.41), sx * 0.42, 0.003, mat, axis='z', segs=12, sides=4)
                mb.beam((sx * 0.28, 0, sz * 0.12), (sx * 0.46, 0, sz * 0.12), 0.004, 0.004, mat)
                mb.beam((sx * 0.46, 0, sz * 0.12), (sx * 0.46, 0, -sz * 0.24), 0.004, 0.004, mat)
                mb.beam((sx * 0.46, 0, -sz * 0.24), (sx * 0.28, 0, -sz * 0.24), 0.004, 0.004, mat)
                mb.finish(pos, yaw)
                return
            if idx == 7:
                # grey lidded jar with rim, lid and knob
                mb.cyl((0, 0, -sz * 0.10), sx * 0.47, sz * 0.78, mat, segs=14)
                mb.cyl((0, 0, sz * 0.36), sx * 0.50, sz * 0.14, mat, segs=14)
                mb.torus((0, 0, sz * 0.29), sx * 0.48, 0.008, mat, axis='z', segs=14, sides=4)
                mb.sphere((0, 0, sz * 0.46), sx * 0.12, mat, segs=8, rings=5)
                mb.finish(pos, yaw)
                return
            if idx == 8:
                # tall brass canister with flanged lip, cap ring and top knob
                mb.cyl((0, 0, -sz * 0.12), sx * 0.42, sz * 0.76, mat, segs=14)
                mb.cyl((0, 0, sz * 0.28), sx * 0.48, sz * 0.06, mat, segs=14)
                mb.torus((0, 0, sz * 0.31), sx * 0.40, 0.006, mat, axis='z', segs=14, sides=4)
                mb.cyl((0, 0, sz * 0.34), sx * 0.34, sz * 0.06, mat, segs=14)
                mb.sphere((0, 0, sz * 0.37 + 0.14 * sx), 0.14 * sx, mat, segs=8, rings=5)
                mb.finish(pos, yaw)
                return
            if idx == 9:
                # brass cup with flared lip, rolled rim and side loop handle
                mb.cyl((0, 0, -sz * 0.06), sx * 0.28, sz * 0.88, mat, segs=14, r2=sx * 0.36)
                mb.cyl((0, 0, sz * 0.42), sx * 0.40, sz * 0.16, mat, segs=14)
                mb.torus((0, 0, sz * 0.46), sx * 0.40, 0.004, mat, axis='z', segs=14, sides=4)
                mb.torus((sx * 0.372, 0, -sz * 0.03), 0.009, 0.0025, mat, axis='y', segs=12, sides=4)
                mb.finish(pos, yaw)
                return
            if idx == 10:
                # leather-wrapped cup/case with two pale bands
                mb.cyl((0, 0, -sz * 0.07), sx * 0.42, sz * 0.86, mat, segs=12)
                mb.torus((0, 0, -sz * 0.22), sx * 0.43, 0.0045, M["wood_pale"], axis='z', segs=12, sides=4)
                mb.torus((0, 0, sz * 0.14), sx * 0.43, 0.0045, M["wood_pale"], axis='z', segs=12, sides=4)
                mb.finish(pos, yaw)
                return
        if name.startswith("workbench_right_top_clutter_p"):
            idx = int(name[-2:])
            if idx in (5, 7, 9, 10, 11, 12, 13, 14, 15, 16):
                sx, sy, sz = it.get("build_size", it["size"])
            if idx == 1:
                # open-topped wooden box: floor, four walls and rim, open cavity, small brass latch
                t = 0.025
                mb.box((0, 0, -sz * 0.5 + 0.02), (sx, sy, 0.04), mat)
                for ey in (-1, 1):
                    mb.box((0, ey * (sy * 0.5 - t * 0.5), 0), (sx, t, sz), mat)
                for ex in (-1, 1):
                    mb.box((ex * (sx * 0.5 - t * 0.5), 0, 0), (t, sy - 2 * t, sz), mat)
                mb.box((0, 0, -sz * 0.5 + 0.03), (sx - 2 * t, sy - 2 * t, 0.02), M["wood_furn"])
                mb.box((sx * 0.5 - 0.008, 0, sz * 0.1), (0.014, 0.06, 0.05), M["brass"])
                mb.finish(pos, yaw)
                return
            if idx == 2:
                # dark box with a heavy iron chain draped across its room face (+x), over the top edge
                mb.box((0, 0, 0), (sx * 0.94, sy, sz), mat)
                mb.box((0, 0, 0), (sx * 0.95, sy * 1.01, 0.015), M["wood_furn"])
                for k in range(11):
                    t2 = k / 10.0
                    yy = -sy * 0.34 + t2 * sy * 0.68
                    zz = sz * 0.30 - sz * 0.55 * (sin(pi * t2) ** 1.4)
                    mb.torus((sx * 0.5 - 0.006, yy, zz), 0.028, 0.008, M["iron"], axis='x', segs=8, sides=4)
                mb.finish(pos, yaw)
                return
            if idx == 3:
                # square brown box with lid seam and brass clasp
                mb.box((0, 0, -sz * 0.10), (sx * 0.96, sy * 0.96, sz * 0.80), mat)
                mb.box((0, 0, sz * 0.40), (sx, sy, sz * 0.20), mat)
                mb.box((0, 0, sz * 0.30), (sx * 1.005, sy * 1.005, 0.010), M["wood_furn"])
                mb.box((sx * 0.5 - 0.010, 0, sz * 0.28), (0.016, 0.055, 0.060), M["brass"])
                mb.finish(pos, yaw)
                return
            if idx == 4:
                # flat metal scales and small tools: base plate, post, beam, two pans, two flat bars
                mb.box((0, 0, -sz * 0.35), (sx * 0.94, sy * 0.94, sz * 0.30), mat)
                mb.cyl((0, 0, sz * 0.02), 0.008, sz * 0.44, mat, segs=8)
                mb.beam((-sy * 0.16, 0, sz * 0.22), (sy * 0.16, 0, sz * 0.22), 0.010, 0.010, mat)
                for ey in (-sy * 0.32, sy * 0.32):
                    mb.cyl((0, ey, sz * 0.06), 0.045, 0.012, mat, segs=12)
                    mb.beam((0, ey, sz * 0.22), (0, ey * 0.86, sz * 0.08), 0.004, 0.004, mat)
                for ex in (-sx * 0.34, sx * 0.34):
                    mb.box((ex, 0, -sz * 0.12), (0.030, sy * 0.72, 0.010), M["steel"])
                mb.finish(pos, yaw)
                return
            if idx == 5:
                # small dark bell/caster with brass cap ring and loop
                mb.cyl((0, 0, -sz * 0.14), sx * 0.42, sz * 0.72, mat, segs=12, r2=sx * 0.26)
                mb.torus((0, 0, sz * 0.30), sx * 0.27, 0.006, M["brass"], axis='z', segs=12, sides=4)
                mb.sphere((0, 0, sz * 0.40), sx * 0.12, M["brass"], segs=8, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 6:
                # dark glass bottle with narrow neck and stopper
                mb.cyl((0, 0, -sz * 0.16), sx * 0.48, sz * 0.68, mat, segs=12)
                mb.cyl((0, 0, sz * 0.30), sx * 0.22, sz * 0.26, mat, segs=10)
                mb.sphere((0, 0, sz * 0.44), sx * 0.15, mat, segs=6, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 7:
                # grey tin lidded jar with rim and knob, seated on the bench
                mb.cyl((0, 0, -sz * 0.17), sx * 0.47, sz * 0.66, mat, segs=14)
                mb.cyl((0, 0, sz * 0.15), sx * 0.50, sz * 0.06, mat, segs=14)
                mb.torus((0, 0, sz * 0.16), sx * 0.48, 0.006, mat, axis='z', segs=14, sides=4)
                mb.sphere((0, 0, sz * 0.20), sx * 0.10, mat, segs=8, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 8:
                # tall brass canister with cap ring and knob
                mb.cyl((0, 0, -sz * 0.12), sx * 0.46, sz * 0.76, mat, segs=12)
                mb.torus((0, 0, sz * 0.27), sx * 0.44, 0.006, mat, axis='z', segs=12, sides=4)
                mb.sphere((0, 0, sz * 0.42), sx * 0.18, mat, segs=8, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 9:
                # brass cup with flared rim and small side handle
                mb.cyl((0, 0, -sz * 0.14), sx * 0.30, sz * 0.72, mat, segs=12, r2=sx * 0.48)
                mb.torus((sx * 0.50, 0, -sz * 0.10), 0.022, 0.006, mat, axis='y', segs=10, sides=4)
                mb.finish(pos, yaw)
                return
            if idx == 10:
                # leather-wrapped cup/case with two pale bands
                mb.cyl((0, 0, -sz * 0.07), sx * 0.42, sz * 0.86, mat, segs=12)
                for ez in (-sz * 0.22, sz * 0.14):
                    mb.torus((0, 0, ez), sx * 0.44, 0.006, M["wood_pale"], axis='z', segs=12, sides=4)
                mb.finish(pos, yaw)
                return
            if idx == 11:
                # small dark glass bottle with narrow neck and stopper
                mb.cyl((0, 0, -sz * 0.5 + 0.045), sx * 0.5, 0.09, mat, segs=12)
                mb.cyl((0, 0, 0.0425), sx * 0.24, 0.035, mat, segs=10)
                mb.torus((0, 0, 0.035), sx * 0.27, 0.003, M["brass"], axis='z', segs=12, sides=4)
                mb.sphere((0, 0, sz * 0.5 - sx * 0.125), sx * 0.125, mat, segs=8, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 12:
                # small brass cup with flared rim and rolled lip
                mb.cyl((0, 0, 0), sx * 0.34, sz, mat, segs=14, r2=sx * 0.46)
                mb.torus((0, 0, sz * 0.4), sx * 0.46, 0.003, mat, axis='z', segs=14, sides=4)
                mb.finish(pos, yaw)
                return
            if idx == 13:
                # small tin canister with lid rim and knob
                mb.cyl((0, 0, -0.015), sx * 0.43, 0.09, mat, segs=14)
                mb.cyl((0, 0, 0.035), sx * 0.46, 0.025, mat, segs=14)
                mb.torus((0, 0, 0.035), sx * 0.46, 0.003, M["brass"], axis='z', segs=14, sides=4)
                mb.sphere((0, 0, 0.06 - sx * 0.075), sx * 0.075, mat, segs=8, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 14:
                # small dark inkwell box with brass lid and knob
                mb.box((0, 0, -0.02), (sx, sy, 0.05), mat)
                mb.box((0, 0, 0.02), (sx * 0.83, sy * 0.83, 0.02), M["brass"])
                mb.sphere((0, 0, 0.0375), 0.0075, M["brass"], segs=8, rings=4)
                mb.finish(pos, yaw)
                return
            if idx == 15:
                # small bell with collar and loop handle
                mb.cyl((0, 0, -0.03), sx * 0.5, 0.05, mat, segs=12, r2=sx * 0.33)
                mb.cyl((0, 0, -0.005), sx * 0.35, 0.012, mat, segs=12)
                mb.cyl((0, 0, 0.018), sx * 0.10, 0.034, M["brass"], segs=8)
                mb.torus((0, 0, 0.04), sx * 0.167, 0.005, M["brass"], axis='x', segs=12, sides=4)
                mb.finish(pos, yaw)
                return
            if idx == 16:
                # small wooden box with lid seam and brass clasp on the room face
                mb.box((0, 0, -0.01), (sx, sy, 0.06), mat)
                mb.box((0, 0, 0.03), (sx, sy, 0.02), mat)
                mb.box((sx * 0.48, 0, 0), (0.004, sy * 0.25, sy * 0.22), M["brass"])
                mb.finish(pos, yaw)
                return
        if name.startswith("workbench_left_lower_contents_p"):
            idx = int(name[-2:]) - 1
            fx = -sx * 0.5
            if idx == 0:
                mb.box((0, 0, 0), (sx * 0.97, sy * 0.97, sz * 0.92), M["leather"])
                mb.box((0, 0, sz * 0.18), (sx, sy, 0.014), M["wood_furn"])
                for ey in (-sy * 0.24, sy * 0.24):
                    mb.box((fx - 0.008, ey, sz * 0.16), (0.024, 0.06, 0.07), M["brass"])
                mb.beam((fx - 0.012, -sy * 0.10, sz * 0.10), (fx - 0.012, sy * 0.10, sz * 0.10), 0.024, 0.03, M["leather"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx + 0.02, ey * sy * 0.46, ez * sz * 0.44), (0.03, 0.045, 0.05), M["brass"])
            elif idx == 1:
                mb.box((0, 0, 0), (sx * 0.97, sy * 0.97, sz * 0.92), M["wood_pale"])
                mb.box((0, 0, sz * 0.20), (sx, sy, 0.016), M["wood_furn"])
                for ey in (-sy * 0.42, sy * 0.42):
                    mb.torus((fx - 0.01, ey, 0), 0.035, 0.010, M["rope"], axis='x', segs=10, sides=4)
            elif idx == 2:
                for k in range(4):
                    zc = -sz * 0.42 + k * sz * 0.28
                    mb.box((0, 0, zc), (sx * 0.95, sy * 0.95, sz * 0.22), M["wood_furn"])
                for ex in (-sx * 0.46, sx * 0.46):
                    for ey in (-sy * 0.46, sy * 0.46):
                        mb.box((ex, ey, 0), (0.05, 0.05, sz), M["wood_furn"])
            elif idx == 3:
                mb.cyl((0, 0, -sz * 0.06), sx * 0.46, sz * 0.88, M["brass"], segs=12)
                mb.cyl((0, 0, sz * 0.42), sx * 0.48, sz * 0.10, M["brass"], segs=12)
                mb.torus((sx * 0.48, 0, 0), 0.02, 0.006, M["brass"], axis='y', segs=10, sides=4)
            elif idx == 4:
                mb.cyl((0, 0, -sz * 0.12), sx * 0.48, sz * 0.74, mat, segs=12)
                mb.cyl((0, 0, sz * 0.32), sx * 0.24, sz * 0.28, mat, segs=10)
                mb.cyl((0, 0, sz * 0.46), sx * 0.28, sz * 0.06, M["brass"], segs=10)
                mb.cyl((0, 0, -sz * 0.06), sx * 0.49, sz * 0.18, M["canvas"], segs=12)
            mb.finish(pos, yaw)
            return
        if name.startswith("wall_shelf_left_a_contents_p"):
            idx = int(name[-2:]) - 1
            fx = -sx * 0.5
            mb.box((0, 0, 0), (sx, sy, sz), mat)
            if idx in (0, 1, 5):
                mb.box((0, 0, sz * 0.16), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                for ey in (-sy * 0.24, sy * 0.24):
                    mb.box((fx - 0.008, ey, sz * 0.12), (0.022, 0.055, 0.065), M["brass"])
                mb.beam((fx - 0.012, -sy * 0.10, sz * 0.05), (fx - 0.012, sy * 0.10, sz * 0.05), 0.022, 0.028, M["leather"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx + 0.02, ey * sy * 0.46, ez * sz * 0.44), (0.028, 0.04, 0.045), M["brass"])
            elif idx == 2:
                mb.box((0, 0, sz * 0.18), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                for ey in (-sy * 0.36, sy * 0.36):
                    mb.box((fx - 0.008, ey, 0), (0.016, 0.014, sz * 1.02), M["rope"])
                mb.box((fx - 0.008, 0, 0), (0.016, sy * 1.02, 0.014), M["rope"])
            elif idx == 3:
                mb.box((0, 0, sz * 0.18), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                mb.box((fx - 0.008, 0, sz * 0.12), (0.022, 0.06, 0.08), M["brass"])
            elif idx == 4:
                mb.box((0, 0, sz * 0.18), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                mb.box((fx - 0.008, 0, sz * 0.12), (0.024, 0.07, 0.09), M["brass"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx + 0.02, ey * sy * 0.46, ez * sz * 0.44), (0.03, 0.04, 0.045), M["brass"])
            elif idx == 6:
                mb.box((fx - 0.008, 0, 0), (0.016, sy * 0.50, sz * 0.55), M["wood_furn"])
                mb.box((fx - 0.012, 0, sz * 0.02), (0.012, sy * 0.26, sz * 0.12), M["brass"])
                for k in range(3):
                    mb.box((fx - 0.010, 0, sz * 0.34 - k * 0.04), (0.012, sy * 0.56, 0.012), M["wood_pale"])
            elif idx == 7:
                mb.box((fx - 0.007, 0, 0), (0.014, sy * 0.45, sz * 0.72), M["trunk_dark"])
                mb.box((fx - 0.009, 0, -sz * 0.20), (0.010, sy * 0.20, sz * 0.12), M["brass"])
            elif idx == 8:
                mb.box((0, 0, sz * 0.16), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                for ey in (-sy * 0.24, sy * 0.24):
                    mb.box((fx - 0.008, ey, sz * 0.12), (0.016, 0.045, 0.055), M["brass"])
                mb.beam((fx - 0.012, -sy * 0.10, sz * 0.05), (fx - 0.012, sy * 0.10, sz * 0.05), 0.020, 0.026, M["leather"])
            elif idx == 9:
                mb.box((0, 0, sz * 0.16), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                mb.box((fx - 0.008, 0, sz * 0.12), (0.016, 0.06, 0.075), M["brass"])
            elif idx == 10:
                mb.box((0, 0, sz * 0.16), (sx * 1.01, sy * 1.01, 0.014), M["wood_furn"])
                for ey in (-sy * 0.24, sy * 0.24):
                    mb.box((fx - 0.008, ey, sz * 0.12), (0.016, 0.05, 0.06), M["brass"])
                mb.beam((fx - 0.012, -sy * 0.10, sz * 0.05), (fx - 0.012, sy * 0.10, sz * 0.05), 0.022, 0.028, M["leather"])
            elif idx == 11:
                mb.box((0, 0, sz * 0.16), (sx * 1.01, sy * 1.01, 0.014), M["wood_pale"])
                mb.box((fx - 0.008, 0, sz * 0.12), (0.016, 0.06, 0.07), M["brass"])
            mb.finish(pos, yaw)
            return
        if name.startswith("workbench_right_lower_contents_p"):
            idx = int(name[-2:]) - 1
            sx, sy, sz = it.get("build_size", it["size"])
            fx = sx * 0.5  # right bench room side is +x (yaw 0)
            if idx == 0:
                # brown leather suitcase with lid seam, brass latches, corner caps and centre handle on the room (+x) face
                mb.box((0, 0, -sz * 0.06), (sx * 0.97, sy * 0.97, sz * 0.88), M["leather"])
                mb.box((0, 0, sz * 0.44), (sx, sy, sz * 0.12), M["leather"])
                mb.box((0, 0, sz * 0.38), (sx * 0.999, sy * 0.999, 0.016), M["wood_furn"])
                for ey in (-sy * 0.24, sy * 0.24):
                    mb.box((fx - 0.008, ey, sz * 0.32), (0.016, 0.06, 0.07), M["brass"])
                mb.beam((fx - 0.006, -sy * 0.11, sz * 0.24), (fx - 0.006, sy * 0.11, sz * 0.24), 0.012, 0.028, M["leather"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx - 0.020, ey * sy * 0.40, ez * sz * 0.36), (0.03, 0.04, 0.04), M["brass"])
            elif idx == 1:
                # teal-painted trunk with lid seam, brass latches and centre handle on the room (+x) face
                mb.box((0, 0, -sz * 0.07), (sx * 0.97, sy * 0.97, sz * 0.86), mat)
                mb.box((0, 0, sz * 0.43), (sx, sy, sz * 0.14), mat)
                mb.box((0, 0, sz * 0.36), (sx * 0.999, sy * 0.999, 0.016), M["wood_furn"])
                for ey in (-sy * 0.28, sy * 0.28):
                    mb.box((fx - 0.008, ey, sz * 0.30), (0.016, 0.055, 0.065), M["brass"])
                mb.beam((fx - 0.006, -sy * 0.11, sz * 0.22), (fx - 0.006, sy * 0.11, sz * 0.22), 0.012, 0.028, M["leather"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx - 0.020, ey * sy * 0.40, ez * sz * 0.36), (0.03, 0.04, 0.04), M["brass"])
            elif idx == 2:
                # wooden box with plank lid seam, iron corner straps and brass front latch on the room (+x) face
                mb.box((0, 0, -sz * 0.02), (sx * 0.96, sy * 0.96, sz * 0.96), mat)
                mb.box((0, 0, sz * 0.44), (sx, sy, sz * 0.12), M["wood_pale"])
                for ey in (-sy * 0.42, sy * 0.42):
                    mb.box((fx - 0.008, ey, 0), (0.016, 0.03, sz * 0.96), M["iron"])
                mb.box((fx - 0.008, 0, sz * 0.30), (0.016, 0.06, 0.07), M["brass"])
            elif idx == 3:
                # brass cylindrical canister with flanged lid rim and knob
                mb.cyl((0, 0, -sz * 0.05), sx * 0.40, sz * 0.90, mat, segs=14)
                mb.cyl((0, 0, sz * 0.44), sx * 0.43, sz * 0.12, mat, segs=14)
                mb.torus((0, 0, sz * 0.38), sx * 0.42, 0.005, M["brass"], axis='z', segs=14, sides=4)
                mb.sphere((0, 0, sz * 0.465), sx * 0.12, M["brass"], segs=8, rings=4, scale=(1, 1, 0.5))
            elif idx == 4:
                # dark iron canister with narrow neck and brass cap
                mb.cyl((0, 0, -sz * 0.10), sy * 0.46, sz * 0.80, mat, segs=12)
                mb.cyl((0, 0, sz * 0.30), sy * 0.22, sz * 0.20, mat, segs=10)
                mb.cyl((0, 0, sz * 0.45), sy * 0.26, sz * 0.10, M["brass"], segs=10)
            elif idx == 5:
                # small wooden box with lid seam and brass clasp on the room face
                mb.box((0, 0, -sz * 0.05), (sx, sy, sz * 0.90), mat)
                mb.box((0, 0, sz * 0.39), (sx, sy, sz * 0.22), mat)
                mb.box((fx - 0.002, 0, 0), (0.004, sy * 0.25, sz * 0.18), M["brass"])
            elif idx == 6:
                # small tin canister with lid rim and knob
                mb.cyl((0, 0, -sz * 0.125), sx * 0.44, sz * 0.75, mat, segs=14)
                mb.cyl((0, 0, sz * 0.292), sx * 0.475, sz * 0.208, mat, segs=14)
                mb.torus((0, 0, sz * 0.25), sx * 0.475, 0.004, M["brass"], axis='z', segs=14, sides=4)
                mb.sphere((0, 0, sz * 0.433), sx * 0.10, mat, segs=8, rings=4)
            elif idx == 7:
                # small leather case with pale top and brass latches on the room face
                mb.box((0, 0, -sz * 0.10), (sx, sy, sz * 0.80), mat)
                mb.box((0, 0, sz * 0.40), (sx * 0.83, sy * 0.83, sz * 0.20), M["paper"])
                for ey in (-sy * 0.25, sy * 0.25):
                    mb.box((fx - 0.002, ey, 0), (0.004, sy * 0.17, sz * 0.30), M["brass"])
            mb.finish(pos, yaw)
            return
        if name.startswith("wall_shelf_right_a_contents_p"):
            idx = int(name[-2:]) - 1
            fx = -sx * 0.5
            if idx == 0:
                # cardboard box with lid seam and a flat dark bottle silhouette on the room face
                mb.box((0, 0, -sz * 0.04), (sx * 0.97, sy * 0.97, sz * 0.92), mat)
                mb.box((0, 0, sz * 0.46), (sx, sy, sz * 0.08), mat)
                mb.box((0, 0, sz * 0.42), (sx * 0.999, sy * 0.999, 0.012), M["wood_furn"])
                mb.cyl((fx + 0.004, 0, -sz * 0.06), 0.050, 0.008, M["black"], axis='x', segs=14)
                mb.cyl((fx + 0.004, 0, sz * 0.16), 0.018, 0.008, M["black"], axis='x', segs=10)
                mb.box((fx + 0.004, 0, sz * 0.25), (0.008, 0.050, 0.020), M["black"])
            elif idx == 1:
                # slatted pale wooden crate: corner posts, horizontal slats with dark gaps, open top
                for ex in (-sx * 0.44, sx * 0.44):
                    for ey in (-sy * 0.44, sy * 0.44):
                        mb.box((ex, ey, 0), (0.035, 0.035, sz), mat)
                for ez in (-sz * 0.32, 0.0, sz * 0.32):
                    for ey in (-sy * 0.46, sy * 0.46):
                        mb.box((0, ey, ez), (sx * 0.92, 0.018, sz * 0.24), mat)
                    for ex in (-sx * 0.46, sx * 0.46):
                        mb.box((ex, 0, ez), (0.018, sy * 0.92, sz * 0.24), mat)
                mb.box((0, 0, -sz * 0.5 + 0.015), (sx * 0.9, sy * 0.9, 0.03), M["wood_furn"])
            elif idx == 2:
                # dark cylindrical canister with flanged lid rim and small centre knob
                r = sx * 0.42
                mb.cyl((0, 0, -sz * 0.07), r, sz * 0.86, mat, segs=14)
                mb.cyl((0, 0, sz * 0.42), r * 1.05, sz * 0.12, mat, segs=14)
                mb.torus((0, 0, sz * 0.35), r * 1.02, 0.006, M["wood_furn"], axis='z', segs=14, sides=4)
                mb.sphere((0, 0, sz * 0.465), r * 0.25, mat, segs=8, rings=4, scale=(1, 1, 0.5))
            elif idx == 3:
                # brown leather suitcase with lid seam, brass latches, corner caps and centre carry handle
                mb.box((0, 0, -sz * 0.07), (sx * 0.96, sy * 0.96, sz * 0.86), M["leather"])
                mb.box((0, 0, sz * 0.42), (sx, sy, sz * 0.16), M["leather"])
                mb.box((0, 0, sz * 0.34), (sx * 0.999, sy * 0.999, 0.014), M["wood_furn"])
                for ey in (-sy * 0.24, sy * 0.24):
                    mb.box((fx + 0.008, ey, sz * 0.28), (0.016, 0.06, 0.065), M["brass"])
                mb.beam((fx + 0.006, -sy * 0.11, sz * 0.20), (fx + 0.006, sy * 0.11, sz * 0.20), 0.012, 0.028, M["leather"])
                for ey in (-1, 1):
                    for ez in (-1, 1):
                        mb.box((fx + 0.020, ey * sy * 0.40, ez * sz * 0.36), (0.03, 0.04, 0.04), M["brass"])
            elif idx in (4, 6, 7):
                # planked wooden box with lid seam, corner battens and front latch or clasp
                mb.box((0, 0, -sz * 0.02), (sx * 0.96, sy * 0.96, sz * 0.96), mat)
                mb.box((0, 0, sz * 0.44), (sx, sy, sz * 0.12), mat)
                mb.box((0, 0, sz * 0.38), (sx * 0.999, sy * 0.999, 0.012), M["wood_furn"])
                for ey in (-sy * 0.42, sy * 0.42):
                    mb.box((fx + 0.010, ey, 0), (0.020, 0.032, sz * 0.96), M["wood_furn"])
                mb.box((fx + 0.008, 0, sz * 0.30), (0.016, 0.055, 0.06), M["brass"] if idx != 6 else M["iron"])
            elif idx == 5:
                # wooden box with plank lid seam, iron corner straps and small front clasp
                mb.box((0, 0, -sz * 0.02), (sx * 0.96, sy * 0.96, sz * 0.96), mat)
                mb.box((0, 0, sz * 0.44), (sx, sy, sz * 0.12), mat)
                mb.box((0, 0, sz * 0.38), (sx * 0.999, sy * 0.999, 0.012), M["wood_furn"])
                for ey in (-sy * 0.40, sy * 0.40):
                    mb.box((fx + 0.010, ey, 0), (0.020, 0.03, sz * 0.96), M["iron"])
                mb.box((fx + 0.008, 0, sz * 0.30), (0.016, 0.055, 0.06), M["brass"])
            mb.finish(pos, yaw)
            return
        if shape == "box":
            mb.box((0, 0, 0), (sx, sy, sz), mat)
        elif shape == "cyl":
            mb.cyl((0, 0, 0), sx / 2, sz, mat, segs=10)
        elif shape == "strap":
            kind = it.get("kind"); sx = it.get("side", 1); fy = 0.15
            if kind == "tie_end":
                ta = (-sx * 0.46, fy, 4.92); tb = (-sx * 0.24, fy, 5.38)
                mb.beam(ta, tb, 0.03, 0.09, mat)
                for i in range(5):
                    t = (i + 0.5) / 5.0
                    mb.box((ta[0] + (tb[0] - ta[0]) * t, fy + 0.02, ta[2] + (tb[2] - ta[2]) * t),
                           (0.04, 0.025, 0.04), mat)
            elif kind == "post_bracket":
                mb.box((-sx * 0.14, fy, 5.10), (0.09, 0.03, 0.46), mat)
                mb.box((0, fy, 4.88), (0.09, 0.03, 0.40), mat)
                mb.box((0, fy, 4.62), (0.20, 0.03, 0.34), mat)
                mb.box((-sx * 0.115, 0, 4.62), (0.03, 0.30, 0.34), mat)
                mb.box((-sx * 0.18, fy, 4.78), (0.40, 0.03, 0.10), mat)
                for bx in (-0.05, 0.05):
                    for bz in (4.54, 4.70):
                        mb.box((bx, fy + 0.02, bz), (0.04, 0.025, 0.04), mat)
            elif kind == "plate_strap":
                mb.box((-sx * 0.22, 0.145, 4.82), (0.10, 0.03, 0.38), mat)
                for bz in (4.72, 4.92):
                    mb.box((-sx * 0.22, 0.165, bz), (0.04, 0.025, 0.04), mat)
            elif kind == "king":
                mb.box((0, 0.135, 5.42), (0.10, 0.03, 1.55), mat)
                for bz in (4.76, 5.58, 5.86):
                    mb.box((0, 0.155, bz), (0.045, 0.025, 0.045), mat)
            elif kind == "girder":
                # stepped plain strap: flush on the chord faces (x +/-4.670) over the chord bands and on the block face (x +/-4.680) across the exposed 0.07 m band
                off = -sx * 0.010
                mb.box((off, 0, -0.075), (0.03, 0.10, 0.03), mat)
                mb.box((0, 0, -0.025), (0.03, 0.10, 0.07), mat)
                mb.box((off, 0, 0.050), (0.03, 0.10, 0.08), mat)
        elif shape == "chain":
            clen = it.get("chain_len", sz)
            nlink = max(2, int(clen / 0.075))
            for j in range(nlink):
                z = clen / 2 - 0.04 - j * 0.075
                mb.torus((0, 0, z), 0.038, 0.01, mat, axis=('x' if j % 2 else 'y'), segs=8, sides=4)
            if it.get("ring"):
                mb.torus((0.02, 0, -clen / 2 - 0.04), 0.060, 0.014, mat, axis='x', segs=12, sides=4)
            if it.get("padlock"):
                mb.sphere((0, 0.01, -clen / 2 + 0.02), 0.055, M["iron"], segs=10, rings=5, scale=(0.35, 1.0, 1.5))
                for bx in (-0.017, 0.017):
                    mb.sphere((bx, 0.01, -clen / 2 + 0.02), 0.036, M["iron_worn"], segs=8, rings=4, scale=(0.12, 0.80, 1.15))
                mb.box((0, 0.01, -clen / 2 - 0.055), (0.022, 0.012, 0.07), M["iron"])
        mb.finish(pos, yaw)
        return
    if name == "armchair":
        # seat cushion, seat rails and carved gilt apron
        mb.box((0, 0.02, 0.44), (0.64, 0.60, 0.12), M["velvet"])
        mb.box((0, 0.02, 0.34), (0.70, 0.64, 0.08), M["wood_furn"])
        mb.box((0, 0.33, 0.34), (0.66, 0.03, 0.06), M["gilt"])
        # shield back: padded tufted velvet inside a gilded frame
        mb.box((0, -0.32, 0.88), (0.62, 0.14, 0.86), M["velvet"])
        mb.box((0, -0.36, 0.88), (0.70, 0.08, 0.90), M["gilt"])
        for sx in (-1, 1):
            mb.beam((sx * 0.34, -0.34, 0.46), (sx * 0.24, -0.34, 1.28), 0.07, 0.08, M["gilt"])
            mb.beam((sx * 0.24, -0.34, 1.28), (sx * 0.10, -0.34, 1.44), 0.06, 0.07, M["gilt"])
        for r, bz in enumerate((0.68, 0.86, 1.04, 1.22)):
            for k in range(4):
                bx = -0.24 + k * 0.16 + (0.08 if r % 2 else 0.0)
                if abs(bx) <= 0.26:
                    mb.sphere((bx, -0.245, bz), 0.018, M["velvet_dark"], segs=6, rings=4)
        # open carved fan/shell crest on a serpentine rail with centre cartouche
        for sx in (-1, 1):
            mb.beam((0, -0.33, 1.34), (sx * 0.24, -0.33, 1.38), 0.07, 0.07, M["gilt"])
        for a in (-0.85, -0.45, 0.0, 0.45, 0.85):
            mb.beam((0.02 * sin(a), -0.34, 1.36), (0.16 * sin(a), -0.34, 1.36 + 0.14 * cos(a)), 0.036, 0.04, M["gilt"])
        mb.sphere((0, -0.33, 1.40), 0.085, M["gilt"], segs=10, rings=6)
        mb.cyl((0, -0.33, 1.475), 0.045, 0.05, M["gilt"], segs=8)
        # rolled arms with gilded carved scroll fronts on the room side
        for sx in (-1, 1):
            mb.cyl((sx * 0.38, 0.0, 0.72), 0.11, 0.66, M["velvet"], axis='y', segs=10)
            mb.torus((sx * 0.38, 0.35, 0.64), 0.085, 0.035, M["gilt"], axis='y', segs=12, sides=5)
            mb.sphere((sx * 0.38, 0.36, 0.64), 0.045, M["gilt"], segs=8, rings=5)
            mb.box((sx * 0.38, 0.02, 0.56), (0.10, 0.64, 0.24), M["gilt"])
            # cabriole front leg with carved knee and gilded scroll foot
            p0 = (sx * 0.34, 0.24, 0.42); p1 = (sx * 0.37, 0.31, 0.28)
            p2 = (sx * 0.31, 0.25, 0.13); p3 = (sx * 0.33, 0.30, 0.032)
            mb.cyl_between(p0, p1, 0.045, M["gilt"], segs=8)
            mb.cyl_between(p1, p2, 0.040, M["gilt"], segs=8)
            mb.cyl_between(p2, p3, 0.032, M["gilt"], segs=8)
            mb.torus((sx * 0.33, 0.31, 0.053), 0.035, 0.018, M["gilt"], axis='x', segs=10, sides=4)
            mb.sphere((sx * 0.33, 0.31, 0.030), 0.030, M["gilt"], segs=8, rings=5)
            # dark wood raked rear leg
            mb.beam((sx * 0.32, -0.26, 0.42), (sx * 0.33, -0.34, 0.005), 0.05, 0.05, M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "levitation_box":
        # sideboard with brass trim on a four-leg turned console table, no lower shelf
        for sx in (-0.80, 0.80):
            for sy in (-0.25, 0.25):
                mb.cyl((sx, sy, 0.39), 0.045, 0.72, M["wood_furn"], segs=10)
                mb.cyl((sx, sy, 0.70), 0.058, 0.035, M["wood_furn"], segs=10)
                mb.cyl((sx, sy, 0.12), 0.056, 0.03, M["wood_furn"], segs=10)
                mb.cyl((sx, sy, 0.03), 0.050, 0.06, M["brass"], segs=10)
        mb.box((0, 0, 0.82), (1.82, 0.66, 0.06), M["wood_furn"])
        mb.box((0, 0, 0.74), (1.70, 0.56, 0.10), M["wood_furn"])
        mb.box((0, 0, 1.02), (1.60, 0.52, 0.34), M["wood_furn"])
        mb.box((0, 0, 1.20), (1.66, 0.56, 0.05), M["trunk_red"])
        mb.box((0, 0, 1.175), (1.68, 0.58, 0.025), M["brass"])
        mb.box((0, 0, 0.865), (1.63, 0.55, 0.03), M["brass"])
        # riveted brass corner plates on the sideboard
        for sx in (-1, 1):
            for sy in (-1, 1):
                mb.box((sx * 0.785, sy * 0.247, 1.02), (0.05, 0.05, 0.32), M["brass"])
                if sy > 0:
                    for rz in (0.92, 1.02, 1.12):
                        mb.sphere((sx * 0.785, sy * 0.274, rz), 0.011, M["brass"], segs=6, rings=4)
        # two drawer fronts with inset brass border inlay and rosette-ended bar pulls
        for bx in (-0.33, 0.33):
            mb.box((bx, 0.265, 1.03), (0.62, 0.03, 0.25), M["wood_furn"])
            mb.beam((bx - 0.26, 0.283, 1.105), (bx + 0.26, 0.283, 1.105), 0.012, 0.016, M["brass"])
            mb.beam((bx - 0.26, 0.283, 0.955), (bx + 0.26, 0.283, 0.955), 0.012, 0.016, M["brass"])
            for dx in (-0.26, 0.26):
                mb.beam((bx + dx, 0.283, 0.955), (bx + dx, 0.283, 1.105), 0.012, 0.016, M["brass"])
            mb.cyl((bx, 0.30, 1.02), 0.014, 0.26, M["brass"], axis='x', segs=8)
            for dx in (-0.13, 0.13):
                mb.cyl((bx + dx, 0.30, 1.02), 0.036, 0.02, M["brass"], axis='y', segs=10)
        # small end drawer with brass drop-ring pull on the +x end face
        mb.box((0.803, 0.0, 1.03), (0.012, 0.32, 0.22), M["wood_furn"])
        mb.box((0.812, 0.0, 1.08), (0.010, 0.07, 0.04), M["brass"])
        mb.torus((0.82, 0.0, 1.03), 0.045, 0.010, M["brass"], axis='x', segs=12, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("stage_spotlight"):
        for i in range(3):
            a = 2 * pi * i / 3 + 0.4
            mb.beam((0, 0, 1.46), (0.42 * cos(a), 0.42 * sin(a), 0.005), 0.035, 0.035, M["iron"])
        mb.cyl((0, 0, 1.46), 0.06, 0.12, M["brass"])
        aim = Vector(it["aim"]) - (Vector(pos) + Vector((0, 0, 1.65)))
        d = aim.normalized()
        # local mesh is turned by the fixture yaw, so express the aim in the local frame
        d = (Matrix.Rotation(-radians(yaw), 3, 'Z') @ d).normalized()
        head = Vector((0, 0, 1.65))
        mb.beam((0, 0, 1.46), tuple(head), 0.05, 0.05, M["iron"])
        q = d.to_track_quat('X', 'Z').to_matrix()
        def op(local):
            v = head + q @ Vector(local)
            return (float(v.x), float(v.y), float(v.z))
        # brass barrel r 0.17, length 0.42 along the aim, front open for the recessed lens
        ring = []
        for sign in (-0.21, 0.21):
            for i in range(12):
                ang = 2 * pi * i / 12
                ring.append(op((sign, 0.17 * cos(ang), 0.17 * sin(ang))))
        faces = []
        for i in range(12):
            j = (i + 1) % 12
            faces.append((i, j, 12 + j, 12 + i))
        faces.append(tuple(range(11, -1, -1)))
        mb.raw(ring, faces, M["brass"])
        # iron hood/rim r 0.175..0.195 from x 0.21 to 0.30, front annulus and lens surround
        hverts = []
        for (rr, xx) in ((0.175, 0.21), (0.195, 0.30)):
            for i in range(12):
                ang = 2 * pi * i / 12
                hverts.append(op((xx, rr * cos(ang), rr * sin(ang))))
        hfaces = []
        for i in range(12):
            j = (i + 1) % 12
            hfaces.append((i, j, 12 + j, 12 + i))
        mb.raw(hverts, hfaces, M["iron"])
        for (xx, r_in, r_out) in ((0.30, 0.14, 0.195), (0.20, 0.14, 0.17)):
            ann = []
            for rr in (r_in, r_out):
                for i in range(12):
                    ang = 2 * pi * i / 12
                    ann.append(op((xx, rr * cos(ang), rr * sin(ang))))
            mb.raw(ann, hfaces, M["iron"])
        # recessed warm lens at local x 0.20, 0.10 m behind the hood rim face
        lens = [op((0.20, 0.14 * cos(2 * pi * i / 12), 0.14 * sin(2 * pi * i / 12))) for i in range(12)]
        mb.raw(lens, [tuple(range(12))], M["lens_on"] if M["lens_on"]["_on"] else M["bulb_off"])
        # iron U-yoke: two side arms from the hub up to the barrel trunnions, crossbar and pivot rod
        side = q @ Vector((0, 1, 0))
        down = q @ Vector((0, 0, -1))
        arm_top = [head + side * 0.205, head - side * 0.205]
        arm_bot = [head + side * 0.205 + down * 0.22, head - side * 0.205 + down * 0.22]
        for k in range(2):
            mb.beam(tuple(arm_bot[k]), tuple(arm_top[k]), 0.03, 0.045, M["iron"])
        mb.beam(tuple(arm_bot[0]), tuple(arm_bot[1]), 0.04, 0.03, M["iron"])
        mb.beam(tuple(head - side * 0.225), tuple(head + side * 0.225), 0.03, 0.03, M["brass"])
        mb.finish(pos, yaw)
    elif name == "cape_rack":
        # bentwood hall stand: four curved splayed legs, ring stretchers, turned pole, S-curved arms,
        # two staggered top hats, two black hooded capes and a purple-lined robe on a wooden hanger
        wood = M["wood_furn"]
        for i in range(4):
            a = pi / 2 * i + pi / 4
            dx, dy = cos(a), sin(a)
            mb.beam((0.03 * dx, 0.03 * dy, 0.60), (0.16 * dx, 0.16 * dy, 0.38), 0.04, 0.04, wood)
            mb.beam((0.16 * dx, 0.16 * dy, 0.38), (0.28 * dx, 0.28 * dy, 0.12), 0.04, 0.04, wood)
            mb.beam((0.28 * dx, 0.28 * dy, 0.12), (0.37 * dx, 0.37 * dy, 0.025), 0.038, 0.038, wood)
            mb.sphere((0.37 * dx, 0.37 * dy, 0.028), 0.028, wood, segs=8, rings=5)
        mb.torus((0, 0, 0.42), 0.24, 0.018, wood, axis='z', segs=20, sides=5)
        mb.torus((0, 0, 0.16), 0.11, 0.016, wood, axis='z', segs=16, sides=5)
        mb.cyl((0, 0, 0.92), 0.04, 1.78, wood, segs=10)
        for zc in (0.30, 0.62, 1.10, 1.50, 1.66):
            mb.torus((0, 0, zc), 0.055, 0.022, wood, axis='z', segs=10, sides=5)
        mb.sphere((0, 0, 1.84), 0.065, wood, segs=10, rings=6)
        # two long upper arms on x carry the top hats: left (+x) arm rises higher so its hat brim sits at z 1.72,
        # right (-x) arm stays lower with its hat brim at z 1.655 (0.065 m staggered heights); two shorter y arms below
        for sgn in (-1, 1):
            if sgn > 0:
                mid = (0.18, 0.0, 1.665)
                end = (0.24, 0.0, 1.68)
            else:
                mid = (-0.18, 0.0, 1.60)
                end = (-0.24, 0.0, 1.615)
            mb.beam((sgn * 0.03, 0, 1.58), mid, 0.035, 0.035, wood)
            mb.beam(mid, end, 0.032, 0.032, wood)
            mb.sphere(end, 0.0303, wood, segs=8, rings=5)
            mb.beam((0, sgn * 0.03, 1.56), (0, sgn * 0.17, 1.59), 0.032, 0.032, wood)
            mb.beam((0, sgn * 0.17, 1.59), (0, sgn * 0.24, 1.66), 0.028, 0.028, wood)
            mb.sphere((0, sgn * 0.24, 1.68), 0.028, wood, segs=8, rings=5)
        for i in range(4):
            a = pi / 4 + pi / 2 * i
            dx, dy = cos(a), sin(a)
            mb.beam((0.035 * dx, 0.035 * dy, 1.40), (0.13 * dx, 0.13 * dy, 1.40), 0.028, 0.028, wood)
            mb.beam((0.13 * dx, 0.13 * dy, 1.40), (0.19 * dx, 0.19 * dy, 1.47), 0.026, 0.026, wood)
            mb.sphere((0.19 * dx, 0.19 * dy, 1.49), 0.026, wood, segs=8, rings=5)
        # two black top hats resting on the upper x arm end balls, crowns tilted outward 30 deg left and right
        for sgn in (-1, 1):
            ax = (sgn * 0.5, 0.0, 0.866)
            bz = 1.72 if sgn > 0 else 1.655
            brim = (sgn * 0.255, 0.0, bz)
            p0 = (brim[0] - ax[0] * 0.012, brim[1] - ax[1] * 0.012, brim[2] - ax[2] * 0.012)
            p1 = (brim[0] + ax[0] * 0.012, brim[1] + ax[1] * 0.012, brim[2] + ax[2] * 0.012)
            mb.cyl_between(p0, p1, 0.155, M["cloth_black"], segs=16)
            c0 = (brim[0] + ax[0] * 0.012, brim[1] + ax[1] * 0.012, brim[2] + ax[2] * 0.012)
            c1 = (brim[0] + ax[0] * 0.21, brim[1] + ax[1] * 0.21, brim[2] + ax[2] * 0.21)
            mb.cyl_between(c0, c1, 0.088, M["cloth_black"], segs=16)
            b0 = (brim[0] + ax[0] * 0.03, brim[1] + ax[1] * 0.03, brim[2] + ax[2] * 0.03)
            b1 = (brim[0] + ax[0] * 0.06, brim[1] + ax[1] * 0.06, brim[2] + ax[2] * 0.06)
            mb.cyl_between(b0, b1, 0.092, M["iron"], segs=16)
        # black and blue-black cloth garments: separate bodies, raised folds, hoods, muted trim and inner lining
        cloth = M["cloth_black"]
        blue = M["trunk_blue"]
        trim_mat = M["magenta_trim"]
        lining_mat = M["lining_purple"]
        def garment(cx, cy, h, top, hem_r, face_ang, mat, hood_trim=False, trim=False, lining=False):
            ox, oy = cos(face_ang), sin(face_ang)
            lx, ly = -oy, ox
            ztop = top
            def cone_r(z):
                return hem_r * (0.36 + 0.64 * max(0.0, min(1.0, (ztop - z) / h)))
            mb.cyl((cx, cy, ztop - h / 2), hem_r, h, mat, segs=16, r2=hem_r * 0.36)
            mb.sphere((cx, cy, ztop + 0.01), hem_r * 0.32, mat, segs=10, rings=6, scale=(1.0, 1.0, 0.8))
            mb.sphere((cx - ox * 0.025, cy - oy * 0.025, ztop + 0.065), hem_r * 0.30, mat, segs=10, rings=6, scale=(0.95, 1.0, 1.05))
            for k in range(8):
                a = 2 * pi * k / 8 + 0.25 + 0.12 * sin(k * 1.7)
                zt = ztop - h * 0.22; zb = ztop - h * 0.99
                rt = cone_r(zt) + 0.010; rb = cone_r(zb) + 0.010
                xt = cx + cos(a) * rt; yt = cy + sin(a) * rt
                xb = cx + cos(a) * rb; yb = cy + sin(a) * rb
                mb.beam((xt, yt, zt), (xb, yb, zb), 0.026, 0.018, mat)
            for sgn in (-1, 1):
                zsh = ztop - h * 0.14; zcu = ztop - h * 0.62
                rsh = cone_r(zsh) + 0.040; rcu = cone_r(zcu) + 0.040
                sh = (cx + lx * sgn * rsh + ox * 0.01, cy + ly * sgn * rsh + oy * 0.01, zsh)
                cu = (cx + lx * sgn * rcu + ox * 0.015, cy + ly * sgn * rcu + oy * 0.015, zcu)
                mb.cyl_between(sh, cu, 0.042, mat, segs=8)
                if trim:
                    d = (cu[0] - sh[0], cu[1] - sh[1], cu[2] - sh[2])
                    e = (cu[0] + d[0] * 0.06, cu[1] + d[1] * 0.06, cu[2] + d[2] * 0.06)
                    mb.cyl_between((cu[0] - d[0] * 0.03, cu[1] - d[1] * 0.03, cu[2] - d[2] * 0.03), e, 0.047, trim_mat, segs=8)
            if hood_trim:
                mb.sphere((cx + ox * 0.045, cy + oy * 0.045, ztop + 0.085), hem_r * 0.31, trim_mat, segs=10, rings=6, scale=(1.0, 1.0, 1.05))
                mb.cyl((cx + ox * 0.045, cy + oy * 0.045, ztop - 0.02), hem_r * 0.38, 0.06, trim_mat, segs=12, r2=hem_r * 0.32)
            if trim:
                for sgn in (-1, 1):
                    ang = face_ang + sgn * 0.36
                    zs = [ztop - h * (0.26 + 0.40 * i / 5.0) for i in range(6)]
                    pts = [(cx + cos(ang) * (cone_r(z) + 0.018), cy + sin(ang) * (cone_r(z) + 0.018), z) for z in zs]
                    for p0, p1 in zip(pts, pts[1:]):
                        mb.beam(p0, p1, 0.030, 0.016, trim_mat)
                mb.cyl((cx, cy, ztop - h + 0.03), hem_r * 1.01, 0.05, trim_mat, segs=16, r2=hem_r * 0.99)
            if lining:
                # broad muted-purple inner lining panel exposed down the front opening, edged by narrow folded trim
                zs = [ztop - h * (0.10 + 0.88 * i / 8.0) for i in range(9)]
                for da in (-0.12, 0.0):
                    ang = face_ang + da
                    pts = [(cx + cos(ang) * (cone_r(z) + 0.017), cy + sin(ang) * (cone_r(z) + 0.017), z) for z in zs]
                    for p0, p1 in zip(pts, pts[1:]):
                        mb.beam(p0, p1, 0.052, 0.016, lining_mat)
                for da, w in ((-0.22, 0.018), (0.10, 0.018)):
                    ang = face_ang + da
                    pts = [(cx + cos(ang) * (cone_r(z) + 0.021), cy + sin(ang) * (cone_r(z) + 0.021), z) for z in zs]
                    for p0, p1 in zip(pts, pts[1:]):
                        mb.beam(p0, p1, w, 0.014, trim_mat)
        cam_ang = radians(117)
        # two distinct black hooded capes on the left (+x) hooks with stepped hems and separate fold silhouettes
        garment(0.135, 0.075, 1.26, 1.54, 0.14, radians(112), cloth)
        garment(0.035, 0.105, 1.19, 1.51, 0.125, radians(126), cloth)
        # separate dark blue-black cloth cape behind on the back hook
        garment(-0.045, -0.176, 1.16, 1.52, 0.13, radians(100), blue)
        # black academic robe on the hanger at right (-x): long, with muted trim and a visible inner lining edge
        rx, ry = -0.16, 0.025
        garment(rx, ry, 1.32, 1.54, 0.15, cam_ang, cloth, hood_trim=True, trim=True, lining=True)
        hy = ry - 0.10
        hx = rx
        mb.beam((hx - 0.18, hy, 1.52), (hx + 0.18, hy, 1.52), 0.035, 0.050, M["wood_furn"])
        mb.beam((hx - 0.18, hy, 1.52), (hx, hy, 1.56), 0.030, 0.035, M["wood_furn"])
        mb.beam((hx + 0.18, hy, 1.52), (hx, hy, 1.56), 0.030, 0.035, M["wood_furn"])
        mb.beam((hx, hy, 1.56), (hx, -0.02, 1.59), 0.018, 0.018, M["brass"])
        mb.torus((hx, 0.0, 1.60), 0.024, 0.010, M["brass"], axis='x', segs=12, sides=4)
        mb.finish(pos, yaw)
    elif name in ("workbench_left", "workbench_right"):
        top = 0.92
        room = it.get("room_side", -1 if pos[0] > 0 else 1)
        mb.box((0, 0, top - 0.04), (0.85, 2.2, 0.08), M["wood_furn"])
        for sx in (-0.35, 0.35):
            for sy in (-1.0, 1.0):
                mb.box((sx, sy, (top - 0.08) / 2), (0.08, 0.08, top - 0.08), M["wood_furn"])
        mb.box((0, 0, 0.28), (0.72, 1.9, 0.05), M["wood_furn"])
        # room-side apron with two drawer fronts and brass knobs under the top
        mb.box((room * 0.39, 0, top - 0.15), (0.05, 2.0, 0.16), M["wood_furn"])
        dy_d = 0.55 if name == "workbench_left" else -0.55
        mb.box((room * 0.42, dy_d, top - 0.15), (0.03, 0.72, 0.11), M["wood_furn"])
        mb.sphere((room * 0.445, dy_d, top - 0.15), 0.028, M["wood_pale"], segs=8, rings=5)
        # chain heap on the bench top, drapes over the room-side front edge, floor coils and padlocks
        fx = room * 0.435
        ring_z1 = 0.102368 if name in ("workbench_left", "workbench_right") else 0.10
        ring_z2 = 0.107243 if name in ("workbench_left", "workbench_right") else 0.10
        # heap loops rest on the bench top: two parallel outer loops and two perpendicular edge loops,
        # with positive surface gaps and the big loop turned to clear the small loops and scales plate
        small_z = top + 0.05 + 0.012
        big_z = top + 0.062 + 0.018
        heap_small = (('y', 0.41, -0.11), ('y', 0.41, -0.08), ('x', 0.42, -0.01), ('x', 0.42, 0.12))
        for yy, links, pad in [(-0.62, 15, True), (0.05, 15, True), (0.7, 15, False)]:
            for axis, rq, ru in heap_small:
                mb.torus((room * rq, yy + ru, small_z), 0.05, 0.012, M["iron"], axis=axis, segs=8, sides=4)
            mb.torus((room * 0.41, yy - 0.15, big_z), 0.062, 0.018, M["iron"], axis='y', segs=12, sides=5)
            for k in range(links):
                z = top - 0.06 - k * 0.054
                lx = 0.476 if k == 0 else 0.490
                mb.torus((room * lx, yy, z), 0.042, 0.011, M["iron"],
                         axis=('x' if k % 2 else 'y'), segs=8, sides=4)
            for j in range(3):
                mb.torus((fx + room * (0.14 + 0.04 * j), yy + 0.03 * (j - 1), 0.025 + 0.02 * (j % 2)),
                         0.09 - 0.015 * j, 0.02, M["iron"], axis='z', segs=10, sides=4)
            if pad:
                mb.cyl((fx + room * 0.20, yy + 0.04, 0.06), 0.075, 0.12, M["iron"], segs=12)
                mb.torus((fx + room * 0.20, yy + 0.04, 0.135), 0.032, 0.010, M["iron"], axis='x', segs=10, sides=4)
                mb.torus((fx + room * 0.10, yy - 0.10, ring_z1), 0.085, 0.020, M["iron"], axis='x', segs=14, sides=5)
            else:
                mb.torus((fx + room * 0.08, yy - 0.09, ring_z2), 0.090, 0.020, M["iron"], axis='x', segs=14, sides=5)
        # chain pile and trailing rope at the bench foot
        for i in range(3):
            mb.torus((room * (0.64 + 0.02 * i), -0.25 + 0.06 * i, 0.025 + 0.025 * i),
                     0.11 - 0.015 * i, 0.022, M["iron"], axis='z', segs=12, sides=5)
        mb.beam((room * 0.6, 0.25, 0.025), (room * 0.78, 0.65, 0.02), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name == "vanishing_cabinet":
        # tall display cabinet: 0.55 wide narrow door face (+y local) by 1.0 deep wide glazed side (-x local)
        mb.box((0, 0, 0.085), (0.50, 0.95, 0.07), M["wood_furn"])
        mb.box((0, 0, 0.045), (0.54, 0.99, 0.05), M["wood_furn"])
        for cx in (-1, 1):
            for cy in (-1, 1):
                mb.box((cx * 0.245, cy * 0.455, 0.025), (0.06, 0.07, 0.05), M["wood_furn"])
                mb.box((cx * 0.225, cy * 0.44, 0.06), (0.035, 0.05, 0.03), M["wood_furn"])
        # lower cupboard carcass
        mb.box((0, 0, 0.36), (0.50, 0.95, 0.48), M["wood_furn"])
        # raised-panel doors on the narrow +y face (two doors across local x)
        for sx in (-1, 1):
            mb.box((sx * 0.12, 0.483, 0.36), (0.235, 0.024, 0.42), M["wood_furn"])
            mb.box((sx * 0.12, 0.500, 0.36), (0.165, 0.018, 0.30), M["wood_furn"])
            mb.box((sx * 0.025, 0.515, 0.36), (0.028, 0.014, 0.06), M["brass"])
            mb.sphere((sx * 0.025, 0.528, 0.36), 0.014, M["brass"], segs=8, rings=5)
            for hz in (0.22, 0.50):
                mb.box((sx * 0.228, 0.498, hz), (0.03, 0.03, 0.055), M["brass"])
        # raised-panel doors on the wide -x face (two doors across local y)
        for sy in (-1, 1):
            mb.box((-0.258, sy * 0.235, 0.36), (0.024, 0.445, 0.42), M["wood_furn"])
            mb.box((-0.275, sy * 0.235, 0.36), (0.018, 0.335, 0.30), M["wood_furn"])
            mb.box((-0.288, sy * 0.03, 0.36), (0.014, 0.055, 0.06), M["brass"])
            mb.sphere((-0.300, sy * 0.03, 0.36), 0.014, M["brass"], segs=8, rings=5)
            for hz in (0.22, 0.50):
                mb.box((-0.272, sy * 0.44, hz), (0.03, 0.03, 0.055), M["brass"])
        # upper glazed case: corner stiles, solid +x return side, solid -y back, red velvet lining
        for cx in (-0.25, 0.25):
            for cy in (-0.47, 0.47):
                mb.box((cx, cy, 1.27), (0.05, 0.05, 1.34), M["wood_furn"])
        mb.box((0.245, 0, 1.27), (0.03, 0.92, 1.32), M["wood_furn"])
        mb.box((0, -0.475, 1.27), (0.5, 0.03, 1.32), M["wood_furn"])
        mb.box((0.222, 0, 1.27), (0.016, 0.9, 1.3), M["velvet_red"])
        mb.box((0, -0.452, 1.27), (0.47, 0.016, 1.3), M["velvet_red"])
        mb.box((0, 0, 0.615), (0.5, 0.94, 0.03), M["wood_furn"])
        mb.box((0, 0, 1.925), (0.5, 0.94, 0.05), M["wood_furn"])
        # narrow +y door face: stiles, rails, mid rail, ogee-arched upper pane frame, brass lock and knob
        for sx in (-0.235, 0.235):
            mb.box((sx, 0.468, 1.27), (0.045, 0.045, 1.3), M["wood_furn"])
        mb.box((0, 0.468, 0.665), (0.44, 0.045, 0.09), M["wood_furn"])
        mb.box((0, 0.468, 1.895), (0.44, 0.045, 0.07), M["wood_furn"])
        mb.box((0, 0.468, 1.30), (0.44, 0.045, 0.04), M["wood_furn"])
        for k in range(9):
            t0 = pi * k / 9
            t1 = pi * (k + 1) / 9
            mb.beam((0.19 * cos(t0), 0.482, 1.74 + 0.11 * sin(t0)), (0.19 * cos(t1), 0.482, 1.74 + 0.11 * sin(t1)), 0.028, 0.028, M["wood_furn"])
        mb.box((-0.215, 0.482, 1.06), (0.028, 0.02, 0.07), M["brass"])
        mb.sphere((-0.215, 0.498, 1.06), 0.018, M["brass"], segs=8, rings=5)
        mb.box((-0.215, 0.482, 1.00), (0.022, 0.018, 0.05), M["iron"])
        mb.box((0, 0.472, 1.27), (0.42, 0.02, 1.22), M["glass"])
        # wide -x face: wood frame and one glass pane
        for sy in (-0.455, 0.455):
            mb.box((-0.258, sy, 1.27), (0.045, 0.045, 1.3), M["wood_furn"])
        mb.box((-0.258, 0, 0.665), (0.045, 0.9, 0.09), M["wood_furn"])
        mb.box((-0.258, 0, 1.895), (0.045, 0.9, 0.07), M["wood_furn"])
        mb.box((-0.262, 0, 1.27), (0.02, 0.86, 1.22), M["glass"])
        # three glass shelf levels with wood edge trim
        for z in (0.63, 1.115, 1.595):
            mb.box((0, 0, z), (0.46, 0.86, 0.025), M["glass"])
            mb.box((-0.225, 0, z), (0.03, 0.86, 0.04), M["wood_furn"])
            mb.box((0, 0.44, z), (0.46, 0.03, 0.04), M["wood_furn"])
        # stepped cornice
        mb.box((0, 0, 1.965), (0.58, 1.03, 0.05), M["wood_furn"])
        mb.box((0, 0, 2.015), (0.64, 1.09, 0.045), M["wood_furn"])
        # pierced carved wood openwork scroll crest, wood only
        mb.box((0, 0, 2.06), (0.42, 0.28, 0.045), M["wood_furn"])
        mb.torus((0, 0, 2.15), 0.075, 0.024, M["wood_furn"], axis='y', segs=14, sides=5)
        mb.torus((0, 0, 2.21), 0.035, 0.014, M["wood_furn"], axis='y', segs=12, sides=5)
        for sx in (-1, 1):
            mb.torus((sx * 0.14, 0, 2.14), 0.065, 0.022, M["wood_furn"], axis='y', segs=12, sides=5)
            mb.torus((sx * 0.25, 0, 2.10), 0.045, 0.018, M["wood_furn"], axis='y', segs=12, sides=5)
            mb.beam((sx * 0.04, 0, 2.07), (sx * 0.18, 0, 2.24), 0.035, 0.03, M["wood_furn"])
            mb.sphere((sx * 0.20, 0, 2.19), 0.024, M["wood_furn"], segs=8, rings=5)
        mb.finish(pos, yaw)
    elif name == "backdrops_bundle":
        # four rolled canvases leaning on the faces of the near right post (base x -4.8, y 2.8):
        # picture-left pair (+x side) leans onto the post's +x face, picture-right pair (-x side)
        # leans onto the post's -x face; the right pair carries one twine at the lower third
        ox, oy = pos[0], pos[1]
        post_x, post_half = -4.8, 0.18
        face_l = post_x + post_half
        face_r = post_x - post_half
        # (h, r, lean_deg, y, side, body, bands [(f0, f1, mat)]) ; side +1 = +x side, -1 = -x side
        roll_specs = [
            (2.04, 0.115, 7.5, 2.778, 1, "canvas_teal", [
                (0.02, 0.15, "canvas_teal_deep"), (0.15, 0.32, "canvas_teal_pale"),
                (0.32, 0.45, "canvas_ochre"), (0.45, 0.60, "canvas_rose"),
                (0.60, 0.70, "canvas_ochre"), (0.70, 0.92, "canvas_teal"),
                (0.92, 1.00, "canvas_cream")]),
            (1.44, 0.092, 7.0, 2.96, 1, "canvas_cream", [
                (0.02, 0.10, "canvas_tan"), (0.10, 0.14, "canvas_teal"),
                (0.14, 0.42, "canvas_rose"), (0.42, 0.55, "canvas_cream"),
                (0.55, 0.66, "canvas_tan"), (0.66, 0.80, "canvas_rose"),
                (0.80, 0.90, "canvas_cream"), (0.90, 1.00, "canvas_rose")]),
            (1.62, 0.100, 6.0, 2.96, -1, "canvas_cream", [
                (0.04, 0.18, "canvas_cream_stain"), (0.34, 0.48, "canvas_cream_stain"),
                (0.62, 0.74, "canvas_cream_stain")]),
            (1.80, 0.096, 5.5, 2.7636, -1, "canvas_ochre", [
                (0.03, 0.16, "canvas_teal_deep"), (0.30, 0.46, "canvas_ochre"),
                (0.46, 0.62, "canvas_ochre_rose"), (0.62, 0.86, "canvas_ochre"),
                (0.86, 1.00, "canvas_teal")]),
        ]
        built = []
        for (h, r, th_deg, y, side, body, bands) in roll_specs:
            th = radians(th_deg)
            lift = r * sin(th)
            if side > 0:
                xT = face_l + r * cos(th)
                xB = xT + (h - lift) * tan(th)
            else:
                xT = face_r - r * cos(th)
                xB = xT - (h - lift) * tan(th)
            B = (xB - ox, y - oy, lift)
            T = (xT - ox, y - oy, h)
            ux = (xT - xB) / math.hypot(xT - xB, h - lift)
            uz = (h - lift) / math.hypot(xT - xB, h - lift)
            mb.cyl_between(B, T, r, M[body], segs=20)
            # painted scene blocks as slightly proud bands along the roll
            for (f0, f1, mname) in bands:
                p0 = (B[0] + (T[0] - B[0]) * f0, B[1], B[2] + (T[2] - B[2]) * f0)
                p1 = (B[0] + (T[0] - B[0]) * f1, B[1], B[2] + (T[2] - B[2]) * f1)
                bp = 0.0002
                mb.cyl_between(p0, p1, r + bp, M[mname], segs=20)
            # rolled paper/canvas spiral core at the top end and plain paper at the base
            mb.cyl_between(B, (B[0] + ux * 0.0015, B[1], B[2] + uz * 0.0015), r * 0.96, M["paper_roll"], segs=20)
            for (fac, mname, proud) in ((0.97, "paper_roll", 0.002), (0.80, "paper_roll_dark", 0.0028),
                                        (0.62, "paper_roll", 0.0036), (0.44, "paper_roll_dark", 0.0044),
                                        (0.26, "paper_roll", 0.0052), (0.10, "trunk_dark", 0.006)):
                mb.cyl_between((T[0] - ux * 0.02, T[1], T[2] - uz * 0.02),
                               (T[0] + ux * proud, T[1], T[2] + uz * proud), r * fac, M[mname], segs=20)
            built.append(dict(h=h, r=r, th=th, y=y, side=side, lift=lift, xB=xB, xT=xT, B=B, T=T))

        # one twine binding the right pair (R3 stained cream front, R4 ochre behind) at the lower third
        tw_z = 0.58
        pair = [built[2], built[3]]
        def axis_at(rr, z):
            return rr["xB"] + (rr["xT"] - rr["xB"]) * (z - rr["lift"]) / (rr["h"] - rr["lift"])
        for turn, (tz, off) in enumerate(((tw_z, 0.010), (tw_z + 0.016, 0.014))):
            cxs = [(axis_at(rr, tz), rr["y"], rr["r"] / cos(rr["th"])) for rr in pair]
            loop = []
            for k in range(32):
                a = 2 * pi * k / 32
                ca, sa = cos(a), sin(a)
                cx, cy, cr = max(cxs, key=lambda c: c[0] * ca + c[1] * sa)
                loop.append((cx + (cr + off) * ca - ox, cy + (cr + off) * sa - oy, tz))
            for k in range(32):
                mb.cyl_between(loop[k], loop[(k + 1) % 32], 0.0095, M["rope"], segs=6)
        # knot at the front-left of the cream roll with two dangling ends
        kx = axis_at(pair[0], tw_z + 0.016) + (0.1004 + 0.024) * 0.7071
        ky = pair[0]["y"] + (0.1004 + 0.024) * 0.7071
        kz = tw_z + 0.016
        mb.sphere((kx - ox, ky - oy, kz), 0.022, M["rope"], segs=8, rings=5)
        mb.sphere((kx - ox + 0.010, ky - oy + 0.010, kz - 0.015), 0.018, M["rope"], segs=8, rings=5)
        for (mx, my, mz, ex, ey, ez) in (
                (kx + 0.018, ky + 0.024, kz - 0.10, kx + 0.030, ky + 0.036, 0.235),
                (kx - 0.010, ky + 0.022, kz - 0.10, kx - 0.030, ky + 0.042, 0.285)):
            mb.cyl_between((kx - ox, ky - oy, kz - 0.015), (mx - ox, my - oy, mz), 0.0095, M["rope"], segs=6)
            mb.cyl_between((mx - ox, my - oy, mz), (ex - ox, ey - oy, ez), 0.009, M["rope"], segs=6)
            mb.sphere((ex - ox, ey - oy, ez), 0.010, M["rope"], segs=6, rings=4)
        mb.finish(pos, yaw)
    elif name == "fortune_table":
        mb.cyl((0, 0, 0.76), 0.66, 0.045, M["cloth_tan"], segs=40)
        # draped skirt cone under 16 deep fluted pleats with alternating light ridges and dark valleys
        mb.cyl((0, 0, 0.52), 0.58, 0.52, M["cloth_tan"], segs=40, r2=0.605)
        for i in range(16):
            a = 2 * pi * i / 16 + 0.11
            mb.cyl((0.612 * cos(a), 0.612 * sin(a), 0.5575), 0.054, 0.445, M["cloth_tan_light"], segs=8)
            av = a + pi / 16
            mb.cyl((0.586 * cos(av), 0.586 * sin(av), 0.5575), 0.022, 0.445, M["cloth_tan_shadow"], segs=8)
        # braided rope hem band with a full ring of knotted tassel fringe
        mb.torus((0, 0, 0.320), 0.655, 0.012, M["rope"], axis='z', segs=32, sides=5)
        for i in range(32):
            a = 2 * pi * i / 32
            tx, ty = 0.644 * cos(a), 0.644 * sin(a)
            mb.sphere((tx, ty, 0.316), 0.015, M["rope"], segs=6, rings=4)
            mb.cyl((tx, ty, 0.304), 0.007, 0.024, M["rope"], segs=5)
            mb.cyl((0.644 * cos(a), 0.644 * sin(a), 0.246), 0.026, 0.092, M["rope"], segs=6, r2=0.012)
        mb.cyl((0, 0, 0.25), 0.075, 0.5, M["wood_furn"])
        mb.cyl((0, 0, 0.025), 0.3, 0.05, M["wood_furn"], segs=16)
        mb.finish(pos, yaw)
    elif name == "crystal_ball":
        mb.torus((0, 0, 0.015), 0.11, 0.015, M["brass"], axis='z', segs=16, sides=5)
        mb.cyl((0, 0, 0.06), 0.045, 0.10, M["brass"]); mb.torus((0, 0, 0.12), 0.075, 0.015, M["brass"], axis='z', segs=14)
        # four S-scrolled legs sweeping out from the cup to the base ring
        for i in range(4):
            a = pi / 2 * i + pi / 4
            ox, oy = cos(a), sin(a)
            mb.beam((0.07 * ox, 0.07 * oy, 0.11), (0.15 * ox, 0.15 * oy, 0.075), 0.025, 0.025, M["brass"])
            mb.beam((0.15 * ox, 0.15 * oy, 0.075), (0.11 * ox, 0.11 * oy, 0.02), 0.025, 0.025, M["brass"])
            mb.sphere((0.15 * ox, 0.15 * oy, 0.085), 0.025, M["brass"], segs=8, rings=5)
        mb.sphere((0, 0, 0.22), 0.135, M["crystal"], segs=24, rings=14)
        mb.finish(pos, yaw)
    elif name.startswith("candlestick"):
        if name == "candlestick_a":
            # octagonal fluted cast base
            mb.cyl((0, 0, 0.014), 0.072, 0.028, M["brass"], segs=8)
            mb.cyl((0, 0, 0.036), 0.058, 0.016, M["brass"], segs=8)
            for k in range(8):
                a = 2 * pi * k / 8 + pi / 8
                mb.cyl((0.064 * cos(a), 0.064 * sin(a), 0.014), 0.007, 0.026, M["brass"], segs=5)
        elif name == "candlestick_b":
            # wide round stepped base with a bead ring
            mb.cyl((0, 0, 0.012), 0.072, 0.024, M["brass"], segs=16)
            mb.cyl((0, 0, 0.032), 0.056, 0.016, M["brass"], segs=16)
            mb.torus((0, 0, 0.044), 0.040, 0.008, M["brass"], axis='z', segs=14, sides=4)
        else:
            # narrow round stepped base with a ball collar
            mb.cyl((0, 0, 0.010), 0.064, 0.020, M["brass"], segs=16)
            mb.cyl((0, 0, 0.028), 0.048, 0.016, M["brass"], segs=16)
            mb.sphere((0, 0, 0.048), 0.024, M["brass"], segs=10, rings=4)
        mb.cyl((0, 0, 0.11), 0.016, 0.18, M["brass"])
        mb.sphere((0, 0, 0.09), 0.032, M["brass"], segs=10, rings=6)
        mb.sphere((0, 0, 0.145), 0.028, M["brass"], segs=10, rings=6)
        mb.cyl((0, 0, 0.205), 0.045, 0.02, M["brass"], segs=12)
        mb.cyl((0, 0, 0.225), 0.032, 0.03, M["brass"])
        mb.cyl((0, 0, 0.32), 0.019, 0.18, M["candle"], segs=10)
        mb.cyl((0, 0, 0.425), 0.011, 0.045, M["flame"], segs=6, r2=0.0)
        mb.finish(pos, yaw)
    elif name == "table_lantern":
        mb.cyl((0, 0, 0.015), 0.11, 0.03, M["brass"], segs=12)
        mb.cyl((0, 0, 0.045), 0.085, 0.04, M["brass"], segs=12, r2=0.075)
        # filler cap on the tank shoulder and two side air tubes
        mb.cyl((0.055, 0.045, 0.058), 0.020, 0.022, M["brass"], segs=8)
        mb.sphere((0.055, 0.045, 0.072), 0.013, M["brass"], segs=8, rings=4)
        for sx in (-1, 1):
            mb.cyl((sx * 0.106, 0.0, 0.17), 0.009, 0.27, M["brass"], segs=6)
            mb.cyl((sx * 0.106, 0.0, 0.305), 0.014, 0.02, M["brass"], segs=6)
        mb.sphere((0, 0, 0.17), 0.10, M["glass"], segs=16, rings=10)
        mb.cyl((0, 0, 0.12), 0.02, 0.09, M["bulb_table"] if M["bulb_on"]["_on"] else M["bulb_off"], segs=8)
        mb.cyl((0, 0, 0.31), 0.1, 0.05, M["brass"], segs=12, r2=0.06)
        mb.torus((0, 0, 0.340), 0.066, 0.010, M["brass"], axis='z', segs=14, sides=4)
        mb.torus((0, 0, 0.39), 0.07, 0.012, M["brass"], axis='y', segs=12)
        # crossed X guard wires on four sides around the globe
        for k in range(4):
            a = pi / 2 * k
            nx, ny = cos(a), sin(a)
            tx, ty = -ny, nx
            for sgn in (-1, 1):
                b0 = (tx * sgn * 0.075 + nx * 0.098, ty * sgn * 0.075 + ny * 0.098, 0.05)
                t1 = (-tx * sgn * 0.060 + nx * 0.085, -ty * sgn * 0.060 + ny * 0.085, 0.295)
                mb.beam(b0, t1, 0.008, 0.008, M["brass"])
        mb.finish(pos, yaw)
    elif name == "tarot_cards":
        # neat face-down deck stack with slight spreads
        for i in range(9):
            a = 0.05 * sin(i * 1.7)
            mb.box((0.185 + 0.0012 * i, -0.02 + 0.0008 * i, 0.0035 + 0.0022 * i),
                   (0.060, 0.090, 0.002), M["paper"], rot=(0, 0, a))
        # five face-up cards fanned along a shallow arc to the left of the deck,
        # each built as four strips rising toward its outer long edge to form a slight curl
        for k, a in enumerate((-0.72, -0.36, 0.0, 0.36, 0.72)):
            cx = -0.17 + 0.22 * sin(a)
            cy = 0.12 - 0.22 * cos(a)
            face = M["trunk_red"] if k % 2 else M["leather"]
            for j in range(4):
                d = -0.03375 + 0.0225 * j
                zj = 0.0035 + 0.0006 * j * j
                tilt = radians(2.0 * j)
                sx_, sy_ = cx - sin(a) * d, cy + cos(a) * d
                mb.box((sx_, sy_, zj), (0.060, 0.0225, 0.002), M["paper"], rot=(tilt, 0, a))
                mb.box((sx_, sy_, zj + 0.0015), (0.044, 0.019, 0.001), face, rot=(tilt, 0, a))
                if j in (1, 2):
                    mb.box((sx_, sy_, zj + 0.0025), (0.026, 0.015, 0.001), M["gilt"], rot=(tilt, 0, a))
        mb.finish(pos, yaw)
    elif name == "trunk_g":
        # black flight case with aluminium edging, riveted corner caps and recessed chrome handle
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz * 0.47), (sx * 0.96, sy * 0.96, sz * 0.94), M["black"])
        mb.box((0, 0, sz * 0.80), (sx * 0.985, sy * 0.985, 0.07), M["alum"])
        for ez in (sz * 0.04, sz * 0.76, sz * 0.96):
            mb.box((0, 0, ez), (sx * 0.99, sy * 0.99, 0.035), M["alum"])
        for ex in (-sx * 0.48, sx * 0.48):
            for ey in (-sy * 0.48, sy * 0.48):
                for ez in (sz * 0.04, sz * 0.76, sz * 0.96):
                    mb.box((ex, ey, ez), (0.06, 0.06, 0.06), M["alum"])
                    mb.box((ex * 1.02, ey * 1.02, ez), (0.014, 0.014, 0.014), M["tin"])
        mb.box((0, 0, sz * 0.68), (sx * 0.965, sy * 0.965, 0.05), M["slate"])
        hx = -sx * 0.485
        mb.box((hx, 0, sz * 0.52), (0.02, 0.26, 0.12), M["alum"])
        mb.box((hx - 0.006, 0, sz * 0.52), (0.012, 0.20, 0.07), M["black"])
        for hy in (-0.11, 0.11):
            mb.box((hx - 0.004, hy, sz * 0.52), (0.016, 0.02, 0.02), M["tin"])
        mb.finish(pos, yaw)
    elif name.startswith(("trunk_", "suitcase_")):
        sx, sy, sz = it["size"]
        if name == "suitcase_a":
            # plain brown leather upright case: leather corner patches, top handle, two top latches
            mb.box((0, 0, sz * 0.5), (sx * 0.97, sy * 0.97, sz * 0.97), M["leather"])
            mb.box((0, 0, sz * 0.86), (sx * 0.985, sy * 0.985, 0.018), M["trunk_brown"])
            for ex in (-1, 1):
                for ey in (-1, 1):
                    for ez in (0.03, sz - 0.03):
                        mb.box((ex * sx * 0.44, ey * sy * 0.47, ez), (0.055, 0.028, 0.055), M["trunk_brown"])
            for bx in (-sx * 0.12, sx * 0.12):
                mb.box((bx, 0, sz + 0.012), (0.026, 0.035, 0.026), M["trunk_brown"])
            mb.beam((-sx * 0.12, 0, sz + 0.04), (sx * 0.12, 0, sz + 0.04), 0.026, 0.026, M["leather"])
            for bx in (-sx * 0.20, sx * 0.20):
                mb.box((bx, sy * 0.48, sz * 0.98), (0.05, 0.025, 0.035), M["brass"])
            mb.finish(pos, yaw)
        else:
            if name == "trunk_a":
                col = M["trunk_blue"]
            elif name == "trunk_c":
                col = M["trunk_red"]
            elif name == "trunk_brown_left":
                col = M["trunk_brown"]
            elif name in ("trunk_b", "trunk_f") or name.startswith("suitcase"):
                col = M["leather"]
            elif name == "trunk_d":
                col = M["trunk_leather_dark"]
            else:
                col = M["trunk_dark"]
            h = sz
            lid = h * 0.86
            mb.box((0, 0, lid / 2), (sx * 0.95, sy * 0.95, lid), col)
            mb.box((0, 0, lid + (h - lid) / 2), (sx, sy, h - lid), col)
            for ex in (-1, 1):
                for ey in (-1, 1):
                    for ez in (0.035, h - 0.035):
                        mb.box((ex * sx * 0.47, ey * sy * 0.47, ez), (0.055, 0.055, 0.065), M["brass"])
            mb.box((0, 0, lid), (sx * 0.97, sy * 0.97, 0.012), M["wood_furn"])
            front = sy * 0.485
            for bx in (-sx * 0.28, sx * 0.28):
                mb.box((bx, front, lid - 0.01), (0.055, 0.025, 0.075), M["brass"])
            mb.box((0, front, lid - 0.01), (0.06, 0.03, 0.09), M["brass"])
            mb.box((0, front + 0.018, lid - 0.03), (0.025, 0.012, 0.025), M["black"])
            for bx in (-0.07, 0.07):
                mb.box((bx, front + 0.014, h * 0.58), (0.03, 0.025, 0.03), M["brass"])
            mb.beam((-0.07, front + 0.03, h * 0.58), (0.07, front + 0.03, h * 0.58), 0.022, 0.03, M["leather"])
            strap = M["leather"] if col != M["leather"] else M["trunk_brown"]
            if name in ("trunk_a", "trunk_b", "trunk_d", "trunk_g"):
                for bx in (-sx * 0.30, sx * 0.30):
                    mb.box((bx, 0, h * 0.5), (0.05, sy * 0.99, h * 0.99), strap)
                    for zz in (lid + 0.04, lid - 0.05, h * 0.5, h * 0.2):
                        mb.box((bx, front + 0.014, zz), (0.022, 0.018, 0.022), M["brass"])
            for k in range(7):
                mb.box((-sx * 0.36 + k * sx * 0.12, front + 0.01, lid + 0.035), (0.02, 0.015, 0.02), M["brass"])
            for ex in (-sx * 0.485, sx * 0.485):
                mb.beam((ex, -0.06, h * 0.58), (ex, 0.06, h * 0.58), 0.022, 0.03, M["leather"])
            if sz > sx * 1.2:
                for bx in (-0.06, 0.06):
                    mb.box((bx, 0, h + 0.012), (0.028, 0.04, 0.028), M["brass"])
                if name == "suitcase_upright":
                    mb.beam((-0.06, 0, h + 0.043), (0.06, 0, h + 0.043), 0.026, 0.034, M["leather"])
                else:
                    mb.beam((-0.06, 0, h + 0.045), (0.06, 0, h + 0.045), 0.026, 0.03, M["leather"])
                for bx in (-sx * 0.22, sx * 0.22):
                    mb.box((bx, sy * 0.49, h * 0.78), (0.05, 0.025, 0.06), M["brass"])
            mb.finish(pos, yaw)
    elif name == "crate_left_2":
        # strapped leather-covered trunk with curved lid, side handle; rope coil sits on top
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz * 0.42), (sx * 0.96, sy * 0.96, sz * 0.84), M["leather"])
        mb.box((0, 0, sz * 0.55), (sx * 1.005, sy * 1.005, sz * 0.42), M["leather"])
        mb.box((0, 0, sz * 0.92), (sx, sy, sz * 0.16), M["leather"])
        for k in (-1, 0, 1):
            by = k * sy * 0.30
            mb.box((0, by, (sz + 0.01) / 2), (sx + 0.02, 0.06, sz + 0.01), M["trunk_dark"])
            for zs in (0.26, 0.46, 0.78):
                mb.box((-sx / 2 - 0.012, by, sz * zs), (0.025, 0.045, 0.045), M["brass"])
            mb.box((-sx / 2 - 0.012, by, sz * 0.84), (0.035, 0.10, 0.11), M["brass"])
        for cx in (-sx / 2 + 0.03, sx / 2 - 0.03):
            for cy in (-sy / 2 + 0.03, sy / 2 - 0.03):
                for cz in (0.045, sz - 0.045):
                    mb.box((cx, cy, cz), (0.075, 0.075, 0.09), M["brass"])
        mb.beam((0, sy * 0.5 - 0.05, sz * 0.55), (0, sy * 0.5 + 0.03, sz * 0.55), 0.02, 0.04, M["leather"])
        mb.finish(pos, yaw)
    elif name.startswith("crate") and name not in ("crate_left_4", "crate_under_side_table"):
        sx, sy, sz = it.get("build_size", it["size"])
        body = M["crate_green"] if name == "crate_stage_left" else (M["wood_weathered"] if name == "crate_right_1" else (M["wood_pale"] if name in ("crate_rope_left", "crate_under_prop") else M["wood_furn"]))
        mb.box((0, 0, sz / 2), (sx * 0.9, sy * 0.9, sz * 0.9), body)
        for e in (-1, 1):
            mb.box((e * sx * 0.44, sy / 2, sz * 0.5), (0.06, 0.04, sz), M["wood_furn"])
            mb.box((e * sx * 0.44, -sy / 2, sz * 0.5), (0.06, 0.04, sz), M["wood_furn"])
            mb.box((sx / 2, e * sy * 0.44, sz * 0.5), (0.04, 0.06, sz), M["wood_furn"])
            mb.box((-sx / 2, e * sy * 0.44, sz * 0.5), (0.04, 0.06, sz), M["wood_furn"])
            mb.box((0, e * sy * 0.47, sz * 0.22), (sx, 0.035, 0.06), M["wood_furn"])
            mb.box((0, e * sy * 0.47, sz * 0.78), (sx, 0.035, 0.06), M["wood_furn"])
        if name == "crate_right_1":
            # thick corner battens, top rail, slat lines, U-shaped rope side handle through the slats;
            # the trailing rope drop and floor loop are built under rope_coil_right
            for ex in (-1, 1):
                for ey in (-1, 1):
                    mb.box((ex * sx * 0.455, ey * sy * 0.455, sz / 2), (0.075, 0.075, sz), M["wood_furn"])
            mb.box((0, 0, sz - 0.02), (sx + 0.02, sy + 0.02, 0.04), M["wood_furn"])
            for sl in (0.18, 0.38, 0.62, 0.82):
                mb.box((0, -sy * 0.452, sz * sl), (sx * 0.88, 0.012, 0.014), M["wood_furn"])
                mb.box((sx * 0.452, 0, sz * sl), (0.012, sy * 0.88, 0.014), M["wood_furn"])
            for rx in (-0.11, 0.11):
                mb.beam((rx, -sy * 0.46, 0.36), (rx, -sy * 0.56, 0.33), 0.035, 0.035, M["rope"])
            mb.beam((-0.11, -sy * 0.56, 0.33), (0.11, -sy * 0.56, 0.33), 0.035, 0.035, M["rope"])
        if name == "crate_left_3":
            # loose rope coil and tail on top, two leather buckle straps down the front, single knob
            mb.torus((0.0, 0.0, sz + 0.03), 0.11, 0.024, M["rope"], axis='z', segs=14, sides=5)
            mb.torus((0.03, 0.02, sz + 0.06), 0.09, 0.022, M["rope"], axis='z', segs=14, sides=5)
            mb.beam((sx * 0.10, -sy * 0.42, sz + 0.04), (sx * 0.12, -sy * 0.5 - 0.06, sz * 0.55), 0.024, 0.024, M["rope"])
            for ey in (-sy * 0.20, sy * 0.18):
                mb.box((-sx * 0.45, ey, sz * 0.5), (0.02, 0.055, sz * 0.98), M["leather"])
                mb.box((-sx * 0.465, ey, sz * 0.62), (0.026, 0.07, 0.05), M["brass"])
            mb.sphere((-sx * 0.47, -sy * 0.32, sz * 0.7), 0.022, M["iron"], segs=8, rings=5)
        if name == "crate_stage_left":
            # pale brass corner caps top and bottom, pale wood top rim, dark stencil, lid carry handle and riveted corner strap
            for ex in (-1, 1):
                for ey in (-1, 1):
                    for cz in (0.035, sz - 0.035):
                        mb.box((ex * sx * 0.45, ey * sy * 0.45, cz), (0.06, 0.06, 0.07), M["brass"])
            mb.box((0, 0, sz - 0.015), (sx * 0.99, sy * 0.99, 0.03), M["wood_pale"])
            mb.box((0, sy * 0.49, sz * 0.78), (0.16, 0.015, 0.03), M["trunk_dark"])
            for k in range(4):
                mb.box((-0.06 + k * 0.04, sy * 0.49, sz * 0.70), (0.022, 0.015, 0.025), M["trunk_dark"])
            # pale curved carry handle 0.13 wide across the lid top, on two brass feet
            mb.arc_torus((0, 0, sz + 0.005), 0.065, 0.009, M["brass"], 0.0, pi, axis='y', segs=16, sides=5)
            for ex in (-1, 1):
                mb.box((ex * 0.065, 0, sz + 0.006), (0.030, 0.032, 0.012), M["brass"])
            # riveted vertical corner strap on the right (-x) front (+y) edge between the corner caps
            cx_st = -sx * 0.45
            y_st = sy * 0.5 + 0.023
            mb.box((cx_st, y_st, sz * 0.5), (0.036, 0.006, 0.36), M["brass"])
            mb.box((cx_st, y_st, 0.090), (0.060, 0.006, 0.040), M["brass"])
            mb.box((cx_st, y_st, sz - 0.090), (0.060, 0.006, 0.040), M["brass"])
            for rz in (0.140, 0.210, 0.280, 0.350):
                mb.cyl((cx_st, y_st + 0.0045, rz), 0.005, 0.003, M["brass"], axis='y', segs=8)
        if name == "crate_under_prop":
            mb.box((0, 0, sz * 0.5), (0.04, sy + 0.02, sz), M["rope"])
        elif name == "crate_rope_left":
            # pale box with a single leather buckle strap down the front and a loose floor rope coil beside
            mb.box((-sx * 0.45, 0, sz * 0.5), (0.022, 0.06, sz), M["leather"])
            mb.box((-sx * 0.46, 0, sz * 0.45), (0.028, 0.075, 0.05), M["brass"])
            for i, (r, z) in enumerate([(0.13, 0.025), (0.11, 0.055), (0.09, 0.085)]):
                mb.torus((0.0, -sy * 0.5 - 0.22, z), r, 0.025, M["rope"], axis='z', segs=12, sides=5)
        mb.finish(pos, yaw)
    elif name.startswith("ladder"):
        sx, sy, sz = it["size"]
        if name in ("ladder_left", "ladder_short_left", "ladder_stage_left"):
            nr = 7 if name == "ladder_left" else (4 if name == "ladder_short_left" else 5)
            pale = name in ("ladder_short_left", "ladder_stage_left")
            zcut = 0.035 * tan(radians(it.get("tilt_x", 0))) + 1e-6
            for e in (-1, 1):
                mb.box((e * sx * 0.42, 0, (sz + zcut) / 2), (0.055, 0.07, sz - zcut), M["wood_pale"] if pale else M["wood_furn"])
            for i in range(nr):
                mb.cyl((0, 0, 0.25 + i * (sz - 0.5) / (nr - 1)), 0.025, sx * 0.84, M["wood_pale"] if pale else M["wood_furn"], axis='x', segs=8)
            mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
        else:
            # A-frame step-ladder with a box on a step
            half = sy / 2
            z0 = 0.005852 if name == "ladder_right" else 0.006556
            for e in (-1, 1):
                for ex in (-sx * 0.42, sx * 0.42):
                    mb.beam((ex, e * half, z0), (ex * 0.7, 0.0, sz), 0.05, 0.06, M["wood_furn"])
                for k in range(5):
                    z = 0.25 + k * (sz - 0.35) / 5
                    t = z / sz
                    mb.box((0, e * half * (1 - t * 0.65), z), (sx * 0.86, 0.22, 0.035), M["wood_furn"])
            zstep = 0.25 + 2 * (sz - 0.35) / 5
            tstep = zstep / sz
            ystep = half * (1 - tstep * 0.65)
            mb.box((0.0, ystep, zstep + 0.0175 + 0.08), (0.28, 0.20, 0.16), M["trunk_teal"])
            mb.finish(pos, yaw)
    elif name == "canvas_stretcher_left":
        sx, sy, sz = it["size"]
        zcut = 0.025 * tan(radians(it.get("tilt_x", 0))) + 1e-6
        for ex in (-sx * 0.46, sx * 0.46):
            mb.box((ex, 0, (sz + zcut) / 2), (0.05, 0.05, sz - zcut), M["wood_pale"])
        for ez in (0.03, sz - 0.03, sz * 0.52):
            mb.box((0, 0, ez), (sx, 0.05, 0.05), M["wood_pale"])
        for ex in (-sx * 0.16, sx * 0.16):
            mb.box((ex, 0, sz / 2), (0.035, 0.045, sz - 0.06), M["wood_pale"])
        mb.box((0, 0.012, sz / 2), (sx * 0.88, 0.012, sz * 0.92), M["canvas"])
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
    elif name == "boards_wall_left":
        sx, sy, sz = it["size"]
        tshift = tan(radians(it.get("tilt_x", 0)))
        for dx, w, h, yo in [(-0.135, 0.30, sz * 0.84, 0.02), (0.035, 0.32, sz, 0.0), (0.17, 0.24, sz * 0.74, 0.05)]:
            zcut = max(0.0, (0.0175 - yo) * tshift + 1e-6)
            mb.box((dx, yo, (h + zcut) / 2), (w, 0.035, h - zcut), M["wood_furn"])
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
    elif name == "plank_left":
        sx, sy, sz = it["size"]
        zc = sz / 2 + 0.02 * tan(radians(it.get("tilt_x", 0)))
        mb.box((0, 0, zc), (sx, 0.04, sz), M["wood_pale"])
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
    elif name == "drawer_cabinet_left":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz / 2), (sx, sy, sz), M["wood_furn"])
        mb.box((0, 0, sz + 0.02), (sx + 0.04, sy + 0.04, 0.04), M["wood_furn"])
        for k in range(2):
            zc = 0.16 + k * 0.26
            mb.box((0, sy / 2 + 0.012, zc), (sx * 0.78, 0.025, 0.20), M["wood_pale"])
            mb.cyl((0, sy / 2 + 0.04, zc), 0.022, 0.03, M["brass"], axis='y', segs=8)
        mb.finish(pos, yaw)
    elif name == "tall_chest_left":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz / 2), (sx, sy, sz), M["wood_pale"])
        mb.box((0, 0, sz * 0.86), (sx + 0.02, sy + 0.02, 0.03), M["wood_furn"])
        for cx in (-sx / 2, sx / 2):
            for cy in (-sy / 2, sy / 2):
                mb.box((cx, cy, sz - 0.03), (0.035, 0.035, 0.06), M["brass"])
        mb.finish(pos, yaw)
    elif name == "case_red_left":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz / 2), (sx * 0.95, sy * 0.95, sz * 0.9), M["trunk_red"])
        mb.box((0, 0, sz * 0.94), (sx, sy, 0.04), M["trunk_red"])
        mb.torus((0, 0, sz + 0.03), 0.045, 0.01, M["brass"], axis='x', segs=10)
        for cy in (-sy * 0.25, sy * 0.25):
            mb.box((sx * 0.49, cy, sz * 0.72), (0.02, 0.04, 0.05), M["brass"])
        mb.finish(pos, yaw)
    elif name == "flight_case_right":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz / 2), (sx * 0.94, sy * 0.94, sz * 0.94), M["black"])
        for ex in (-sx * 0.485, sx * 0.485):
            for ey in (-sy * 0.485, sy * 0.485):
                mb.box((ex, ey, sz / 2), (0.045, 0.045, sz), M["alum"])
        for ez in (sz * 0.05, sz * 0.5, sz * 0.95):
            mb.box((0, 0, ez), (sx * 0.98, sy * 0.98, 0.04), M["alum"])
        for ey in (-sy * 0.25, sy * 0.25):
            mb.box((0, sy * 0.49, sz * 0.72), (0.12, 0.03, 0.07), M["brass"])
        mb.torus((sx * 0.5 + 0.02, 0, sz * 0.70), 0.05, 0.012, M["alum"], axis='x', segs=11)
        mb.finish(pos, yaw)
    elif name == "bay_stack_chest":
        # wooden chest on the floor with a drop handle and brass latch
        sx, sy, sz = it["size"]
        mb.box((0, 0, 0.17), (sx * 0.96, sy * 0.96, 0.34), M["wood_furn"])
        mb.box((0, 0, sz - 0.04), (sx, sy, 0.08), M["wood_furn"])
        mb.box((-sx / 2 + 0.004, 0, 0.24), (0.02, 0.07, 0.05), M["brass"])
        mb.torus((-sx / 2 - 0.010, 0, 0.20), 0.032, 0.009, M["brass"], axis='x', segs=10, sides=4)
        for ey in (-sy * 0.32, sy * 0.32):
            mb.box((-sx / 2 + 0.004, ey, 0.365), (0.02, 0.05, 0.05), M["brass"])
        mb.finish(pos, yaw)
    elif name == "bay_stack_trunk":
        # dark brown leather trunk with brass latch and corner caps, stacked on the chest
        sx, sy, sz = it["size"]
        mb.box((0, 0, 0.115), (sx * 0.95, sy * 0.95, 0.23), M["leather"])
        mb.box((0, 0, sz - 0.03), (sx, sy, 0.06), M["leather"])
        for ex in (-sx * 0.475, sx * 0.475):
            for ey in (-sy * 0.475, sy * 0.475):
                mb.box((ex, ey, sz * 0.5), (0.035, 0.035, sz), M["brass"])
        mb.box((-sx / 2 + 0.002, 0, 0.14), (0.016, 0.06, 0.05), M["brass"])
        mb.finish(pos, yaw)
    elif name == "bay_stack_boxes":
        # heap of wooden boxes over a small two-drawer unit with brass knobs; the knobs and side boxes
        # are normalized so the heap footprint equals the layout size
        sx0, sy0, sz = it["size"]
        sx, sy = sx0 * (0.42 / 0.4004), sy0 * (0.34 / 0.306)
        mb.box((0, 0, 0.11), (sx * 0.9, sy * 0.9, 0.22), M["wood_furn"])
        for k in (-1, 1):
            mb.box((-sx * 0.455, k * sy * 0.21, 0.11), (0.018, sy * 0.34, 0.16), M["wood_pale"])
            mb.sphere((-sx * 0.47, k * sy * 0.21, 0.11), 0.014, M["brass"], segs=8, rings=4)
        mb.box((-0.02, 0.01, 0.28), (sx * 0.66, sy * 0.70, 0.12), M["wood_pale"])
        mb.box((0.03, -0.02, 0.39), (sx * 0.45, sy * 0.5, 0.10), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "curved_board_left":
        # pale curved wooden board with brass studs along both side edges, leaning on the stack
        pts = [(-0.12, 0.0), (-0.15, 0.14), (-0.155, 0.28), (-0.14, 0.40), (-0.10, 0.50), (-0.03, 0.58),
               (0.04, 0.64), (0.10, 0.70), (0.15, 0.78), (0.17, 0.88)]
        # lift the bottom curve point until the lowest end corner of the first beam sits on floor z 0
        fx = abs(pts[1][0] - pts[0][0]); fz = pts[1][1]
        seat = 0.0
        for _ in range(5):
            seat = 0.015 * fx / (fx * fx + (fz - seat) ** 2) ** 0.5
        pts[0] = (pts[0][0], seat + 1e-6)
        for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
            mb.beam((x0, 0, z0), (x1, 0, z1), 0.42, 0.03, M["wood_pale"])
        for (x0, z0) in pts[1:-1]:
            for ey in (-0.185, 0.185):
                mb.sphere((x0 - 0.018, ey, z0), 0.012, M["brass"], segs=8, rings=4)
        mb.finish(pos, yaw)
    elif name == "crate_left_4":
        # small slatted pale wood crate at the post foot: open top, corner posts, slatted sides and one divider
        sx, sy, sz = it["size"]
        for ex in (-sx * 0.44, sx * 0.44):
            for ey in (-sy * 0.44, sy * 0.44):
                mb.box((ex, ey, sz / 2), (0.035, 0.035, sz), M["wood_pale"])
        for k in (0.16, 0.50, 0.84):
            for ey in (-sy * 0.455, sy * 0.455):
                mb.box((0, ey, sz * k), (sx * 0.92, 0.02, 0.035), M["wood_pale"])
            for ex in (-sx * 0.455, sx * 0.455):
                mb.box((ex, 0, sz * k), (0.02, sy * 0.92, 0.035), M["wood_pale"])
        mb.box((0, 0, 0.025), (sx * 0.9, sy * 0.9, 0.03), M["wood_furn"])
        mb.box((0, 0, sz * 0.55), (0.02, sy * 0.88, sz * 0.55), M["wood_pale"])
        mb.finish(pos, yaw)
    elif name == "stave_bin_prop":
        mb.cyl((0, 0, 0.14), 0.10, 0.28, M["wood_furn"], segs=12)
        for z in (0.06, 0.22):
            mb.torus((0, 0, z), 0.105, 0.012, M["iron"], axis='z', segs=14, sides=4)
        mb.cyl((0, 0, 0.285), 0.105, 0.02, M["leather"], segs=12)
        mb.finish(pos, yaw)
    elif name == "can_oil_prop":
        mb.cyl((0, 0, 0.10), 0.10, 0.20, M["black"], segs=10)
        mb.cyl((0, 0, 0.21), 0.055, 0.04, M["black"], segs=8)
        mb.torus((-0.085, 0, 0.14), 0.06, 0.012, M["black"], axis='y', segs=10, sides=4)
        mb.beam((0.06, 0, 0.20), (0.14, 0, 0.24), 0.03, 0.025, M["black"])
        mb.finish(pos, yaw)
    elif name == "easel_left":
        # pale wood A-frame easel leaning toward -y on the left post side face: two long rails, top pivot beam,
        # low crossbars and rear kick leg; ends stop flush on the post face and the floor
        top_y = -0.240
        beam_y = -0.255
        for ex in (-0.225, 0.225):
            mb.beam((ex, 0.0, 0.007), (ex * 0.25, top_y, 1.72), 0.070, 0.05, M["wood_pale"])
        mb.beam((0, 0.24, 0.007), (0, top_y, 1.70), 0.070, 0.05, M["wood_pale"])
        mb.beam((-0.085, beam_y, 1.70), (0.085, beam_y, 1.70), 0.05, 0.060, M["wood_pale"])
        mb.beam((-0.19, -0.085, 0.55), (0.19, -0.085, 0.55), 0.04, 0.070, M["wood_pale"])
        mb.beam((-0.19, -0.085, 0.62), (0.19, -0.085, 0.62), 0.04, 0.056, M["wood_pale"])
        mb.finish(pos, yaw)
    elif name.startswith("frames"):
        sx, sy, sz = it["size"]
        if name == "frames_left":
            fmat, pmat = M["alum"], M["slate"]
        elif name in ("frames_right_b", "frames_right"):
            fmat, pmat = M["wood_furn"], M["trunk_dark"]
        else:
            fmat, pmat = M["wood_furn"], M["canvas"]
        if name == "frames_left":
            layout = [(-0.22, 0.42, sz, 0.0), (0.12, 0.36, sz * 0.86, 0.05), (0.30, 0.26, sz * 0.70, 0.10),
                      (-0.10, 0.30, 0.75, 0.10), (0.34, 0.10, 0.72, 0.15)]
        elif name == "frames_left_b":
            layout = [(-0.25, 0.24, sz, 0.0), (-0.08, 0.26, sz * 0.9, 0.07), (0.10, 0.26, sz * 0.82, 0.14), (0.27, 0.20, sz * 0.7, 0.21)]
        else:
            layout = [(-0.22, 0.42, sz, 0.0), (0.12, 0.36, sz * 0.86, 0.07), (0.30, 0.26, sz * 0.70, 0.14),
                      (-0.10, 0.30, 0.75, 0.14), (0.34, 0.10, 0.72, 0.21)]
        tshift = tan(radians(it.get("tilt_x", 0)))
        for i, (dx, w, h, yoff) in enumerate(layout):
            fm, pm = fmat, pmat
            if name == "frames_left" and i == 2:
                fm, pm = M["wood_furn"], M["canvas"]
            if name == "frames_left" and i == 3:
                fm, pm = M["wood_pale"], M["canvas"]
            if name == "frames_left" and i == 4:
                fm, pm = M["wood_pale"], M["wood_pale"]
            zc = h / 2 - (yoff - 0.025) * tshift
            if name == "frames_left":
                # flat backing board across the full outline with a raised border frame on the room side
                mb.box((dx, yoff - 0.015, zc), (w, 0.02, h), pm)
                bx, bz = w * 0.11, h * 0.08
                ry = yoff + 0.010
                mb.box((dx, ry, zc + h / 2 - bz / 2), (w, 0.03, bz), fm)
                mb.box((dx, ry, zc - h / 2 + bz / 2), (w, 0.03, bz), fm)
                mb.box((dx - w / 2 + bx / 2, ry, zc), (bx, 0.03, h - 2 * bz), fm)
                mb.box((dx + w / 2 - bx / 2, ry, zc), (bx, 0.03, h - 2 * bz), fm)
            else:
                face_y = yoff + 0.032
                mb.box((dx, yoff, zc), (w, 0.05, h), fm)
                mb.box((dx, face_y, zc), (w * 0.78, 0.02, h * 0.84), pm)
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
    elif name in ("chains_left", "chains_left_b", "chains_right_b"):
        sx, sy, sz = it["size"]
        span = sy - 0.06  # batten length less the 0.06 end overhang; size is world x, y, z
        ry = -1.0 if (pos[0] < 0 and sin(radians(yaw)) > 0) else 1.0
        # dark wooden batten with six upturned iron hooks carrying chains and lock pieces;
        # separate child pieces carry the manacles, figure-8 and horseshoe hardware
        if name == "chains_left_b":
            # two batten segments either side of the brick pilaster at y 8.225..8.575
            for cx, ln in ((-0.455, 0.63), (0.448, 0.344)):
                mb.box((cx, 0, 0.02), (ln, 0.045, 0.09), M["wood_rail"])
            hooks = [-0.71, -0.54, -0.36, -0.20, 0.336, 0.56]
        elif name == "chains_right_b":
            # single batten below the brick pilaster at y 8.225..8.575; six hooks fit between y 7.25 and 8.04
            mb.box((-0.16, 0, 0.02), (1.04, 0.045, 0.09), M["wood_rail"])
            hooks = [-0.60, -0.49, -0.37, -0.20, -0.03, 0.19]
        else:
            mb.box((0, 0, 0.02), (sy, 0.045, 0.09), M["wood_rail"])
            hooks = [-span * 0.40 + k * span * 0.16 for k in range(6)]
        for hx in hooks:
            mb.beam((hx, ry * 0.03, 0.035), (hx, ry * 0.085, 0.045), 0.03, 0.03, M["iron"])
            mb.beam((hx, ry * 0.085, 0.045), (hx, ry * 0.115, 0.08), 0.026, 0.026, M["iron"])
            mb.beam((hx, ry * 0.115, 0.08), (hx, ry * 0.105, 0.115), 0.02, 0.02, M["iron"])

        def strand(x, links, r=0.04):
            for k in range(links):
                mb.torus((x, ry * 0.05, -0.02 - k * 0.075), r, 0.011, M["iron"], axis=('x' if k % 2 else 'y'), segs=8, sides=4)
            return -0.02 - links * 0.075

        def plate(x, z, w, h, tail=0.0):
            mb.sphere((x, ry * 0.055, z), w * 0.5, M["iron"], segs=10, rings=5, scale=(1.0, 0.2, h / w))
            mb.sphere((x, ry * 0.07, z), w * 0.22, M["iron_worn"], segs=8, rings=4, scale=(1.0, 0.3, 1.6))
            if tail:
                mb.box((x, ry * 0.055, z - h * 0.5 - tail * 0.5), (0.022, 0.012, tail), M["iron"])

        if name == "chains_left":
            z0 = strand(hooks[0], 6, 0.036)
            plate(hooks[0], z0 - 0.055, 0.085, 0.075)
            plate(hooks[0] + 0.018, z0 - 0.125, 0.055, 0.11)
            z1 = strand(hooks[1], 8, 0.034)
            plate(hooks[1], z1 - 0.115, 0.10, 0.15, tail=0.09)
            z2 = strand(hooks[2], 7, 0.036)
            plate(hooks[2], z2 - 0.115, 0.11, 0.16, tail=0.10)
            z3 = strand(hooks[3], 9, 0.042)
            mb.torus((hooks[3], ry * 0.05, z3 - 0.075), 0.078, 0.018, M["iron"], axis='y', segs=16, sides=5)
            z4 = strand(hooks[4], 6, 0.032)
            mb.torus((hooks[4], ry * 0.05, z4 - 0.04), 0.045, 0.012, M["iron"], axis='y', segs=12, sides=4)
            for k in range(4):
                mb.torus((hooks[5], ry * 0.05, -0.05 - k * 0.07), 0.04, 0.011, M["iron"], axis=('x' if k % 2 else 'y'), segs=8, sides=4)
            for dxh in (-0.01, 0.05):
                mb.torus((hooks[5] + dxh, ry * 0.105, 0.02), 0.088, 0.022, M["iron"], axis='y', segs=16, sides=5)
            mb.torus((hooks[5], ry * 0.05, -0.36), 0.045, 0.012, M["iron"], axis='y', segs=12, sides=4)
        elif name == "chains_left_b":
            z0 = strand(hooks[0], 6, 0.036)
            plate(hooks[0], z0 - 0.055, 0.085, 0.075)
            plate(hooks[0] + 0.018, z0 - 0.125, 0.055, 0.11)
            z1 = strand(hooks[1], 8, 0.034)
            plate(hooks[1], z1 - 0.115, 0.10, 0.15, tail=0.09)
            z2 = strand(hooks[2], 9, 0.042)
            mb.torus((hooks[2], ry * 0.05, z2 - 0.075), 0.078, 0.018, M["iron"], axis='y', segs=16, sides=5)
            z3 = strand(hooks[3], 6, 0.032)
            mb.torus((hooks[3], ry * 0.05, z3 - 0.04), 0.045, 0.012, M["iron"], axis='y', segs=12, sides=4)
            for k in range(4):
                mb.torus((hooks[4], ry * 0.05, -0.05 - k * 0.07), 0.04, 0.011, M["iron"], axis=('x' if k % 2 else 'y'), segs=8, sides=4)
            for dxh in (-0.01, 0.05):
                mb.torus((hooks[4] + dxh, ry * 0.105, 0.02), 0.088, 0.022, M["iron"], axis='y', segs=16, sides=5)
            mb.torus((hooks[4], ry * 0.05, -0.36), 0.045, 0.012, M["iron"], axis='y', segs=12, sides=4)
            strand(hooks[5], 6, 0.036)
        else:
            z0 = strand(hooks[0], 7, 0.036)
            plate(hooks[0], z0 - 0.055, 0.085, 0.075)
            z1 = strand(hooks[1], 8, 0.034)
            plate(hooks[1], z1 - 0.115, 0.10, 0.15, tail=0.09)
            z2 = strand(hooks[2], 9, 0.042)
            plate(hooks[2], z2 - 0.115, 0.11, 0.16, tail=0.10)
            z3 = strand(hooks[3], 7, 0.038)
            mb.torus((hooks[3], ry * 0.05, z3 - 0.075), 0.078, 0.018, M["iron"], axis='y', segs=16, sides=5)
            z4 = strand(hooks[4], 6, 0.032)
            mb.torus((hooks[4], ry * 0.05, z4 - 0.04), 0.045, 0.012, M["iron"], axis='y', segs=12, sides=4)
            for k in range(4):
                mb.torus((hooks[5], ry * 0.05, -0.05 - k * 0.07), 0.04, 0.011, M["iron"], axis=('x' if k % 2 else 'y'), segs=8, sides=4)
            for dxh in (-0.01, 0.05):
                mb.torus((hooks[5] + dxh, ry * 0.105, 0.02), 0.088, 0.022, M["iron"], axis='y', segs=16, sides=5)
            mb.torus((hooks[5], ry * 0.05, -0.36), 0.045, 0.012, M["iron"], axis='y', segs=12, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("hoop"):
        # painted outer hoop: gold-yellow with red and blue painted segments, thin round section
        for a0, a1, mm in ((-0.20, 2.20, M["brass"]), (2.20, 3.10, M["trunk_red"]), (3.10, 4.70, M["brass"]),
                           (4.70, 5.70, M["canvas_blue"]), (5.70, 2 * pi - 0.20, M["brass"])):
            mb.arc_torus((0, 0, 0), 0.39, 0.016, mm, a0, a1, axis='x', segs=max(4, int((a1 - a0) * 7)), sides=6)
        # offset dark iron ring behind it, crossing the painted hoop at top and bottom
        mb.arc_torus((0.025, -0.06, 0), 0.36, 0.014, M["iron"], 0, 2 * pi, axis='x', segs=24, sides=6)
        # bent nail hook with small wire loop at the ring top
        mb.torus((0, 0, 0.415), 0.023, 0.007, M["iron"], axis='x', segs=10, sides=4)
        mb.sphere((0.055, 0, 0.465), 0.020, M["iron"], segs=8, rings=5)
        mb.beam((0.055, 0, 0.465), (-0.045, 0, 0.46), 0.026, 0.026, M["iron"])
        mb.beam((-0.045, 0, 0.46), (-0.072, 0, 0.425), 0.022, 0.022, M["iron"])
        mb.beam((-0.072, 0, 0.425), (-0.05, 0, 0.40), 0.018, 0.018, M["iron"])
        mb.finish(pos, yaw)
    elif name == "owl_hanging_right":
        # small pale grey-white owl figurine with ear tufts, perched facing local -y (left in swr)
        body = M["tin"]; wing = M["steel"]; face = M["candle"]
        mb.sphere((0, 0.006, 0.028), 0.026, body, segs=10, rings=6, scale=(0.85, 1.25, 1.0))
        mb.sphere((0, 0.020, 0.034), 0.024, wing, segs=10, rings=5, scale=(0.82, 1.05, 0.85))
        mb.sphere((0, -0.014, 0.047), 0.018, body, segs=10, rings=6, scale=(1.0, 0.95, 0.95))
        for ex in (-0.010, 0.010):
            mb.beam((ex, -0.010, 0.055), (ex * 1.45, -0.006, 0.064), 0.010, 0.012, wing)
        mb.sphere((0, -0.031, 0.048), 0.012, face, segs=8, rings=5, scale=(1.05, 0.45, 0.95))
        for ex in (-0.006, 0.006):
            mb.sphere((ex, -0.036, 0.050), 0.0032, M["black"], segs=6, rings=4)
        mb.beam((0, -0.036, 0.043), (0, -0.048, 0.039), 0.008, 0.008, M["brass"])
        for ex in (-0.010, 0.010):
            mb.box((ex, -0.010, 0.005), (0.010, 0.020, 0.010), wing)
        mb.finish(pos, yaw)
    elif name.startswith("birdcage_resting"):
        build_cage(mb, M, 0.0)
        mb.finish(pos, yaw)
    elif name.startswith("birdcage"):
        drop = it.get("drop", 1.2)
        if name == "birdcage_hanging_left_entrance":
            # short curved S-hook over the S04 wall-plate timber and a ring
            mb.beam((0.44, 0, 0.05), (0.50, 0, -0.04), 0.03, 0.03, M["iron"])
            mb.beam((0.44, 0, 0.05), (0.16, 0, 0.06), 0.03, 0.03, M["iron"])
            mb.beam((0.16, 0, 0.06), (0.03, 0, -0.01), 0.028, 0.028, M["iron"])
            mb.beam((0.03, 0, -0.01), (0.0, 0, -0.11), 0.022, 0.022, M["iron"])
            mb.torus((0, 0, -0.135), 0.028, 0.007, M["iron"], axis='y', segs=10, sides=4)
        elif name == "birdcage_hanging_right":
            # short bent-wire hook reaching to the S04 wall-plate timber
            mb.beam((-0.72, 0, 0.05), (-0.78, 0, -0.04), 0.03, 0.03, M["iron"])
            mb.beam((-0.72, 0, 0.05), (-0.36, 0, 0.10), 0.028, 0.028, M["iron"])
            mb.beam((-0.36, 0, 0.10), (-0.08, 0, 0.06), 0.026, 0.026, M["iron"])
            mb.beam((-0.08, 0, 0.06), (0.0, 0, -0.02), 0.02, 0.02, M["iron"])
            mb.beam((0.0, 0, -0.02), (0.0, 0, -drop + 0.02), 0.014, 0.014, M["iron"])
        elif name == "birdcage_hanging_left_mid":
            # link chain of oval iron links from an eye under the S22 girder down to a swivel ring
            top = -0.04
            bottom = -drop + 0.04
            mb.torus((0, 0, top), 0.028, 0.008, M["iron"], axis='y', segs=10, sides=4)
            ln = 0.072
            n = max(1, int((top - bottom) / ln))
            for k in range(n):
                zz = top - 0.045 - k * ln
                mb.torus((0, 0, zz), 0.022, 0.008, M["iron"], axis=('x' if k % 2 else 'y'), segs=10, sides=4)
            mb.torus((0, 0, -drop + 0.025), 0.032, 0.009, M["iron"], axis='y', segs=12, sides=4)
        build_cage(mb, M, -drop - 0.63)
        mb.finish(pos, yaw)
    elif name.startswith("pier_lantern"):
        # hurricane oil lantern: brass fuel base and filler cap, glass globe, X wire guard, vented brass cap, arched wire bail
        mb.cyl((0, 0, -0.175), 0.085, 0.07, M["brass"], segs=14)
        mb.torus((0, 0, -0.205), 0.085, 0.008, M["brass"], axis='z', segs=14, sides=4)
        mb.cyl((0.055, 0, -0.135), 0.018, 0.028, M["brass"], segs=8)
        mb.cyl((0, 0, -0.128), 0.05, 0.034, M["brass"], segs=12)
        mb.sphere((0, 0, -0.01), 0.072, M["glass"], segs=14, rings=8, scale=(1, 1, 1.35))
        mb.cyl((0, 0, -0.03), 0.02, 0.09, M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"], segs=8)
        mb.torus((0, 0, -0.105), 0.078, 0.006, M["iron"], axis='z', segs=14, sides=4)
        for sx in (-0.058, 0.058):
            mb.beam((sx, -0.072, -0.105), (sx, 0.072, 0.075), 0.008, 0.008, M["iron"])
            mb.beam((sx, 0.072, -0.105), (sx, -0.072, 0.075), 0.008, 0.008, M["iron"])
        mb.cyl((0, 0, 0.092), 0.072, 0.022, M["brass"], segs=12, r2=0.052)
        mb.cyl((0, 0, 0.122), 0.05, 0.04, M["brass"], segs=12)
        for a in range(4):
            ang = pi / 2 * a + pi / 4
            mb.box((0.049 * cos(ang), 0.049 * sin(ang), 0.122), (0.012, 0.022, 0.018), M["black"], rot=(0, 0, ang))
        mb.cyl((0, 0, 0.155), 0.06, 0.026, M["brass"], segs=12, r2=0.022)
        mb.sphere((0, 0, 0.172), 0.015, M["brass"], segs=8, rings=5)
        mb.arc_torus((0, 0, 0.075), 0.10, 0.007, M["iron"], 0, pi, axis='x', segs=14, sides=4)
        for ey in (-0.088, 0.088):
            mb.sphere((0, ey, 0.07), 0.012, M["brass"], segs=6, rings=4)
        # curved scroll iron bracket plate on the post face at local x +0.20
        mb.box((0.19, 0, 0.11), (0.02, 0.14, 0.24), M["iron"])
        for ey in (-0.045, 0.045):
            for ez in (0.03, 0.19):
                mb.sphere((0.171, ey, ez), 0.012, M["iron"], segs=6, rings=4)
        arm = [(0.18, 0.16), (0.18, 0.22), (0.14, 0.252), (0.09, 0.262), (0.04, 0.252), (0.0, 0.225), (0.0, 0.19), (0.018, 0.175)]
        for (x0, z0), (x1, z1) in zip(arm, arm[1:]):
            mb.beam((x0, 0, z0), (x1, 0, z1), 0.03, 0.022, M["iron"])
        mb.arc_torus((0.135, 0, 0.145), 0.055, 0.010, M["iron"], -1.2, 3.6, axis='y', segs=10, sides=4)
        mb.torus((0.0, 0, 0.205), 0.026, 0.007, M["iron"], axis='y', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name == "workbench_lamp":
        mb.cyl((0, 0, 0.012), 0.085, 0.024, M["brass"], segs=14)
        mb.cyl((0, 0, 0.032), 0.06, 0.016, M["brass"], segs=14)
        # long jointed gooseneck arm: swivel, lower arm to the elbow, upper arm to the shade
        pts = [(0, 0, 0.045), (0, 0.0, 0.10), (0, 0.018, 0.17), (0, 0.052, 0.25),
               (0, 0.098, 0.33), (0, 0.142, 0.395), (0, 0.16, 0.42)]
        for p1, p2 in zip(pts[:-1], pts[1:]):
            mb.cyl_between(p1, p2, 0.012, M["brass"], segs=8)
        mb.sphere((0, 0.0, 0.10), 0.022, M["brass"], segs=8, rings=5)
        # elbow joint with wing knob and upper arm to the shade
        mb.sphere((0, 0.16, 0.42), 0.024, M["brass"], segs=8, rings=5)
        mb.cyl((0.024, 0.16, 0.42), 0.010, 0.036, M["brass"], axis='x', segs=6)
        mb.beam((0, 0.16, 0.42), (0, 0.245, 0.365), 0.020, 0.020, M["brass"])
        # wide conical brass shade with domed cap over the bulb
        mb.cyl((0, 0.245, 0.300), 0.15, 0.115, M["brass"], segs=18, r2=0.058)
        mb.sphere((0, 0.245, 0.358), 0.062, M["brass"], segs=14, rings=6, scale=(1, 1, 0.55))
        mb.cyl((0, 0.245, 0.36), 0.020, 0.035, M["brass"], segs=8)
        mb.sphere((0, 0.245, 0.245), 0.040, M["bulb_lamp"] if M["bulb_lamp"]["_on"] else M["bulb_off"], segs=10, rings=6)
        mb.finish(pos, yaw)
    elif name.startswith("hanging_lantern") or name.startswith("door_lantern"):
        drop = it.get("drop", 0.0)
        if name.startswith("hanging"):
            chain = drop
            top = -chain
            # linked chain hanger down to the roof finial
            mb.cyl((0, 0, -chain / 2), 0.010, chain, M["iron"], segs=6)
            for i in range(max(1, int(chain / 0.14))):
                mb.torus((0, 0, -0.07 - 0.14 * i), 0.035, 0.010, M["iron"], axis=('x' if i % 2 else 'y'), segs=8, sides=4)
        else:
            top = 0.0
            mb.beam((0, 0, 0.0), (0, 0.25, 0.0), 0.03, 0.03, M["iron"])
        # tapered four-sided brass-framed lantern: straight-eaved pyramidal cap, tapered glass body
        apex = top - 0.012
        ez = top - 0.115
        ex = 0.189
        corners = ((-ex, -ex), (ex, -ex), (ex, ex), (-ex, ex))
        for k in range(4):
            c0 = (corners[k][0], corners[k][1], ez)
            c1 = (corners[(k + 1) % 4][0], corners[(k + 1) % 4][1], ez)
            mb.raw([(0, 0, apex), c0, c1], [(0, 1, 2)], M["brass"])
            mb.beam(c0, c1, 0.018, 0.020, M["brass"])
            mb.beam((0, 0, apex), (c0[0] * 0.94, c0[1] * 0.94, ez + 0.006), 0.020, 0.020, M["brass"])
        mb.torus((0, 0, top + 0.0335), 0.022, 0.007, M["brass"], axis='y', segs=10, sides=4)
        mb.cyl((0, 0, top - 0.002), 0.030, 0.030, M["brass"], segs=8)
        mb.box((0, 0, top - 0.135), (0.31, 0.31, 0.03), M["brass"])
        for cx in (-0.145, 0.145):
            for cy in (-0.145, 0.145):
                mb.beam((cx * 1.02, cy * 1.02, top - 0.155), (cx * 0.74, cy * 0.74, top - 0.480), 0.022, 0.022, M["brass"])
        gt, gb = 0.145, 0.105
        gz_top, gz_bot = top - 0.180, top - 0.470
        gpts = []
        for gz, hw in ((gz_top, gt), (gz_bot, gb)):
            gpts += [(-hw, -hw, gz), (hw, -hw, gz), (hw, hw, gz), (-hw, hw, gz)]
        gm = M["glass_work"] if name == "hanging_lantern_work" else M["glass"]
        bm = M["bulb_work"] if name == "hanging_lantern_work" else (M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"])
        mb.raw(gpts, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], gm)
        for zz, hw in ((top - 0.175, 0.151), (top - 0.330, 0.125), (top - 0.485, 0.110)):
            for sgn in (-1, 1):
                mb.beam((sgn * hw, -hw, zz), (sgn * hw, hw, zz), 0.018, 0.018, M["brass"])
                mb.beam((-hw, sgn * hw, zz), (hw, sgn * hw, zz), 0.018, 0.018, M["brass"])
        mb.box((0, 0, top - 0.485), (0.27, 0.27, 0.035), M["brass"])
        mb.cyl((0, 0, top - 0.34), 0.018, 0.09, bm, segs=8)
        mb.box((0, 0, top - 0.535), (0.10, 0.10, 0.05), M["brass"])
        mb.sphere((0, 0, top - 0.575), 0.035, M["brass"], segs=8, rings=5)
        mb.finish(pos, yaw)
    elif name.startswith("wall_shelf"):
        sx, sy, sz = it["size"]
        # steel angle-frame shelf: rear posts sit flush on the wall inner face at local x +0.015;
        # boards, rails and front posts project sx toward the room (-x local)
        be = 0.015
        fe = be - sx
        for px in (be - 0.0225, fe + 0.0225):
            for py in (-sy / 2 + 0.0225, sy / 2 - 0.0225):
                mb.box((px, py, sz / 2), (0.045, 0.045, sz), M["steel_grey"])
        levels = [0.12, 0.55, 0.98, 1.41]
        for lz in levels:
            mb.box((be - sx / 2, 0, lz), (sx - 0.02, sy - 0.045, 0.04), M["steel_grey"])
            for py in (-sy / 2 + 0.015, sy / 2 - 0.015):
                mb.box((be - sx / 2, py, lz + 0.025), (sx - 0.02, 0.03, 0.05), M["steel_grey"])
                for px in (be - 0.0225, fe + 0.0225):
                    mb.box((px, py - (0.026 if py > 0 else -0.026), lz + 0.03), (0.03, 0.018, 0.03), M["tin"])
        mb.finish(pos, yaw)
    elif name.startswith(("rope_coil", "rope_floor")):
        for i, (r, z) in enumerate([(0.17, 0.025), (0.155, 0.06), (0.135, 0.095)]):
            mb.torus((0.01 * (i - 1), -0.01 * i, z), r, 0.026, M["rope"], axis='z', segs=14, sides=5)
        if name == "rope_coil_right":
            for r, z, dx, dy in ((0.120, 0.043, -0.005, 0.004), (0.110, 0.078, 0.006, -0.008)):
                mb.torus((dx, dy, z), r, 0.026, M["rope"], axis='z', segs=14, sides=5)
            # tail leaves the top coil, crosses the crate front-left (+x,+y local) corner and drops to a floor loop
            p_leave = (0.10, 0.08, 0.025)
            p_edge = (0.30, 0.23, 0.025)
            p_drop = (0.34, 0.27, -0.25)
            p_floor = (0.36, 0.28, -0.474)
            lx0, ly0 = 0.62, 0.48
            mb.beam((0.03, 0.02, 0.03), p_leave, 0.05, 0.05, M["rope"])
            mb.beam(p_leave, p_edge, 0.05, 0.05, M["rope"])
            mb.beam(p_edge, p_drop, 0.05, 0.05, M["rope"])
            mb.beam(p_drop, p_floor, 0.05, 0.05, M["rope"])
            mb.beam(p_floor, (lx0 - 0.19, ly0 - 0.02, -0.474), 0.05, 0.05, M["rope"])
            for r, z, dx, dy in ((0.20, -0.474, 0.0, 0.0), (0.165, -0.44, -0.02, 0.03), (0.13, -0.406, 0.01, -0.01), (0.148, -0.457, 0.02, 0.01)):
                mb.torus((lx0 + dx, ly0 + dy, z), r, 0.026, M["rope"], axis='z', segs=14, sides=5)
        else:
            mb.beam((0.16, 0.02, 0.03), (0.3, 0.1, 0.02), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name.startswith("chains_floor"):
        for i in range(3):
            mb.torus((0.06 * (i - 1), 0.03 * i, 0.025 + 0.01 * i), 0.11 - 0.015 * i, 0.022, M["iron"], axis='z', segs=12, sides=5)
        zb = 0.004994 if name == "chains_floor_left" else (0.004993 if name == "chains_floor_right" else 0.0)
        mb.beam((0.12, 0.02, 0.02 + zb), (0.28, 0.12, 0.015 + zb), 0.04, 0.04, M["iron"])
        mb.finish(pos, yaw)
    elif name.startswith("hooks_wall"):
        ry = -1.0 if (pos[0] < 0 and sin(radians(yaw)) > 0) else 1.0
        # dark wooden batten with six upturned iron hooks at 0.072 m pitch;
        # the strands and their lock hardware are separate child pieces
        mb.box((0, 0, 0), (0.5, 0.045, 0.09), M["wood_rail"])
        for k in range(6):
            x = -0.18 + k * 0.072
            mb.beam((x, ry * 0.03, 0.015), (x, ry * 0.085, 0.03), 0.03, 0.03, M["iron"])
            mb.beam((x, ry * 0.085, 0.03), (x, ry * 0.115, 0.065), 0.026, 0.026, M["iron"])
            mb.beam((x, ry * 0.115, 0.065), (x, ry * 0.105, 0.10), 0.02, 0.02, M["iron"])
        mb.finish(pos, yaw)
    elif name == "open_flat_case":
        # small open flat hinged case with a red bowl inside
        mb.box((0, -0.09, 0.03), (0.36, 0.16, 0.06), M["leather"])
        mb.box((0, -0.09, 0.062), (0.30, 0.12, 0.012), M["velvet_dark"])
        mb.box((0, 0.08, 0.0275), (0.36, 0.16, 0.036), M["leather"], rot=(0.12, 0, 0))
        mb.box((0, 0.08, 0.0475), (0.30, 0.12, 0.012), M["trunk_red"], rot=(0.12, 0, 0))
        mb.cyl((-0.03, -0.09, 0.075), 0.065, 0.035, M["velvet_red"], segs=12, r2=0.085)
        mb.box((0.055, -0.172, 0.035), (0.05, 0.02, 0.035), M["brass"])
        mb.finish(pos, yaw)
    elif name == "side_table_ladder":
        # light wood ladder leaning on the right wall behind the side table, 1.22 tall, feet seated on the floor
        sx, sy, sz = it["size"]
        off = 0.2126 * sz
        z0 = 0.0063
        for ey in (-0.22, 0.22):
            mb.beam((0.0, ey, z0), (-off, ey, sz + z0), 0.05, 0.06, M["wood_pale"])
        for rz in (0.36, 0.68, 1.00):
            rx = -off * rz / sz
            mb.box((rx, 0, rz + z0), (0.04, 0.44, 0.05), M["wood_pale"])
        mb.finish(pos, yaw)
    elif name in ("side_table_panel", "side_table_board"):
        # leaning panel/board: feet on floor, top back edge on the right wall; slate face on the room-side (-y local) face
        sx, sy, sz = it["size"]
        tilt = it.get("tilt_x", -12)
        a = radians(-tilt)
        dz = (sy / 2) * tan(a)
        mb.box((0, 0.006, sz / 2 + dz), (sx, sy - 0.012, sz), M["wood_furn"])
        face = M["slate"] if name == "side_table_panel" else M["wood_furn"]
        mb.box((0, -(sy * 0.5 - 0.006), sz / 2 + dz), (sx * 0.80, 0.012, sz * 0.86), face)
        ox = dz * sin(a)
        mb.finish((pos[0] + ox, pos[1], pos[2]), yaw, tilt_x=tilt)
    elif name == "floor_strap_pile":
        # folded dark iron frame spanning about 0.70 m: two crossed bars per layer,
        # three pale leather straps across the top and a small wheel knob at the end
        for a, ln in ((22, 0.925), (-22, 0.925)):
            mb.box((0, 0, 0.018), (0.0625, ln, 0.032), M["iron"], rot=(0, 0, radians(a)))
        for a, ln in ((22, 0.775), (-22, 0.775)):
            mb.box((0, 0, 0.050), (0.05, ln, 0.028), M["iron"], rot=(0, 0, radians(a)))
        for k in (-1, 0, 1):
            mb.box((k * 0.10625, 0, 0.075), (0.045, 0.525, 0.012), M["leather_pale"], rot=(0, 0, radians(-22)))
            mb.box((k * 0.10625, 0, 0.082), (0.0275, 0.0375, 0.008), M["brass"], rot=(0, 0, radians(-22)))
        mb.cyl((0.3375, 0.0, 0.074), 0.042, 0.0325, M["iron"], axis='x', segs=12)
        mb.cyl((0.3575, 0.0, 0.074), 0.016, 0.0425, M["brass"], axis='x', segs=8)
        mb.beam((0.195, 0.230, 0.074), (0.350, 0.0, 0.074), 0.030, 0.025, M["iron"])
        mb.finish(pos, yaw)
    elif name == "trestle_right":
        # leaning wooden ladder trestle with two rails, top batten and hanging rope
        for ey in (-0.22, 0.22):
            mb.beam((0.0, ey, 0.003232), (-0.1851486, ey, 2.0), 0.05, 0.07, M["wood_furn"])
        mb.box((-0.195, 0, 1.90), (0.05, 0.48, 0.08), M["wood_furn"])
        for rz, rx in ((1.45, -0.141), (1.78, -0.174)):
            mb.box((rx, 0, rz), (0.04, 0.44, 0.05), M["wood_furn"])
        # twisted rope hanging from the top batten in front of the rungs into a hanging loop below the lower rung
        def rope_axis(u):
            if u < 0.12:
                f = u / 0.12
                return (-0.150 + 0.060 * f, 1.886 + (1.790 - 1.886) * f)
            f = (u - 0.12) / 0.88
            return (-0.090, 1.790 + (1.145 - 1.790) * f)
        n = 24
        for phase in (0.0, pi):
            prev = None
            for k in range(n + 1):
                u = k / n
                ax, az = rope_axis(u)
                phi = 2 * pi * 5 * u + phase
                pt = (ax + 0.012 * cos(phi), 0.012 * sin(phi), az)
                if prev is not None:
                    mb.cyl_between(prev, pt, 0.014, M["rope"], segs=6)
                prev = pt
        mb.torus((-0.090, 0.0, 1.070), 0.057, 0.020, M["rope"], axis='y', segs=12, sides=5)
        mb.finish(pos, yaw)
    elif name == "boards_right":
        # two boards leaning on the right wall beside the box on stand
        for ey, h, bw, mat in ((-0.13, 1.15, 0.26, M["wood_pale"]), (0.13, 0.95, 0.22, M["wood_furn"])):
            mb.box((-0.08 + h * 0.5 * 0.0872, ey, h * 0.5), (0.04, bw, h), mat, rot=(0, -0.0872, 0))
        mb.finish(pos, yaw)
    elif name == "planks_right":
        # three tall dark planks leaning on the right wall stage-side of the entrance shelf; top back edges on wall x -7.0
        t = 0.04
        for ey, w, h, lean, mname in ((-0.17, 0.28, 2.00, 7.0, "wood_furn"), (0.0, 0.24, 1.82, 6.0, "trunk_dark"), (0.21, 0.20, 1.64, 5.0, "wood_furn")):
            a = radians(lean)
            cx = (-7.0 - pos[0]) + (t / 2) * cos(a) + (h / 2) * sin(a)
            cz = (t / 2) * sin(a) + (h / 2) * cos(a)
            mb.box((cx, ey, cz), (t, w, h), M[mname], rot=(0, -a, 0))
        mb.finish(pos, yaw)
    elif name == "box_on_stand":
        # black lacquered box with a brass-framed panel on a four-legged stand
        for ex in (-0.13, 0.13):
            for ey in (-0.21, 0.21):
                mb.beam((ex * 1.15, ey * 1.15, 0.001669), (ex, ey, 0.50), 0.045, 0.045, M["black"])
        for ey in (-0.21, 0.21):
            mb.box((0, ey, 0.20), (0.30, 0.04, 0.04), M["black"])
        mb.box((0, 0, 0.20), (0.04, 0.46, 0.04), M["black"])
        mb.box((0, 0, 0.50), (0.36, 0.56, 0.04), M["black"])
        mb.box((0, 0, 0.74), (0.36, 0.56, 0.44), M["black"])
        mb.box((-0.186, 0, 0.74), (0.02, 0.26, 0.28), M["brass"])
        mb.box((-0.194, 0, 0.74), (0.02, 0.18, 0.20), M["leather"])
        # curved brass carry handle on the +y side face with two mounts
        mb.arc_torus((0, 0.286, 0.70), 0.075, 0.012, M["brass"], 0, pi, axis='y', segs=10, sides=4)
        for hx in (-0.075, 0.075):
            mb.box((hx, 0.282, 0.70), (0.024, 0.014, 0.032), M["brass"])
        mb.finish(pos, yaw)
    elif name == "diamond_box":
        # 4 thin black square legs with straight horizontal stretchers at z 0.40
        for sx in (-1, 1):
            for sy in (-1, 1):
                mb.box((sx * 0.2, sy * 0.15, 0.45), (0.04, 0.04, 0.9), M["black"])
        for sy in (-1, 1):
            mb.box((0, sy * 0.15, 0.40), (0.44, 0.035, 0.035), M["black"])
        for sx in (-1, 1):
            mb.box((sx * 0.2, 0, 0.40), (0.035, 0.34, 0.035), M["black"])
        mb.box((0, 0, 0.92), (0.5, 0.4, 0.04), M["black"])
        # brown leather-covered box with brass corner protectors and vertical edge strips
        mb.box((0, 0, 1.23), (0.5, 0.4, 0.58), M["leather"])
        for sx in (-1, 1):
            for sy in (-1, 1):
                mb.box((sx * 0.24, sy * 0.19, 1.23), (0.022, 0.022, 0.56), M["brass"])
                for zc in (0.96, 1.50):
                    mb.box((sx * 0.238, sy * 0.188, zc), (0.05, 0.05, 0.05), M["brass"])
        for zc in (0.95, 1.51):
            mb.box((0, 0.197, zc), (0.5, 0.014, 0.03), M["brass"])
        # flat brass diamond outline inlay round a black diamond on the front face
        mb.box((0, 0.202, 1.23), (0.24, 0.008, 0.24), M["brass"], rot=(0, pi / 4, 0))
        mb.box((0, 0.206, 1.23), (0.16, 0.008, 0.16), M["black"], rot=(0, pi / 4, 0))
        # cream paper scroll with a dark tie leaning on the box top toward the back-left
        p1 = (-0.14, 0.08, 1.55); p2 = (0.01, -0.03, 1.766)
        mb.cyl_between(p1, p2, 0.05, M["paper"], segs=10)
        d = (Vector(p2) - Vector(p1)).normalized()
        mp = (Vector(p1) + Vector(p2)) / 2
        mb.cyl_between(tuple(mp - d * 0.015), tuple(mp + d * 0.015), 0.056, M["leather"], segs=10)
        mb.finish(pos, yaw)
    elif name == "diamond_side_panel":
        # rounded/spade pointed-oval board leaning against the diamond box stand
        lean = 0.22
        R = Euler((lean, 0, 0)).to_matrix()
        def board(half_w, thick, yoff, m):
            # rounded shouldered arched top over straight sides and an ogee-pointed foot
            W = 0.90 * half_w
            RA = 0.62 * half_w
            z_s, z_a = 0.70, 0.845
            right = []
            for k in range(7):
                z = 0.22 * k / 6
                right.append((W * (sin(pi / 2 * z / 0.22) ** 0.65), z))
            for k in range(1, 9):
                right.append((W, 0.22 + 0.48 * k / 8))
            for k in range(1, 7):
                z = z_s + (z_a - z_s) * k / 6
                u = (z_a - z) / (z_a - z_s)
                right.append((W - (W - RA) * (max(0.0, 1 - u * u) ** 0.5), z))
            for k in range(1, 9):
                z = z_a + (1.00 - z_a) * k / 8
                right.append(((max(0.0, RA * RA - (z - z_a) ** 2) ** 0.5), z))
            outline = right + [(-w, z) for (w, z) in reversed(right[:-1])]
            n2 = len(outline)
            verts = []
            for side in (-1, 1):
                for (x, z) in outline:
                    p = R @ Vector((x, yoff + side * thick / 2, z))
                    verts.append((p.x, p.y, p.z))
            faces = []
            faces.append(tuple(range(n2 - 1, -1, -1)))
            faces.append(tuple(range(n2, 2 * n2)))
            for i in range(n2):
                j = (i + 1) % n2
                faces.append((i, j, n2 + j, n2 + i))
            mb.raw(verts, faces, m)
        def tp(x, z, y=0.032):
            p = R @ Vector((x, y, z))
            return (p.x, p.y, p.z)
        board(0.25, 0.04, 0.0, M["wood_furn"])
        board(0.222, 0.008, 0.024, M["tin"])
        board(0.21, 0.016, 0.022, M["trunk_red"])
        # brass scrollwork inlays on the red face
        mb.beam(tp(0, 0.30), tp(0, 0.86), 0.018, 0.014, M["brass"])
        for sx in (-1, 1):
            mb.beam(tp(0, 0.72), tp(sx * 0.14, 0.80), 0.018, 0.014, M["brass"])
            mb.beam(tp(sx * 0.14, 0.80), tp(sx * 0.17, 0.68), 0.018, 0.014, M["brass"])
            mb.beam(tp(sx * 0.17, 0.68), tp(sx * 0.10, 0.62), 0.018, 0.014, M["brass"])
            mb.beam(tp(0, 0.70), tp(sx * 0.12, 0.54), 0.018, 0.014, M["brass"])
            mb.beam(tp(sx * 0.12, 0.54), tp(sx * 0.08, 0.44), 0.018, 0.014, M["brass"])
        mb.beam(tp(0, 1.00), tp(0, 1.080), 0.035, 0.016, M["brass"])
        for sx in (-1, 1):
            mb.beam(tp(0, 1.02), tp(sx * 0.07, 1.06), 0.022, 0.014, M["brass"])
        mb.finish(pos, yaw)
    elif name == "side_table":
        sx, sy, sz = it.get("build_size", it["size"])
        mb.box((0, 0, sz - 0.04), (sx, sy, 0.08), M["wood_furn"])
        for ex in (-sx / 2 + 0.06, sx / 2 - 0.06):
            for ey in (-sy / 2 + 0.08, sy / 2 - 0.08):
                mb.box((ex, ey, (sz - 0.08) / 2), (0.07, 0.07, sz - 0.08), M["wood_furn"])
        # apron with a drawer front and brass knob on the room face (+x)
        mb.box((0, 0, sz - 0.12), (sx - 0.08, sy - 0.14, 0.10), M["wood_furn"])
        mb.box((sx / 2 - 0.035, 0.16, sz - 0.12), (0.025, 0.44, 0.085), M["wood_furn"])
        mb.box((sx / 2 - 0.020, 0.16, sz - 0.12), (0.02, 0.38, 0.065), M["wood_furn"])
        mb.sphere((sx / 2 - 0.005, 0.16, sz - 0.12), 0.018, M["brass"], segs=8, rings=5)
        # wooden casket: slatted dark sides, half-round arched lid and two wire bail handles
        cx, cy, zb = -0.04, 0.18, sz
        mb.box((cx, cy, zb + 0.10), (0.28, 0.40, 0.20), M["wood_furn"])
        for k in range(5):
            mb.box((cx - 0.142, cy - 0.16 + k * 0.08, zb + 0.10), (0.012, 0.016, 0.19), M["trunk_dark"])
            mb.box((cx + 0.142, cy - 0.16 + k * 0.08, zb + 0.10), (0.012, 0.016, 0.19), M["trunk_dark"])
        mb.cyl((cx, cy, zb + 0.20), 0.20, 0.28, M["wood_furn"], axis='x', segs=14)
        for hy in (-0.11, 0.11):
            mb.torus((cx, cy + hy, zb + 0.245), 0.035, 0.007, M["tin"], axis='y', segs=10, sides=4)
            mb.sphere((cx, cy + hy, zb + 0.215), 0.012, M["tin"], segs=6, rings=4)
        # printed papers, dark bottle with pale band, two flat grey metal items
        mb.box((0.09, -0.36, sz + 0.02), (0.26, 0.30, 0.04), M["paper"])
        mb.box((0.10, -0.38, sz + 0.055), (0.22, 0.24, 0.03), M["paper"], rot=(0, 0, 0.09))
        mb.cyl((0.24, -0.05, sz + 0.10), 0.035, 0.20, M["black"], segs=8)
        mb.cyl((0.24, -0.05, sz + 0.15), 0.037, 0.025, M["brass"], segs=8)
        mb.box((0.20, 0.28, sz + 0.015), (0.13, 0.05, 0.03), M["tin"])
        mb.box((0.19, 0.20, sz + 0.015), (0.10, 0.045, 0.03), M["tin"])
        mb.finish(pos, yaw)
    elif name == "prop_table_frame":
        # weathered brown wooden frame leaning at the prop table's left front: two side stiles, a curved arched
        # top rail, mid and low cross rails and turned bulges on the stiles; local x is width,
        # local y thickness and local z height before the tilt toward the table
        z0 = 0.0056
        w = 0.18
        for ex in (-w + 0.0225, w - 0.0225):
            mb.beam((ex, 0, z0), (ex, 0, z0 + 0.98), 0.045, 0.045, M["wood_weathered"])
            mb.sphere((ex, 0, z0 + 0.46), 0.022, M["wood_weathered"], segs=8, rings=5, scale=(1.0, 1.0, 2.2))
        arc = [(-w + 0.0225, 0.98), (-0.125, 1.065), (-0.065, 1.125), (0.0, 1.15),
               (0.065, 1.125), (0.125, 1.065), (w - 0.0225, 0.98)]
        for (x0, zz0), (x1, zz1) in zip(arc, arc[1:]):
            mb.beam((x0, 0, z0 + zz0), (x1, 0, z0 + zz1), 0.040, 0.040, M["wood_weathered"])
        for cz in (0.22, 0.62):
            mb.beam((-w + 0.03, 0, z0 + cz), (w - 0.03, 0, z0 + cz), 0.035, 0.035, M["wood_weathered"])
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 14))
    elif name == "prop_table":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz - 0.04), (sx, sy, 0.08), M["wood_furn"])
        for ex in (-sx / 2 + 0.06, sx / 2 - 0.06):
            for ey in (-sy / 2 + 0.08, sy / 2 - 0.08):
                mb.box((ex, ey, (sz - 0.08) / 2), (0.07, 0.07, sz - 0.08), M["wood_furn"])
        # apron rails on all four faces between the legs, no lower shelf; room face carries one small round wooden knob near the right end
        mb.box((-sx * 0.44, 0, sz - 0.16), (0.03, sy - 0.16, 0.16), M["wood_furn"])
        mb.sphere((-sx * 0.44 - 0.030, -sy * 0.5 + 0.14, sz - 0.16), 0.018, M["wood_furn"], segs=8, rings=5)
        mb.box((sx * 0.44, 0, sz - 0.16), (0.03, sy - 0.16, 0.16), M["wood_furn"])
        for ey in (-sy * 0.46, sy * 0.46):
            mb.box((0, ey, sz - 0.16), (sx - 0.16, 0.03, 0.16), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "arch_lantern":
        # flat grey steel base plate, flat-topped dark green-black case with 4-pane divisions on all four faces,
        # arched gothic tracery on the room face (-x), wire ring handle on top
        mb.box((0, 0, 0.02), (0.40, 0.30, 0.04), M["steel_grey"])
        mb.box((0, 0, 0.26), (0.34, 0.26, 0.44), M["trunk_dark"])
        mb.box((0, 0, 0.485), (0.36, 0.28, 0.02), M["trunk_dark"])
        mb.torus((0, 0, 0.535), 0.048, 0.008, M["iron"], axis='x', segs=14, sides=4)
        mb.box((0, 0, 0.49), (0.03, 0.05, 0.012), M["iron"])
        # 4-pane side division (2x2) on the two narrow end faces (y +/-0.13): dark brown fields,
        # slim brass outer borders, central vertical mullion and horizontal transom
        for sy_f in (-1, 1):
            fy = sy_f * 0.136
            for px in (-0.085, 0.085):
                for pz in (0.155, 0.275):
                    mb.box((px, sy_f * 0.131, pz), (0.080, 0.008, 0.110), M["wood_furn"])
            for px in (-0.170, 0.170):
                mb.box((px, fy, 0.26), (0.014, 0.012, 0.42), M["brass"])
            for pz in (0.060, 0.460):
                mb.box((0, fy, pz), (0.340, 0.012, 0.014), M["brass"])
            mb.box((0, fy, 0.215), (0.340, 0.012, 0.012), M["brass"])
            mb.box((0, fy, 0.260), (0.014, 0.012, 0.400), M["brass"])
        # matching 2x2 four-pane division on the back face (+x)
        fx_back = 0.172
        for py in (-0.085, 0.085):
            for pz in (0.155, 0.275):
                mb.box((0.167, py, pz), (0.008, 0.080, 0.110), M["wood_furn"])
        for py in (-0.125, 0.125):
            mb.box((fx_back + 0.004, py, 0.26), (0.012, 0.014, 0.42), M["brass"])
        for pz in (0.060, 0.460):
            mb.box((fx_back + 0.004, 0, pz), (0.012, 0.270, 0.014), M["brass"])
        mb.box((fx_back + 0.004, 0, 0.215), (0.012, 0.270, 0.012), M["brass"])
        mb.box((fx_back + 0.004, 0, 0.260), (0.012, 0.014, 0.400), M["brass"])
        # arched gothic tracery panel on the room face (-x): outer arch, central keyhole niche, 2x2 side panes
        fx = -0.172
        mb.box((fx, 0, 0.255), (0.010, 0.29, 0.42), M["wood_furn"])
        mb.box((fx - 0.004, 0, 0.25), (0.010, 0.27, 0.40), M["trunk_dark"])
        for sy in (-0.135, 0.135):
            mb.box((fx - 0.008, sy, 0.19), (0.012, 0.018, 0.30), M["brass"])
        for k in range(8):
            t0 = pi * k / 8
            t1 = pi * (k + 1) / 8
            mb.beam((fx - 0.008, -0.135 * cos(t0), 0.34 + 0.135 * sin(t0)), (fx - 0.008, -0.135 * cos(t1), 0.34 + 0.135 * sin(t1)), 0.020, 0.012, M["brass"])
        # central round-arched keyhole niche with brass border, centre strip and small knob
        mb.box((fx - 0.010, 0, 0.185), (0.010, 0.060, 0.12), M["black"])
        mb.cyl((fx - 0.010, 0, 0.245), 0.030, 0.010, M["black"], axis='x', segs=10)
        for sy in (-0.040, 0.040):
            mb.box((fx - 0.011, sy, 0.155), (0.012, 0.012, 0.13), M["brass"])
        mb.arc_torus((fx - 0.011, 0, 0.245), 0.040, 0.006, M["brass"], 0, pi, axis='x', segs=8, sides=4)
        mb.box((fx - 0.014, 0, 0.19), (0.012, 0.018, 0.14), M["brass"])
        mb.sphere((fx - 0.022, 0, 0.20), 0.012, M["brass"], segs=8, rings=4)
        # two stacked brass-framed rectangular panes each side (2x2) over dark brown fields
        for sy in (-1, 1):
            for pz in (0.155, 0.275):
                mb.box((fx - 0.010, sy * 0.090, pz), (0.010, 0.070, 0.100), M["brass"])
                mb.box((fx - 0.014, sy * 0.090, pz), (0.008, 0.052, 0.082), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name.startswith("chair_left"):
        mb.box((0, 0, 0.46), (0.44, 0.42, 0.045), M["wood_furn"])
        for ex in (-0.19, 0.19):
            # turned front legs, rear stiles rising to the crest
            mb.cyl((ex, 0.17, 0.23), 0.024, 0.46, M["wood_furn"], segs=10)
            mb.sphere((ex, 0.17, 0.31), 0.030, M["wood_furn"], segs=8, rings=5)
            mb.box((ex, -0.19, 0.43), (0.038, 0.038, 0.86), M["wood_furn"])
            # curved arm from the rear stile down to a front arm post
            mb.beam((ex, -0.19, 0.66), (ex, -0.02, 0.70), 0.035, 0.032, M["wood_furn"])
            mb.beam((ex, -0.02, 0.70), (ex, 0.17, 0.62), 0.035, 0.032, M["wood_furn"])
            mb.cyl((ex, 0.17, 0.55), 0.017, 0.17, M["wood_furn"], segs=8)
            # side stretcher
            mb.box((ex, 0.0, 0.18), (0.026, 0.36, 0.026), M["wood_furn"])
        mb.box((0, 0.0, 0.20), (0.40, 0.026, 0.026), M["wood_furn"])
        # curved crest rail with centre boss and three spindles
        mb.beam((-0.22, -0.19, 0.86), (0.0, -0.19, 0.91), 0.045, 0.055, M["wood_furn"])
        mb.beam((0.0, -0.19, 0.91), (0.22, -0.19, 0.86), 0.045, 0.055, M["wood_furn"])
        mb.sphere((0, -0.19, 0.915), 0.036, M["wood_furn"], segs=8, rings=5)
        for ex in (-0.11, 0.0, 0.11):
            mb.cyl((ex, -0.19, 0.67), 0.013, 0.38, M["wood_furn"], segs=6)
            mb.sphere((ex, -0.19, 0.60), 0.020, M["wood_furn"], segs=8, rings=4)
        mb.finish(pos, yaw)
    elif name.startswith("stool"):
        mb.cyl((0, 0, 0.545), 0.20, 0.05, M["wood_furn"], segs=16)
        mb.cyl((0, 0, 0.51), 0.165, 0.02, M["wood_furn"], segs=16)
        for sx in (-1, 1):
            for sy in (-1, 1):
                mb.beam((sx * 0.12, sy * 0.12, 0.50), (sx * 0.17, sy * 0.17, 0.003), 0.04, 0.04, M["wood_furn"])
        for sy in (-1, 1):
            mb.box((0, sy * 0.146, 0.21), (0.30, 0.026, 0.026), M["wood_furn"])
        mb.box((0, 0, 0.21), (0.026, 0.30, 0.026), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "entrance_chest_table":
        sx, sy, sz = it["size"]
        # dark wood table: top, apron with drawer and brass knob on the room face (+x), lower shelf, square legs
        mb.box((0, 0, sz - 0.03), (sx, sy, 0.06), M["wood_furn"])
        mb.box((0, 0, sz - 0.11), (sx - 0.08, sy - 0.14, 0.10), M["wood_furn"])
        mb.box((sx / 2 - 0.035, 0.14, sz - 0.11), (0.025, 0.36, 0.085), M["wood_furn"])
        mb.box((sx / 2 - 0.020, 0.14, sz - 0.11), (0.02, 0.30, 0.062), M["wood_furn"])
        mb.sphere((sx / 2 - 0.005, 0.14, sz - 0.11), 0.018, M["brass"], segs=8, rings=5)
        mb.box((0, 0, 0.22), (sx - 0.08, sy - 0.14, 0.04), M["wood_furn"])
        for ex in (-sx / 2 + 0.045, sx / 2 - 0.045):
            for ey in (-sy / 2 + 0.06, sy / 2 - 0.06):
                mb.box((ex, ey, (sz - 0.06) / 2), (0.055, 0.055, sz - 0.06), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "entrance_chest_table_trunk":
        # flat dark leather trunk on the room side of the table top: two brass latches and centre drop handle
        mb.box((0, 0, 0), (0.22, 0.62, 0.20), M["leather"])
        mb.box((0, 0, 0.085), (0.22, 0.62, 0.03), M["leather"])
        for ly in (-0.24, 0.24):
            mb.box((0.115, ly, 0.05), (0.02, 0.05, 0.05), M["brass"])
        mb.torus((0.118, 0, 0), 0.045, 0.010, M["brass"], axis='x', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name == "entrance_chest_table_chest":
        # open chest toward the wall side: raised lid with a brown wood inner face and dark lining
        mb.box((0.02, 0, -0.193), (0.22, 0.56, 0.14), M["leather"])
        mb.box((0.02, 0, -0.131), (0.19, 0.52, 0.018), M["trunk_dark"])
        for ly in (-0.23, 0.23):
            mb.box((0.133, ly, -0.148), (0.016, 0.04, 0.04), M["brass"])
        mb.torus((0.149, 0, -0.163), 0.035, 0.009, M["brass"], axis='x', segs=10, sides=4)
        mb.box((-0.08, 0, 0.072), (0.04, 0.56, 0.38), M["leather"], rot=(0, -0.16, 0))
        mb.box((-0.053, 0, 0.072), (0.014, 0.50, 0.32), M["wood_furn"], rot=(0, -0.16, 0))
        mb.finish(pos, yaw)
    elif name == "pulley_right":
        # thick rope from the rafter down to the block
        mb.cyl((0, 0, -0.37), 0.018, 0.74, M["rope"], segs=8)
        # timber sheave block: two cheeks, top and bottom spacers, grooved sheave wheel
        for sx in (-1, 1):
            mb.box((sx * 0.048, 0, -0.90), (0.036, 0.17, 0.32), M["wood_furn"])
        for zc in (-0.755, -1.045):
            mb.box((0, 0, zc), (0.06, 0.15, 0.03), M["wood_furn"])
        for sx in (-1, 1):
            mb.cyl((sx * 0.016, 0, -0.90), 0.105, 0.014, M["wood_furn"], axis='x', segs=16)
        mb.cyl((0, 0, -0.90), 0.085, 0.034, M["wood_furn"], axis='x', segs=16)
        # iron band around the block and axle pin through the cheeks
        for zc in (-0.78, -1.02):
            mb.box((0, 0, zc), (0.122, 0.178, 0.028), M["iron"])
        mb.cyl((0, 0, -0.90), 0.018, 0.15, M["iron"], axis='x', segs=8)
        # thick rope loop through the block ending in a hook just under the block
        mb.cyl((0, -0.078, -0.99), 0.018, 0.18, M["rope"], segs=8)
        mb.cyl((0, 0.078, -0.99), 0.018, 0.18, M["rope"], segs=8)
        mb.arc_torus((0, 0, -1.08), 0.078, 0.018, M["rope"], pi, 2 * pi, axis='x', segs=10, sides=6)
        mb.cyl((0, 0, -1.165), 0.012, 0.03, M["iron"], segs=6)
        mb.arc_torus((0, -0.028, -1.205), 0.032, 0.010, M["iron"], -pi / 2, pi * 0.85, axis='x', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name == "rolled_poles_left":
        # one tan/cream canvas roll with a single tie and one pale pole beside it
        t = tan(radians(9))
        lift = 0.075 * t
        hh = 1.95 - lift
        mb.cyl((-0.075, 0.0, lift + hh / 2), 0.075, hh, M["canvas"], segs=12)
        mb.torus((-0.075, 0.0, lift + 1.30), 0.078, 0.010, M["trunk_dark"], axis='z', segs=12, sides=4)
        lift2 = 0.025 * t
        hh2 = 1.90 - lift2
        mb.cyl((0.10, 0.0, lift2 + hh2 / 2), 0.025, hh2, M["wood_pale"], segs=8)
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 9))
    elif name == "tub_left":
        mb.cyl((0, 0, 0.225), 0.23, 0.45, M["wood_furn"], segs=12, r2=0.25)
        for z in (0.1, 0.35):
            mb.torus((0, 0, z), 0.245, 0.018, M["iron"], axis='z', segs=14, sides=4)
        mb.cyl((0, 0, 0.44), 0.235, 0.02, M["leather"], segs=12)
        mb.finish(pos, yaw)
    elif name == "tub_right":
        # round banded staved wooden container with a round lid and two iron hoops under the right side table
        for k in range(12):
            ang = 2 * pi * k / 12
            mb.box((0.168 * cos(ang), 0.168 * sin(ang), 0.225), (0.02, 0.05, 0.45), M["wood_pale"], rot=(0, 0, ang))
        mb.cyl((0, 0, 0.015), 0.166, 0.03, M["wood_furn"], segs=14)
        mb.cyl((0, 0, 0.405), 0.170, 0.03, M["wood_furn"], segs=16)
        mb.sphere((0, 0, 0.43), 0.020, M["wood_pale"], segs=10, rings=5, scale=(1, 1, 0.9))
        for z in (0.10, 0.34):
            mb.torus((0, 0, z), 0.173, 0.006, M["iron"], axis='z', segs=16, sides=4)
        mb.torus((0, 0, 0.442), 0.170, 0.008, M["wood_pale"], axis='z', segs=16, sides=4)
        mb.finish(pos, yaw)
    elif name == "crate_under_side_table":
        # pale slatted wooden crate with a tin label plate and dark label on the room (+x) face under the right side table
        sx, sy, sz = it["size"]
        for ex in (-sx * 0.44, sx * 0.44):
            for ey in (-sy * 0.42, sy * 0.42):
                mb.box((ex, ey, sz * 0.5), (0.035, 0.035, sz), M["wood_pale"])
        for ez in (-sz * 0.32, 0.0, sz * 0.32):
            for ey in (-sy * 0.46, sy * 0.46):
                mb.box((0, ey, sz * 0.5 + ez), (sx * 0.92, 0.018, sz * 0.24), M["wood_pale"])
            for ex in (-sx * 0.46, sx * 0.46):
                mb.box((ex, 0, sz * 0.5 + ez), (0.018, sy * 0.92, sz * 0.24), M["wood_pale"])
        mb.box((0, 0, 0.015), (sx * 0.9, sy * 0.9, 0.03), M["wood_furn"])
        mb.box((sx * 0.5 - 0.005, 0, sz * 0.5), (0.006, sy * 0.42, sz * 0.26), M["tin"])
        mb.box((sx * 0.5 - 0.001, 0, sz * 0.5), (0.002, sy * 0.26, sz * 0.12), M["trunk_dark"])
        mb.finish(pos, yaw)
    elif name == "canvas_panel_right":
        # framed beige canvas panel leaning against the tall planks behind the entrance trunks; canvas on the room-side face
        sx, sy, sz = it["size"]
        tilt = it.get("tilt_x", -8)
        a = radians(-tilt)
        dz = (sy / 2) * tan(a)
        mb.box((0, 0.006, sz / 2 + dz), (sx, sy - 0.012, sz), M["wood_furn"])
        fw = 0.055
        mb.box((0, -(sy * 0.5 - 0.006), sz / 2 + dz), (sx - 2 * fw, 0.012, sz - 2 * fw), M["canvas"])
        for ex in (-sx * 0.5 + fw / 2, sx * 0.5 - fw / 2):
            mb.box((ex, -(sy * 0.5 - 0.006), sz / 2 + dz), (fw, 0.012, sz), M["wood_furn"])
        for ez in (fw / 2, sz - fw / 2):
            mb.box((0, -(sy * 0.5 - 0.006), ez + dz), (sx - 2 * fw, 0.012, fw), M["wood_furn"])
        ox = dz * sin(a)
        mb.finish((pos[0] + ox, pos[1], pos[2]), yaw, tilt_x=tilt)
    elif name == "horn_right":
        # brass bugle lying flat on the right bench top: flared bell toward -y, looped tube and mouthpiece toward +y
        mb.cyl((0, -0.08, 0.0), 0.014, 0.11, M["brass"], axis='y', segs=12, r2=0.050)
        mb.torus((0, -0.132, 0.0), 0.046, 0.004, M["brass"], axis='y', segs=14, sides=4)
        mb.cyl((0, -0.01, 0.0), 0.014, 0.12, M["brass"], axis='y', segs=10)
        mb.cyl((0.035, 0.06, 0.0), 0.012, 0.14, M["brass"], axis='y', segs=8)
        mb.arc_torus((0.0175, 0.06, 0.0), 0.0175, 0.012, M["brass"], 0, pi, axis='z', segs=8, sides=5)
        mb.arc_torus((0.0175, -0.01, 0.0), 0.0175, 0.012, M["brass"], pi, 2 * pi, axis='z', segs=8, sides=5)
        mb.cyl((0, 0.09, 0.0), 0.009, 0.08, M["brass"], axis='y', segs=8)
        mb.cyl((0, 0.13, 0.0), 0.018, 0.016, M["brass"], axis='y', segs=10, r2=0.010)
        mb.finish(pos, yaw)
    elif name == "bench_jug_left":
        mb.cyl((0, 0, 0.1), 0.075, 0.2, M["tin"], segs=10, r2=0.055)
        mb.cyl((0, 0, 0.22), 0.055, 0.04, M["brass"], segs=10)
        mb.beam((0.06, 0, 0.12), (0.12, 0, 0.2), 0.035, 0.03, M["tin"])
        mb.torus((-0.06, 0, 0.13), 0.028, 0.010, M["iron"], axis='y', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("post_rope"):
        # iron hook plate and five thick oval loops centred on the post face, with a loose tail
        sgn = 1.0 if pos[0] < 0 else -1.0
        # item origin sits 0.03 m proud of the post face, so the face plane is at
        # local x = -sgn * 0.03 and +sgn points away from the post into the room
        face = -sgn * 0.03
        # iron hook plate above the loops with two bolts and a short hook
        px = face + sgn * 0.015
        mb.box((px, 0, 0.348), (0.03, 0.09, 0.09), M["iron"])
        mb.beam((px, 0, 0.318), (px, 0, 0.262), 0.022, 0.022, M["iron"])
        for sy in (-0.03, 0.03):
            mb.sphere((face + sgn * 0.033, sy, 0.36), 0.008, M["iron"], segs=6, rings=4)
        # (half-width, top z, bottom z, y centre, material): five loops fanned in y and
        # staggered in depth so each strand sits beside its neighbours
        loops = (
            (0.083, 0.286, -0.393, -0.034, "rope"),
            (0.090, 0.262, -0.360, -0.017, "rope_dark"),
            (0.086, 0.290, -0.345, 0.000, "rope"),
            (0.092, 0.250, -0.375, 0.016, "rope_dark"),
            (0.083, 0.278, -0.368, 0.034, "rope"),
        )
        r = 0.018
        for i, (hw, ztop, zbot, yc, matname) in enumerate(loops):
            ox = face + sgn * (r + 0.012 * i)
            zt = ztop - hw - r
            zb = zbot + hw + r
            m = M[matname]
            mb.beam((ox, yc - hw, zb), (ox, yc - hw, zt), 0.036, 0.036, m)
            mb.beam((ox, yc + hw, zb), (ox, yc + hw, zt), 0.036, 0.036, m)
            mb.arc_torus((ox, yc, zt), hw, r, m, 0, pi, axis='x', segs=8, sides=5)
            mb.arc_torus((ox, yc, zb), hw, r, m, pi, 2 * pi, axis='x', segs=8, sides=5)
        mb.beam((sgn * 0.046, 0.05, -0.10), (sgn * 0.052, 0.115, -0.34), 0.042, 0.038, M["rope"])
        mb.finish(pos, yaw)
    elif name.startswith("post_chain"):
        # iron hook plate, five links, flat washer disc and a shield-shaped two-piece weight
        mb.box((0.02, 0, 0.0), (0.05, 0.075, 0.09), M["iron"])
        mb.torus((0.02, 0, -0.06), 0.026, 0.008, M["iron"], axis='y', segs=8, sides=4)
        for k in range(5):
            z = -0.12 - k * 0.085
            mb.torus((0.02, 0, z), 0.046, 0.011, M["iron"], axis=('x' if k % 2 else 'y'), segs=8, sides=4)
        # flat washer disc below the chain
        mb.torus((0.0, 0, -0.55), 0.062, 0.017, M["iron"], axis='x', segs=14, sides=5)
        # heart/shield-shaped weight: shield plate and centre boss
        mb.box((0.0, 0, -0.635), (0.032, 0.135, 0.085), M["iron"])
        mb.box((0.0, 0, -0.695), (0.032, 0.095, 0.095), M["iron"], rot=(radians(45), 0, 0))
        mb.sphere((0.022, 0, -0.64), 0.028, M["iron"], segs=10, rings=5)
        mb.finish(pos, yaw)
    elif name.startswith("post_ring"):
        mb.box((0, 0, 0.0), (0.05, 0.07, 0.08), M["iron"])
        mb.torus((0.0, 0, -0.14), 0.12, 0.02, M["iron"], axis='x', segs=14, sides=5)
        mb.finish(pos, yaw)
    elif name == "post_ladle_left":
        # hook plate back face seats on the post room face; the handle and bowl axis hang
        # outward from the plate front so the widest bowl rim clears the post face
        mb.box((0.01, 0, 0.0), (0.04, 0.07, 0.07), M["iron"])
        mb.beam((-0.01, 0, 0.0), (-0.09, 0, -0.10), 0.025, 0.025, M["iron"])
        mb.cyl((-0.09, 0, -0.19), 0.07, 0.11, M["iron"], segs=10, r2=0.05)
        mb.finish(pos, yaw)
    elif name.startswith("beam_rope"):
        mb.box((0, 0, 0.0), (0.06, 0.07, 0.07), M["iron"])
        mb.beam((0, 0, 0.0), (0, 0, -0.22), 0.03, 0.03, M["rope"])
        mb.torus((0, 0, -0.30), 0.11, 0.025, M["rope"], axis='x', segs=14, sides=5)
        mb.beam((0.01, 0.06, -0.36), (0.02, 0.12, -0.72), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name.startswith("workbench_kettle"):
        mb.cyl((0, 0, 0.09), 0.10, 0.18, M["iron"], segs=12, r2=0.085)
        mb.cyl((0, 0, 0.19), 0.055, 0.025, M["brass"], segs=10)
        mb.sphere((0, 0, 0.215), 0.018, M["brass"], segs=8, rings=5)
        mb.beam((0.07, 0, 0.13), (0.135, 0, 0.165), 0.035, 0.03, M["iron"])
        mb.torus((-0.02, 0, 0.19), 0.085, 0.012, M["iron"], axis='x', segs=12, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("bench_tools"):
        for dx, dy, a in ((-0.06, 0.0, 0.2), (0.02, 0.07, -0.5), (0.08, -0.05, 0.9), (-0.03, 0.04, -0.9), (0.04, -0.03, 0.4)):
            mb.beam((dx, dy, 0.01), (dx + 0.16 * cos(a), dy + 0.16 * sin(a), 0.01), 0.018, 0.018, M["iron"])
            mb.beam((dx, dy, 0.02), (dx + 0.05 * cos(a), dy + 0.05 * sin(a), 0.02), 0.035, 0.03, M["wood_furn"])
        mb.finish(pos, yaw)
    elif name.startswith("table_beads"):
        import random
        random.seed(11)
        for cx, cy, n, spread in ((-0.09, -0.04, 22, 0.055), (0.055, -0.075, 10, 0.032), (-0.02, 0.04, 12, 0.034)):
            placed = []
            for _ in range(20000):
                if len(placed) == n:
                    break
                ang = random.uniform(0, 2 * pi)
                r = random.uniform(0.004, spread)
                px, py = cx + r * cos(ang), cy + r * sin(ang)
                if all((px - qx) ** 2 + (py - qy) ** 2 >= 0.0165 ** 2 for qx, qy in placed):
                    placed.append((px, py))
            assert len(placed) == n, f"bead cluster packing failed at {cx},{cy}"
            zs = [random.uniform(0, 0.004) for _ in placed]
            z0 = min(zs)
            for k, ((px, py), dz) in enumerate(zip(placed, zs)):
                mb.sphere((px, py, 0.008002 + dz - z0),
                          0.0075, M["trunk_red"] if k % 3 else M["leather"], segs=6, rings=4)
        mb.finish(pos, yaw)
    elif name == "cabinet_clock":
        mb.box((0, 0, 0.11), (0.16, 0.10, 0.22), M["wood_furn"])
        mb.cyl((0, -0.055, 0.13), 0.06, 0.015, M["brass"], axis='y', segs=12)
        mb.box((-0.04, 0, 0.24), (0.03, 0.06, 0.05), M["brass"])
        mb.finish(pos, yaw)
    elif name == "side_table_book":
        mb.box((0, 0, 0.025), (0.24, 0.18, 0.05), M["leather"])
        mb.box((0.01, 0, 0.052), (0.21, 0.15, 0.006), M["paper"])
        mb.finish(pos, yaw)
    elif name == "slatted_container_right":
        # low dark slatted wooden container: open top, four corner posts and three horizontal slats per face over a dark liner
        posts = M["trunk_brown"]
        slats = M["wood_furn"]
        dark = M["trunk_dark"]
        for ex in (-0.138, 0.138):
            for ey in (-0.098, 0.098):
                mb.box((ex, ey, 0.14), (0.024, 0.024, 0.28), posts)
        for zc in (0.053, 0.147, 0.241):
            for ey in (-0.102, 0.102):
                mb.box((0, ey, zc), (0.252, 0.016, 0.078), slats)
            for ex in (-0.142, 0.142):
                mb.box((ex, 0, zc), (0.016, 0.172, 0.078), slats)
        mb.box((0, 0, 0.035), (0.248, 0.168, 0.02), dark)
        for ey in (-0.080, 0.080):
            mb.box((0, ey, 0.155), (0.248, 0.008, 0.22), dark)
        for ex in (-0.120, 0.120):
            mb.box((ex, 0, 0.155), (0.008, 0.168, 0.22), dark)
        mb.finish(pos, yaw)
    elif name == "bench_open_box_left":
        # small weathered mid-brown open divided box with four compartments and a raised upright three-board lid at the -y edge
        sx, sy = 0.32, 0.20
        h = 0.16
        t = 0.018
        boxwood = M["wood_open_box"]
        furn = M["wood_furn"]
        mb.box((0, 0, 0.02), (sx, sy, 0.04), furn)
        for ey in (-(sy / 2 - t / 2), sy / 2 - t / 2):
            mb.box((0, ey, h / 2), (sx, t, h), boxwood)
        for ex in (-(sx / 2 - t / 2), sx / 2 - t / 2):
            mb.box((ex, 0, h / 2), (t, sy - 2 * t, h), boxwood)
        mb.box((0, 0, 0.0975), (0.014, sy - 2 * t, 0.115), furn)
        mb.box((0, 0, 0.0975), (sx - 2 * t, 0.014, 0.115), furn)
        mb.box((0, -0.112, 0.27), (0.308, 0.008, 0.220), furn)
        for zc in (0.190, 0.270, 0.350):
            mb.box((0, -0.109, zc), (sx, t, 0.060), boxwood)
        mb.finish(pos, yaw)

    else:
        raise RuntimeError(f"no builder handler for layout item {name!r}")

def build_items():
    all_ids = [it["id"] for it in LAYOUT["items"]]
    assert len(all_ids) == len(set(all_ids)), "duplicate layout ids: " + str(sorted({i for i in all_ids if all_ids.count(i) > 1}))
    for it in LAYOUT["items"]:
        if it["id"] == "human_scale_figure":
            BUILT_IDS.add(it["id"])
            build_human(it["pos"], it.get("yaw", 0))
        else:
            build_item(it)
    ids = {it["id"] for it in LAYOUT["items"]}
    assert ids == ALLOWED_IDS, f"layout ids differ from allowed set: new {sorted(ids - ALLOWED_IDS)}, removed {sorted(ALLOWED_IDS - ids)}"
    assert BUILT_IDS == ids, f"built ids differ: missing {sorted(ids - BUILT_IDS)}, extra {sorted(BUILT_IDS - ids)}"

# ---------- lights and world ----------
def add_point(name, loc, power, color, radius=0.05):
    ld = bpy.data.lights.new(name, 'POINT')
    ld.energy = power; ld.color = color; ld.shadow_soft_size = radius
    o = bpy.data.objects.new(name, ld); bpy.context.collection.objects.link(o); o.location = loc
    return o

def add_spot(name, loc, target, power, color, cone_deg, blend, radius=0.05):
    ld = bpy.data.lights.new(name, 'SPOT')
    ld.energy = power; ld.color = color; ld.spot_size = radians(cone_deg); ld.spot_blend = blend; ld.shadow_soft_size = radius
    o = bpy.data.objects.new(name, ld); bpy.context.collection.objects.link(o); o.location = loc
    d = (Vector(target) - Vector(loc)).normalized()
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

def add_sun(name, direction, strength, color, angle_deg=1.0):
    ld = bpy.data.lights.new(name, 'SUN')
    ld.energy = strength; ld.color = color; ld.angle = radians(angle_deg)
    o = bpy.data.objects.new(name, ld); bpy.context.collection.objects.link(o)
    d = Vector(direction).normalized()
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

def setup_world(state):
    world = bpy.data.worlds.new("World")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    if state == "afternoon":
        bg.inputs[0].default_value = (0.52, 0.68, 0.95, 1.0); bg.inputs[1].default_value = 1.94
        # camera rays see a slightly dimmer sky through the open roof lights so the sky stays below the 250 clip ceiling
        nt = world.node_tree
        lpath = nt.nodes.new("ShaderNodeLightPath")
        vis = nt.nodes.new("ShaderNodeBackground"); vis.name = "SkyVisible"
        vis.inputs[0].default_value = (0.52, 0.68, 0.95, 1.0); vis.inputs[1].default_value = 1.90
        mixw = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(bg.outputs[0], mixw.inputs[1])
        nt.links.new(vis.outputs[0], mixw.inputs[2])
        nt.links.new(lpath.outputs["Is Camera Ray"], mixw.inputs[0])
        nt.links.new(mixw.outputs[0], nt.nodes["World Output"].inputs["Surface"])
    else:
        bg.inputs[0].default_value = (0.06, 0.11, 0.34, 1.0); bg.inputs[1].default_value = 1.36

def build_lights(state):
    if state == "afternoon":
        add_sun("sun", (-0.82, 0.15, -0.51), 7.6, (1.0, 0.97, 0.93), 0.35)
        # soft bounce from the sunlit right-hand floor and wall toward the left wall, bench and roof underside
        for i, (by, tgt, pw, cone, col) in enumerate([(-4.5, (3.4, -4.5, 0.6), 260, 64, (0.75, 0.88, 1.0)), (0.5, (3.4, 0.5, 0.6), 260, 64, (0.75, 0.88, 1.0)), (5.5, (3.4, 5.5, 0.6), 95, 64, (0.75, 0.88, 1.0)), (6.2, (4.8, 8.0, 0.0), 1500, 30, (1.0, 0.86, 0.58))]):
            add_spot(f"bounce_spot_{i}", (-3.2, by, 1.2), tgt, pw, col, cone, 0.65, 0.13 if i == 3 else 0.5)
        add_spot("bounce_spot_leftfill", (-1.2, 3.6, 1.5), (4.6, 4.6, 0.65), 18, (0.72, 0.86, 1.0), 66, 0.7, 0.5)
        add_spot("bounce_spot_wallfill", (-3.2, 1.2, 0.6), (5.0, 2.6, 1.5), 45, (0.85, 0.88, 0.95), 85, 0.8, 0.6)
        add_spot("bounce_spot_stage_curtain", (-1.0, -5.0, 1.6), (0.0, -13.68, 2.2), 450, (0.68, 1.12, 0.94), 38, 0.6, 0.4)
        add_spot("bounce_spot_trunks_fg", (2.8, 10.8, 1.6), (3.1, 9.65, 1.05), 16, (0.65, 0.85, 1.0), 34, 0.6, 0.4)
    else:
        add_sun("sun", (0.74, 0.12, -0.48), 0.06, (1.0, 0.40, 0.12), 1.5)
        warm = (0.89, 0.80, 0.60)
        items = {it["id"]: it for it in LAYOUT["items"]}
        # stage spots: light 0.35 m from the tripod base along the beam target, cone on the stage deck
        for side in ("left", "right"):
            it = items[f"stage_spotlight_{side}"]
            p0 = Vector(it["pos"]); tgt = Vector(it["beam_target"])
            d = (tgt - p0).normalized()
            loc = (p0.x + d.x * 0.35, p0.y + d.y * 0.35, 1.97)
            add_spot(f"spot_stage_{side}", loc, tuple(tgt), 690 if side == "left" else 340, (0.95, 1.0, 0.45), 24, 0.45, 0.10)
        # hanging lanterns (point lights sit just below each lantern body)
        add_point("lamp_hang_stage", (3.05, -8.4, 4.95 - 1.0 - 0.82), 56, warm, 0.06)
        add_spot("lamp_hang_aisle_a", (0.0, -2.8, 4.95 - 0.8 - 0.68), (0.6, -3.6, 0.0), 260, warm, 46, 0.6, 0.25)
        add_spot("lamp_hang_aisle_b", (-0.9, 2.8, 4.95 - 0.8 - 0.68), (-0.28, 3.5, 0.0), 120, warm, 46, 0.6, 0.25)
        add_point("lamp_hang_work", (-5.25, 2.8, 4.544 - 1.5 - 0.82), 16, (0.82, 0.86, 1.0), 0.14)
        add_point("lamp_hang_entrance", (0.5, 8.4, 4.95 - 1.5 - 0.90), 7, warm, 0.05)
        # fortune table
        add_point("lamp_candle_a", (-2.05, 9.62, 0.78 + 0.54), 0.7, (1.0, 0.55, 0.22), 0.08)
        add_point("lamp_candle_b", (-2.58, 9.78, 0.78 + 0.54), 0.7, (1.0, 0.55, 0.22), 0.08)
        add_point("lamp_candle_c", (-1.97, 9.85, 0.78 + 0.54), 0.7, (1.0, 0.55, 0.22), 0.08)
        add_point("lamp_table_lantern", (-2.72, 9.34, 1.32), 0.25, warm, 0.05)
        # cool sky fill inside the roof-window band (bay centres, base coordinates)
        for sy in (-11.2, -5.6, 0.0, 5.6, 11.2):
            for sx in (-1, 1):
                # downward sky fill under each roof window; the hero-left (+x) bays carry less and the hero-right (-x) bays more so the right background lifts without over-brightening the left floor
                sp = 14 if (sx == 1 and sy == 11.2) else (26 if sx == 1 else (45 if sy == 11.2 else (74 if sy == 5.6 else 62)))
                add_spot(f"skyfill_{sx}_{sy}", (sx * 4.37, sy, 5.5), (sx * 4.37, sy, 0.0), sp, (0.34, 0.55, 1.0), 150, 0.7, 0.4)
        # pier lantern and work lamp
        add_point("lamp_pier", (4.08, 2.72, 2.45), 15, warm, 0.18)
        add_point("lamp_pier_right", (-4.08, 2.72, 2.45), 5, warm, 0.08)
        add_point("lamp_pier_left_stage", (3.70, -8.48, 2.37), 20, warm, 0.18)
        add_point("lamp_pier_right_stage", (-4.08, -8.48, 2.45), 10, warm, 0.08)
        add_point("lamp_workbench", (-6.33, 1.40, 0.88), 3, (1.0, 0.88, 0.70), 0.06)
        add_spot("bounce_evening_left", (3.2, 2.8, 2.6), (3.6, 3.2, 0.3), 150, (0.90, 0.85, 0.72), 120, 0.7, 0.3)
        add_spot("bounce_evening_right", (-4.0, 0.4, 2.3), (-6.0, 0.2, 0.5), 60, (0.90, 0.85, 0.72), 55, 0.7, 0.3)
        add_spot("bounce_evening_entrance", (-4.4, 6.2, 2.9), (-5.9, 6.1, 1.4), 105, (0.90, 0.85, 0.72), 45, 0.7, 0.3)
        add_spot("bounce_evening_right_rear", (-4.2, -7.2, 2.9), (-6.2, -6.7, 0.9), 240, (0.90, 0.85, 0.72), 85, 0.7, 0.3)
        add_spot("wallfill_evening_left", (1.5, 3.2, 1.0), (6.9, 3.2, 2.1), 140, (0.70, 0.90, 1.15), 64, 0.8, 0.6)
        add_point("fill_evening_mids_left", (2.2, 4.5, 1.4), 8, (0.78, 0.86, 1.0), 0.5)
        add_spot("fill_evening_entrance_left", (4.7, 10.6, 1.4), (3.1, 9.6, 1.05), 45, (0.78, 0.88, 1.0), 22, 0.5, 0.2)
        add_spot("fill_evening_trunk_left", (4.7, 8.0, 1.2), (5.95, 6.55, 0.6), 560, (0.62, 0.88, 1.0), 22, 0.5, 0.2)
        add_spot("fill_evening_curtain", (0.0, -9.6, 2.7), (0.0, -13.68, 2.0), 115, (0.80, 0.95, 0.68), 56, 0.6, 0.4)
        # door lanterns
        add_point("lamp_door_left", (3.3, 13.35, 2.45), 3.0, warm, 0.14)
        add_point("lamp_door_right", (-3.3, 13.35, 2.45), 7.0, warm, 0.14)

# ---------- cameras and render ----------
def make_camera(name, pos, target, lens):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = 36
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    o.location = pos
    d = (Vector(target) - Vector(pos)).normalized()
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

def make_ortho(name, pos, target, scale):
    cd = bpy.data.cameras.new(name); cd.type = 'ORTHO'; cd.ortho_scale = scale
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    o.location = pos
    d = (Vector(target) - Vector(pos)).normalized()
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

def setup_render():
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 24 if PREVIEW else 64
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 6
    sc.cycles.diffuse_bounces = 5
    sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 4
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.05 if PREVIEW else 0.02
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'METAL'
        prefs.get_devices()
        ok = False
        for d in prefs.devices:
            d.use = (d.type == 'METAL')
            if d.use: ok = True
        sc.cycles.device = 'GPU' if ok else 'CPU'
    except Exception as e:
        print("GPU setup failed, CPU fallback", e)
        sc.cycles.device = 'CPU'
    sc.render.resolution_x = 640 if PREVIEW else 1280
    sc.render.resolution_y = 360 if PREVIEW else 720
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.view_settings.view_transform = 'AgX'
    try:
        sc.view_settings.look = 'AgX - Punchy'
    except Exception:
        pass
    sc.render.threads_mode = 'AUTO'

def grey_override():
    m = bpy.data.materials.new("grey_override"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.5, 0.5, 0.5, 1); b.inputs["Roughness"].default_value = 0.8
    return m

def render_view(cam, path):
    sc = bpy.context.scene
    sc.camera = cam
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("RENDERED", path)

def apply_x_scale(sx):
    # compress the whole scene across the hall width; contacts stay exact
    if abs(sx - 1.0) < 1e-9:
        return
    S = Matrix.Diagonal((sx, 1.0, 1.0, 1.0))
    for o in bpy.data.objects:
        if o.type == 'MESH':
            M = Matrix.Translation(o.location) @ o.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal(o.scale).to_4x4()
            Minv = M.inverted()
            for v in o.data.vertices:
                w = M @ v.co; w.x *= sx; v.co = Minv @ w
            o.data.update()
        elif o.type == 'LIGHT':
            o.location.x *= sx
            if o.data.type in ('SPOT', 'SUN'):
                d = o.rotation_euler.to_matrix() @ Vector((0, 0, -1))
                d.x *= sx; d.normalize()
                o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def add_sun_shaft_volume():
    # thin scattering haze in the sunlit bay carries the afternoon shaft rays
    cx, cy, cz = (0.0, 0.0, 4.75); sx, sy, sz = (14.4, 31.4, 10.6)
    hx, hy, hz = 2.0, -6.8, 3.9
    rx, ry, rz = 4.6, 7.6, 5.2
    x0, x1 = cx - sx / 2, cx + sx / 2
    y0, y1 = cy - sy / 2, cy + sy / 2
    z0, z1 = cz - sz / 2, cz + sz / 2
    verts = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me = bpy.data.meshes.new("sun_shaft_volume")
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new("sun_shaft_volume", me)
    bpy.context.scene.collection.objects.link(ob)
    mat = bpy.data.materials.new("sun_shaft_haze")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    scat = nt.nodes.new("ShaderNodeVolumeScatter")
    scat.inputs["Color"].default_value = (1.0, 0.97, 0.92, 1.0)
    scat.inputs["Anisotropy"].default_value = 0.80
    # density falls from a peak in the stage-side sunlit bay to zero at the falloff radius
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / rx, 1.0 / ry, 1.0 / rz)
    mp.inputs["Location"].default_value = (-hx / rx, -hy / ry, -hz / rz)
    gr = nt.nodes.new("ShaderNodeTexGradient")
    gr.gradient_type = 'SPHERICAL'
    sq = nt.nodes.new("ShaderNodeMath"); sq.operation = 'MULTIPLY'
    pk = nt.nodes.new("ShaderNodeMath"); pk.operation = 'MULTIPLY'
    pk.inputs[1].default_value = 0.020
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], gr.inputs["Vector"])
    nt.links.new(gr.outputs["Fac"], sq.inputs[0])
    nt.links.new(gr.outputs["Fac"], sq.inputs[1])
    nt.links.new(sq.outputs["Value"], pk.inputs[0])
    nt.links.new(pk.outputs["Value"], scat.inputs["Density"])
    nt.links.new(scat.outputs["Volume"], out.inputs["Volume"])
    me.materials.append(mat)


def add_sun_pool_bars():
    # shadow-only glazing-bar casters in the left floor sun pool beam; invisible to camera rays
    L = Vector((-3.2 * 0.78, 6.2, 1.2)); T = Vector((4.8 * 0.78, 8.0, 0.0))
    dn = (T - L).normalized()
    u = Vector((-dn.y, dn.x, 0.0)).normalized()
    v = dn.cross(u).normalized()
    C = L + dn * 2.6
    specs = []
    for uo in (-0.36, -0.12, 0.12, 0.36):
        specs.append((uo, 0.0, 0.095, 1.35))
    specs.append((0.0, 0.06, 1.35, 0.09))
    verts = []; faces = []
    for (uo, vo, wu, wv) in specs:
        base = C + u * uo + v * vo
        i0 = len(verts)
        for sz in (-0.03, 0.03):
            for du in (-0.5 * wu, 0.5 * wu):
                for dv in (-0.5 * wv, 0.5 * wv):
                    verts.append(tuple(base + u * du + v * dv + dn * sz))
        faces += [(i0, i0 + 1, i0 + 3, i0 + 2), (i0 + 4, i0 + 6, i0 + 7, i0 + 5),
                  (i0, i0 + 4, i0 + 5, i0 + 1), (i0 + 2, i0 + 3, i0 + 7, i0 + 6),
                  (i0, i0 + 2, i0 + 6, i0 + 4), (i0 + 1, i0 + 5, i0 + 7, i0 + 3)]
    me = bpy.data.meshes.new("sun_pool_bars")
    me.from_pydata(verts, [], faces); me.update()
    ob = bpy.data.objects.new("sun_pool_bars", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.visible_camera = False; ob.visible_glossy = False; ob.visible_diffuse = False; ob.visible_transmission = False
    ob.visible_shadow = True


def build_scene(state):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    define_materials()
    state_mats(state)
    build_shell()
    build_items()
    if state == "afternoon":
        # afternoon-clear shows no evening-only practical fixtures: hide their geometry
        # (table_lantern and arch_lantern stay as day props, unlit)
        for nm in ("stage_spotlight_left", "stage_spotlight_right",
                   "hanging_lantern_stage", "hanging_lantern_aisle_a",
                   "hanging_lantern_aisle_b", "hanging_lantern_work",
                   "hanging_lantern_entrance",
                   "pier_lantern", "pier_lantern_right",
                   "pier_lantern_left_stage", "pier_lantern_right_stage",
                   "workbench_lamp", "door_lantern_left", "door_lantern_right"):
            ob = bpy.data.objects.get(nm)
            if ob is not None:
                ob.hide_render = True
    fig = bpy.data.objects.get("human_scale_figure")
    if fig: fig.hide_render = True  # scale aid shown in the grey pass only
    setup_world(state)
    build_lights(state)
    apply_x_scale(H.get("x_scale", 1.0))
    if state == "afternoon":
        add_sun_shaft_volume()
        # the bounce fill spots light the surface meshes only and do not light the haze volume
        recv = bpy.data.collections.new("bounce_surfaces")
        bpy.context.scene.collection.children.link(recv)
        for ob in bpy.data.objects:
            if ob.type == 'MESH' and ob.name != "sun_shaft_volume":
                recv.objects.link(ob)
        for ob in bpy.data.objects:
            if ob.type == 'LIGHT' and ob.name.startswith("bounce_spot_"):
                ob.light_linking.receiver_collection = recv
        add_sun_pool_bars()
    setup_render()

def main():
    for state in STATES:
        build_scene(state)
        sc = bpy.context.scene
        sc.view_settings.exposure = 3.05 if state == "afternoon" else 1.86
        SX = H.get("x_scale", 1.0)
        def _sx(p): return (p[0] * SX, p[1], p[2])
        cams = {k: make_camera(k, _sx(v["pos"]), _sx(v["target"]), v["lens"]) for k, v in LAYOUT["cameras"].items()}
        views = ["hero"] if ONLY is None and False else ["hero", "back", "side_right", "side_left"]
        if ONLY:
            views = [ONLY]
        for v in views:
            render_view(cams[v], os.path.join(RENDERS, f"{('preview_' if PREVIEW else '')}{state}_{v}.png"))
        if ONLY is None:
            # top plan, cutaway and grey pass show the geometry without the afternoon haze
            vol = bpy.data.objects.get("sun_shaft_volume")
            if vol: vol.hide_render = True
            for name in ("shell_roof", "shell_trusses"):
                o = bpy.data.objects.get(name)
                if o: o.hide_render = True
            sc.render.resolution_x = 1280; sc.render.resolution_y = 720
            top = make_ortho("top", (0, 0, 22), (0, 0.01, 0), 30)
            top.rotation_euler = (0, 0, radians(90))  # hall length along the wide frame
            saved_exp = sc.view_settings.exposure
            sc.view_settings.exposure = 0.0
            render_view(top, os.path.join(RENDERS, f"{('preview_' if PREVIEW else '')}{state}_top_plan.png"))
            tr = bpy.data.objects.get("shell_trusses")
            if tr: tr.hide_render = False
            cut = make_camera("cutaway", (1.5, 12.5, 4.2), (0, -6.0, 1.4), 20)
            sc.view_settings.exposure = 0.4 if state == "afternoon" else 1.0
            render_view(cut, os.path.join(RENDERS, f"{('preview_' if PREVIEW else '')}{state}_cutaway.png"))
            sc.view_settings.exposure = saved_exp
            for o in bpy.data.objects:
                if o.name == "shell_roof": o.hide_render = False
            # grey pass (hero only, with the scale figure)
            fig = bpy.data.objects.get("human_scale_figure")
            if fig: fig.hide_render = False
            grey = grey_override()
            saved = []
            for o in bpy.data.objects:
                if o.type == 'MESH':
                    saved.append((o, [m for m in o.data.materials]))
                    for i in range(len(o.data.materials)):
                        o.data.materials[i] = grey
            sc.render.resolution_x = 1280; sc.render.resolution_y = 720
            # neutral clay shading: turn off designed fixtures, light with even neutral world
            saved_lights = []
            for o in bpy.data.objects:
                if o.type == 'LIGHT':
                    saved_lights.append((o, o.hide_render)); o.hide_render = True
            wbg = sc.world.node_tree.nodes["Background"] if sc.world and sc.world.use_nodes else None
            saved_bg = None
            if wbg:
                saved_bg = (tuple(wbg.inputs[0].default_value), wbg.inputs[1].default_value)
                wbg.inputs[0].default_value = (0.8, 0.8, 0.8, 1.0); wbg.inputs[1].default_value = 0.85
                wvis = sc.world.node_tree.nodes.get("SkyVisible")
                saved_vis = (tuple(wvis.inputs[0].default_value), wvis.inputs[1].default_value) if wvis is not None else None
                if wvis is not None:
                    wvis.inputs[0].default_value = (0.8, 0.8, 0.8, 1.0); wvis.inputs[1].default_value = 0.85
            render_view(cams["hero"], os.path.join(RENDERS, f"{('preview_' if PREVIEW else '')}{state}_grey_hero.png"))
            if wbg and saved_bg:
                wbg.inputs[0].default_value = saved_bg[0]; wbg.inputs[1].default_value = saved_bg[1]
                if saved_vis is not None:
                    wvis.inputs[0].default_value = saved_vis[0]; wvis.inputs[1].default_value = saved_vis[1]
            for o, hr in saved_lights:
                o.hide_render = hr
            for o, mats in saved:
                for i, m in enumerate(mats):
                    o.data.materials[i] = m
    print("DONE")

if __name__ == "__main__":
    main()
