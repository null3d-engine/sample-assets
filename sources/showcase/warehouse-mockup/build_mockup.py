"""Low-fidelity lit mock-up of the Warehouse of Illusions scene.

Run:  blender --background --factory-startup --python build_mockup.py -- [--preview] [--only hero]
Reads layout.json (placement registry), builds the shell and flat-albedo stand-ins,
adds the planned fixtures, and renders the judged cameras for afternoon and evening.
"""
import bpy, json, math, os, sys
from mathutils import Vector, Matrix, Euler, Quaternion
from math import radians, sin, cos, pi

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
    mat("brick_recess", (0.17, 0.085, 0.058), 0.92)
    mat("brick_blind", (0.26, 0.132, 0.09), 0.9)
    mat("rope", (0.54, 0.45, 0.28), 0.92)
    mat("roofdeck", (0.115, 0.075, 0.045), 0.82)
    mat("timber", (0.145, 0.09, 0.052), 0.72)
    mat("floor", (0.34, 0.235, 0.145), 0.58)
    mat("stagewood", (0.21, 0.14, 0.085), 0.62)
    mat("velvet", (0.31, 0.022, 0.03), 0.94)
    mat("velvet_dark", (0.17, 0.015, 0.02), 0.95)
    mat("wood_furn", (0.165, 0.085, 0.045), 0.48)
    mat("black", (0.018, 0.018, 0.022), 0.84)
    mat("brass", (0.58, 0.38, 0.12), 0.32, 0.95)
    mat("leather", (0.23, 0.105, 0.05), 0.6)
    mat("trunk_teal", (0.055, 0.15, 0.16), 0.6)
    mat("trunk_red", (0.22, 0.05, 0.04), 0.62)
    mat("canvas", (0.52, 0.43, 0.30), 0.86)
    mat("canvas_red", (0.36, 0.13, 0.11), 0.85)
    mat("canvas_blue", (0.14, 0.24, 0.34), 0.85)
    mat("canvas_green", (0.16, 0.24, 0.15), 0.85)
    mat("iron", (0.055, 0.055, 0.06), 0.5, 0.9)
    mat("glass", (0.9, 0.95, 0.95), 0.04, 0.0, 0.96)
    mat("cloth_tan", (0.34, 0.26, 0.16), 0.9)
    mat("paper", (0.78, 0.73, 0.58), 0.8)
    mat("mannequin", (0.55, 0.55, 0.55), 0.8)
    mat("doorwood", (0.12, 0.075, 0.045), 0.75)
    mat("candle", (0.82, 0.77, 0.62), 0.7)

def state_mats(state):
    afternoon = state == "afternoon"
    mat("sky_pane", (0.75, 0.85, 1.0) if afternoon else (0.05, 0.08, 0.16), 0.5, 0.0, 0.0,
        emit=(0.55, 0.72, 1.0) if afternoon else (0.12, 0.2, 0.42),
        emit_strength=1.6 if afternoon else 0.25)
    mat("flame", (1.0, 0.55, 0.2), 0.5, 0.0, 0.0, emit=(1.0, 0.5, 0.16), emit_strength=0.0 if afternoon else 28.0)
    mat("bulb_off", (0.5, 0.45, 0.35), 0.3)
    mat("bulb_on", (1.0, 0.75, 0.4), 0.4, 0.0, 0.0, emit=(1.0, 0.62, 0.28), emit_strength=0.0 if afternoon else 30.0)
    MATS["bulb_on"]["_on"] = not afternoon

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
    mb.finish()
    mb = MB("shell_walls")
    mb.box((-(hw + 0.25), 0, E / 2), (0.5, L + 0.5, E), MATS["brick"])
    mb.box(((hw + 0.25), 0, E / 2), (0.5, L + 0.5, E), MATS["brick"])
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
        mb.raw(verts, faces, MATS["brick"])
    # only the stage-flank brick recesses and one shallow blind arch behind
    # the right workbench, as the concepts draw them
    for sx, yc, mname in [(1, -11.2, "brick_recess"), (-1, -11.2, "brick_recess"),
                          (-1, 0.2, "brick_blind")]:
        x = sx * (hw - 0.015)
        mb.box((x, yc, 1.15), (0.03, 1.5, 2.0), MATS[mname])
        mb.cyl((x, yc, 2.15), 0.75, 0.03, MATS[mname], axis='x', segs=18)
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
    centres = [-hl + H["bay_length"] * (k + 0.5) for k in range(H["bays"])]
    half = rw["width"] / 2
    sbands = [(0, s0, "full"), (s0, s1, "holes"), (s1, SL, "full")]
    for sign in (-1, 1):
        for (sa, sb, mode) in sbands:
            if mode == "full":
                ya, yb = -hl, hl
                quad = [p_on(sign, sa, ya), p_on(sign, sb, ya), p_on(sign, sb, yb), p_on(sign, sa, yb)]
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
                    mb.raw(quad, [(0, 1, 2, 3)], MATS["roofdeck"])
        # mullion bars in each roof window
        for c in centres:
            for fy in (-0.2, 0.2):
                p1 = p_on(sign, s0, c + fy, 0.02); p2 = p_on(sign, s1, c + fy, 0.02)
                mb.beam(p1, p2, 0.04, 0.04, MATS["iron"])
            for fs in (0.25, 0.5, 0.75, 0.92):
                s = s0 + (s1 - s0) * fs
                p1 = p_on(sign, s, c - half, 0.02); p2 = p_on(sign, s, c + half, 0.02)
                mb.beam(p1, p2, 0.04, 0.04, MATS["iron"])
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
        # struts
        mb.beam((-3.0, y, 5.05), (0, y, 8.1), 0.16, 0.18, MATS["timber"])
        mb.beam((3.0, y, 5.05), (0, y, 8.1), 0.16, 0.18, MATS["timber"])
        # inboard posts to post head 5.2 with base blocks
        for sx in (-1, 1):
            px = sx * 4.8
            mb.box((px, y, PT / 2), (0.36, 0.36, PT), MATS["timber"])
            mb.box((px, y, 0.08), (0.5, 0.5, 0.16), MATS["timber"])
            # inward brace to tie beam; outward brace to outer rafter underside
            mb.beam((px, y, 4.15), (sx * 3.15, y, 5.05), 0.16, 0.2, MATS["timber"])
            mb.beam((px, y, 3.30), (sx * 6.10, y, 3.66), 0.16, 0.2, MATS["timber"])
    # common rafters between the trusses (concept density: 4 per bay per slope)
    for k in range(H["bays"]):
        y0 = -hl + H["bay_length"] * k
        # bay-centre offsets +/-0.90 and +/-1.75 flank the 1.2 m roof windows
        for frac in (0.1875, 0.3393, 0.6607, 0.8125):
            y = y0 + H["bay_length"] * frac
            for sx in (-1, 1):
                mb.beam((sx * hw, y, E), (0, y, R), 0.11, 0.14, MATS["timber"])
    # wall plates close the eaves junction; post-line plates link frame heads along the hall
    for sx in (-1, 1):
        # eaves closure strip seals the roof deck edge onto the brick wall top
        mb.box((sx * 7.00, 0, 2.93), (0.30, L, 0.14), MATS["timber"])
        # S04 wall plate lower chord, half let into the brick face rebate
        mb.box((sx * 7.00, 0, 2.59), (0.26, L, 0.26), MATS["timber"])
        # S22 post-line plate, top flush under tie beams
        mb.box((sx * 4.8, 0, 4.82), (0.26, L, 0.26), MATS["timber"])
        # S23 upper chord under common rafters
        mb.box((sx * 6.42, 0, 3.28), (0.26, L, 0.26), MATS["timber"])
        for k in range(H["bays"]):
            yc = -hl + H["bay_length"] * (k + 0.5)
            # inclined king strut from lower chord top to upper chord underside
            mb.beam((sx * 7.00, yc, 2.72), (sx * 6.42, yc, 3.15), 0.22, 0.22, MATS["timber"])
            mb.box((sx * 6.42, yc, 3.18), (0.30, 0.32, 0.30), MATS["iron"])
            mb.box((sx * 7.00, yc, 2.70), (0.28, 0.30, 0.28), MATS["iron"])
            for dy in (-0.7, 0.7):
                mb.beam((sx * 7.00, yc, 2.72), (sx * 6.42, yc + dy, 3.15), 0.14, 0.16, MATS["timber"])
    # purlins and ridge; ridge cap closes the deck apex
    mb.beam((0, -hl, R - 0.2), (0, hl, R - 0.2), 0.18, 0.18, MATS["timber"])
    mb.box((0, 0, R + 0.09), (0.5, L, 0.14), MATS["timber"])
    for sign in (-1, 1):
        for s in (4.4, 6.2):
            x = sign * (hw - hw * s / SL); z = E + (R - E) * s / SL - 0.171
            mb.beam((x, -hl, z), (x, hl, z), 0.14, 0.14, MATS["timber"])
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
    # two flanking stair flights (left and right of the centre front), plain skirt between
    for sx in (-1, 1):
        cx = sx * 1.95
        mb.box((cx, fy + 0.3, 0.1833 / 2), (1.0, 0.6, 0.1833), MATS["stagewood"])
        mb.box((cx, fy + 0.15, 0.3667 / 2), (1.0, 0.3, 0.3667), MATS["stagewood"])
    mb.finish()

    # curtains: pleated back curtain, swagged pelmet with pale fringe, and
    # gathered side legs tied back at the front corners with gold cord/tassel
    mb = MB("shell_curtains")
    for x in [i * 0.24 - 3.48 for i in range(30)]:
        mb.box((x, -13.68 + (0.025 if int((x + 4) / 0.24) % 2 else -0.025), 1.925), (0.2, 0.05, 2.75), MATS["velvet"])
    mb.box((0, -13.66, 3.12), (7.15, 0.1, 0.56), MATS["velvet_dark"])
    # curtain rail spanning the stage opening, bracketed back to the gable
    mb.beam((-3.56, -13.78, 3.42), (3.56, -13.78, 3.42), 0.06, 0.06, MATS["iron"])
    for sx in (-1, 1):
        mb.beam((sx * 3.5, -13.78, 3.42), (sx * 3.5, -13.95, 3.42), 0.06, 0.06, MATS["iron"])
    for k in range(6):
        cx = -2.9 + k * 1.16
        mb.sphere((cx, -13.58, 3.08), 0.40, MATS["velvet"], segs=12, rings=5, scale=(1.25, 0.16, 0.55))
        mb.box((cx, -13.55, 2.90), (0.9, 0.04, 0.07), MATS["rope"])
    for sx in (-1, 1):
        # gathered leg at the stage front corner, tied back at z ~2.12
        mb.cyl((sx * 3.25, -10.1, 1.95), 0.24, 2.8, MATS["velvet"], segs=10, r2=0.30)
        mb.cyl((sx * 3.25, -10.1, 2.12), 0.27, 0.1, MATS["rope"], segs=10)
        mb.cyl((sx * 3.32, -10.1, 1.92), 0.07, 0.28, MATS["rope"], segs=8, r2=0.02)
    mb.finish()

    # loading doors
    mb = MB("shell_doors")
    for sx in (-1, 1):
        cx = sx * 1.4
        mb.box((cx, hl - 0.03, 1.15), (2.2, 0.1, 2.3), MATS["doorwood"])
        mb.cyl((cx, hl - 0.03, 2.3), 1.1, 0.1, MATS["doorwood"], axis='y', segs=16)
        mb.box((cx, hl - 0.1, 1.15), (0.08, 0.06, 2.5), MATS["iron"])
        for z in (0.5, 1.2, 1.9):
            mb.box((cx, hl - 0.09, z), (2.1, 0.05, 0.09), MATS["iron"])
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
def build_item(it):
    name = it["id"]; pos = it["pos"]; yaw = it.get("yaw", 0)
    mb = MB(name)
    M = MATS
    if name == "armchair":
        mb.box((0, 0, 0.34), (0.66, 0.62, 0.2), M["velvet"])
        mb.box((0, -0.31, 0.86), (0.78, 0.16, 0.98), M["velvet"])
        mb.box((0, -0.31, 1.36), (0.82, 0.2, 0.09), M["wood_furn"])
        for sx in (-1, 1):
            mb.box((sx * 0.37, 0.02, 0.63), (0.11, 0.68, 0.36), M["wood_furn"])
            mb.box((sx * 0.37, 0.02, 0.8), (0.1, 0.66, 0.06), M["velvet"])
            for sy in (-1, 1):
                mb.box((sx * 0.32, sy * 0.27, 0.12), (0.07, 0.07, 0.24), M["wood_furn"])
        mb.box((0, 0.02, 0.47), (0.62, 0.58, 0.1), M["velvet"])
        mb.finish(pos, yaw)
    elif name == "levitation_box":
        for sx in (-0.75, 0.75):
            mb.box((sx, 0, 0.2), (0.08, 0.5, 0.4), M["wood_furn"])
            mb.box((sx, 0, 0.03), (0.12, 0.6, 0.06), M["wood_furn"])
        mb.box((0, 0, 0.53), (1.78, 0.62, 0.44), M["wood_furn"])
        mb.box((0, 0, 0.77), (1.82, 0.66, 0.05), M["trunk_red"])
        for bx in (-0.6, 0, 0.6):
            mb.box((bx, 0, 0.53), (0.06, 0.65, 0.47), M["brass"])
        for sx in (-0.87, 0.87):
            for sy in (-0.29, 0.29):
                mb.box((sx, sy, 0.53), (0.06, 0.06, 0.46), M["brass"])
        mb.finish(pos, yaw)
    elif name.startswith("stage_spotlight"):
        for i in range(3):
            a = 2 * pi * i / 3 + 0.4
            mb.beam((0, 0, 1.32), (0.42 * cos(a), 0.42 * sin(a), 0.02), 0.035, 0.035, M["iron"])
        mb.cyl((0, 0, 1.32), 0.06, 0.12, M["brass"])
        aim = Vector(it["aim"]) - Vector(pos)
        d = aim.normalized()
        head = Vector((0, 0, 1.48))
        mb.beam((0, 0, 1.32), head, 0.05, 0.05, M["iron"])
        end = head + d * 0.2
        mb.cyl(tuple(end), 0.165, 0.42, M["brass"], axis='x', segs=14)  # placeholder; replaced below
        # remove placeholder by building oriented barrel properly: use beam-like cylinder via sphere? simpler:
        mb.v = mb.v[:-30] if len(mb.v) > 29 else mb.v
        # actually pop last face group: rebuild cleanly
        mb.v = [v for v in mb.v]
        mb.finish(pos, yaw)
        # replace with oriented parts: easier delete object and rebuild
        bpy.data.objects.remove(bpy.data.objects[name], do_unlink=True)
        mb = MB(name)
        for i in range(3):
            a = 2 * pi * i / 3 + 0.4
            mb.beam((0, 0, 1.32), (0.42 * cos(a), 0.42 * sin(a), 0.02), 0.035, 0.035, M["iron"])
        mb.cyl((0, 0, 1.32), 0.06, 0.12, M["brass"])
        mb.beam((0, 0, 1.32), tuple(head), 0.05, 0.05, M["iron"])
        # oriented barrel: construct along direction d using local frame
        q = d.to_track_quat('X', 'Z').to_matrix()
        def op(local):
            v = head + q @ Vector(local)
            return (float(v.x), float(v.y), float(v.z))
        # cylinder along local x: approximate with 8-sided
        ring = []
        for sign in (-0.21, 0.21):
            for i in range(12):
                ang = 2 * pi * i / 12
                ring.append(op((sign, 0.17 * cos(ang), 0.17 * sin(ang))))
        faces = []
        for i in range(12):
            j = (i + 1) % 12
            faces.append((i, j, 12 + j, 12 + i))
        faces.append(tuple(range(11, -1, -1))); faces.append(tuple(range(12, 24)))
        mb.raw(ring, faces, M["brass"])
        # lens at front
        lens = [op((0.225, 0.14 * cos(2 * pi * i / 12), 0.14 * sin(2 * pi * i / 12))) for i in range(12)]
        mb.raw(lens, [tuple(range(12))], M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"])
        mb.finish(pos, yaw)
    elif name == "cape_rack":
        for i in range(4):
            a = pi / 2 * i + pi / 4
            mb.beam((0, 0, 0.05), (0.45 * cos(a), 0.45 * sin(a), 0.05), 0.05, 0.05, M["wood_furn"])
        mb.cyl((0, 0, 0.92), 0.035, 1.8, M["wood_furn"])
        mb.beam((-0.35, 0, 1.62), (0.35, 0, 1.62), 0.05, 0.05, M["wood_furn"])
        mb.sphere((0, 0, 1.86), 0.06, M["wood_furn"], segs=8, rings=5)
        for sx, tilt in [(-0.34, 0.2), (0.32, -0.15)]:
            mb.cyl((sx, 0.02, 1.68), 0.14, 0.022, M["black"], segs=14)
            mb.cyl((sx, 0.02, 1.79), 0.1, 0.22, M["black"], segs=14)
        # capes hanging from crossbar (black cloth masses)
        for cx, w in [(-0.2, 0.36), (0.12, 0.3)]:
            mb.cyl((cx, 0.05, 1.02), w * 0.55, 1.1, M["black"], segs=8, r2=w * 0.28)
            mb.box((cx, 0.05, 1.5), (w, 0.12, 0.2), M["black"])
        mb.box((0.12, 0.11, 0.85), (0.16, 0.02, 0.7), M["trunk_red"])
        mb.finish(pos, yaw)
    elif name.startswith("workbench"):
        top = 0.92
        room = it.get("room_side", -1 if pos[0] > 0 else 1)
        mb.box((0, 0, top - 0.04), (0.85, 2.2, 0.08), M["wood_furn"])
        for sx in (-0.35, 0.35):
            for sy in (-1.0, 1.0):
                mb.box((sx, sy, (top - 0.08) / 2), (0.08, 0.08, top - 0.08), M["wood_furn"])
        mb.box((0, 0, 0.28), (0.72, 1.9, 0.05), M["wood_furn"])
        # bench-top and lower-shelf clutter: boxes, cases, bottles, jars, cups
        mb.box((0.05, -0.58, top + 0.11), (0.45, 0.5, 0.22), M["trunk_red"])
        mb.box((-0.08, 0.43, top + 0.09), (0.4, 0.52, 0.18), M["wood_furn"])
        mb.box((0.12, 0.82, top + 0.07), (0.32, 0.28, 0.14), M["leather"])
        mb.torus((0.0, -0.05, top + 0.03), 0.16, 0.025, M["canvas"], axis='z')
        for (bx, by_, bz, br, bh, bm) in [(-0.22, 0.72, top + 0.13, 0.035, 0.2, "brass"),
                                           (-0.16, 0.82, top + 0.1, 0.028, 0.15, "iron"),
                                           (0.2, -0.12, top + 0.08, 0.09, 0.16, "trunk_teal"),
                                           (-0.18, -0.1, top + 0.1, 0.04, 0.18, "brass")]:
            mb.cyl((bx, by_, bz), br, bh, M[bm], segs=8)
        for (bx, by_, bw, bd, bh, bm) in [(-0.05, -0.65, 0.42, 0.35, 0.2, "leather"),
                                           (0.05, 0.55, 0.4, 0.42, 0.22, "trunk_teal"),
                                           (-0.04, -0.12, 0.36, 0.38, 0.18, "wood_furn")]:
            mb.box((bx, by_, 0.305 + bh / 2), (bw, bd, bh), M[bm])
        for (bx, by_, bz, br, bh, bm) in [(-0.1, -0.85, 0.51, 0.035, 0.16, "brass"),
                                           (0.08, 0.15, 0.5, 0.03, 0.14, "iron")]:
            mb.cyl((bx, by_, bz), br, bh, M[bm], segs=8)
        # chain drapes with padlocks from the room-side front edge to the floor
        fx = room * 0.435
        for yy, links, pad in [(-0.62, 10, True), (0.05, 10, True), (0.7, 9, False)]:
            for k in range(links):
                z = top - 0.08 - k * 0.085
                mb.torus((fx + room * 0.02, yy, z), 0.042, 0.011, M["iron"],
                         axis=('x' if k % 2 else 'y'), segs=8, sides=4)
            if pad:
                mb.box((fx + room * 0.03, yy, 0.06), (0.07, 0.08, 0.1), M["brass"])
        # chain pile and trailing rope at the bench foot
        for i in range(3):
            mb.torus((room * (0.64 + 0.02 * i), -0.25 + 0.06 * i, 0.025 + 0.025 * i),
                     0.11 - 0.015 * i, 0.022, M["iron"], axis='z', segs=12, sides=5)
        mb.beam((room * 0.6, 0.25, 0.025), (room * 0.78, 0.65, 0.02), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name == "vanishing_cabinet":
        mb.box((0, 0, 0.09), (1.0, 0.55, 0.18), M["wood_furn"])
        mb.box((0, 0, 2.0), (1.06, 0.6, 0.1), M["wood_furn"])
        for sx in (-0.47, 0.47):
            mb.box((sx, 0, 1.04), (0.06, 0.55, 1.85), M["wood_furn"])
        mb.box((0, -0.245, 1.04), (0.94, 0.06, 1.85), M["velvet_dark"])
        mb.box((0, -0.205, 1.04), (0.84, 0.03, 1.75), M["trunk_red"])
        for z in (0.62, 1.1, 1.58):
            mb.box((0, -0.18, z), (0.88, 0.05, 0.04), M["wood_furn"])
        for z, w in [(0.9, 0.2), (1.35, 0.15), (1.75, 0.18)]:
            mb.box((-0.2, -0.17, z + 0.11), (w, 0.14, 0.2), M["brass"] if z > 1.2 else M["trunk_teal"])
            mb.box((0.18, -0.17, z + 0.09), (0.14, 0.12, 0.16), M["wood_furn"])
        mb.box((0, 0.255, 1.04), (0.86, 0.02, 1.75), M["glass"])
        mb.box((0, 0.27, 1.04), (0.04, 0.04, 1.8), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "backdrops_bundle":
        cols = ["canvas", "canvas_red", "canvas_blue", "canvas_green", "canvas"]
        specs = [(-0.28, 0.0, 0.11, 2.62, 0.10), (-0.13, 0.08, 0.10, 2.72, 0.06), (0.02, 0.03, 0.115, 2.66, 0.0),
                 (0.17, 0.08, 0.10, 2.55, 0.08), (0.3, 0.02, 0.09, 2.45, 0.12)]
        for (x, y, r, h, lean) in specs:
            top = (x + lean * 0.4, y - h * sin(radians(11)), h)
            mb.beam((x, y, 0.0), top, r * 2, r * 2, M[cols[specs.index((x, y, r, h, lean)) % len(cols)]])
        mb.finish(pos, yaw)
    elif name == "fortune_table":
        mb.cyl((0, 0, 0.76), 0.475, 0.045, M["cloth_tan"], segs=22)
        mb.cyl((0, 0, 0.52), 0.53, 0.52, M["cloth_tan"], segs=22, r2=0.475)
        mb.cyl((0, 0, 0.25), 0.075, 0.5, M["wood_furn"])
        mb.cyl((0, 0, 0.025), 0.3, 0.05, M["wood_furn"], segs=16)
        mb.finish(pos, yaw)
    elif name == "crystal_ball":
        mb.cyl((0, 0, 0.01), 0.12, 0.02, M["brass"], segs=16)
        mb.cyl((0, 0, 0.06), 0.05, 0.1, M["brass"]); mb.torus((0, 0, 0.12), 0.075, 0.015, M["brass"], segs=14)
        mb.sphere((0, 0, 0.22), 0.135, M["glass"], segs=16, rings=10)
        mb.finish(pos, yaw)
    elif name.startswith("candlestick"):
        mb.cyl((0, 0, 0.012), 0.055, 0.024, M["brass"], segs=12)
        mb.cyl((0, 0, 0.11), 0.016, 0.18, M["brass"])
        mb.cyl((0, 0, 0.22), 0.032, 0.03, M["brass"])
        mb.cyl((0, 0, 0.32), 0.019, 0.18, M["candle"], segs=10)
        mb.cyl((0, 0, 0.425), 0.011, 0.045, M["flame"], segs=6, r2=0.0)
        mb.finish(pos, yaw)
    elif name in ("table_lantern", "floor_lantern"):
        mb.cyl((0, 0, 0.015), 0.11, 0.03, M["brass"], segs=12)
        mb.cyl((0, 0, 0.16), 0.085, 0.26, M["glass"], segs=10)
        mb.cyl((0, 0, 0.12), 0.032, 0.13, M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"], segs=8)
        mb.cyl((0, 0, 0.31), 0.1, 0.05, M["brass"], segs=12, r2=0.06)
        mb.torus((0, 0, 0.39), 0.07, 0.012, M["brass"], axis='y', segs=12)
        for i in range(4):
            a = pi / 2 * i + pi / 4
            mb.beam((0.06 * cos(a), 0.06 * sin(a), 0.03), (0.075 * cos(a), 0.075 * sin(a), 0.29), 0.015, 0.015, M["brass"])
        mb.finish(pos, yaw)
    elif name == "tarot_cards":
        import random
        random.seed(7)
        for i in range(9):
            x = random.uniform(-0.26, 0.26); y = random.uniform(-0.2, 0.2); a = random.uniform(-0.9, 0.9)
            mb.box((x, y, 0.002), (0.058, 0.088, 0.003), M["paper"], rot=(0, 0, a))
        mb.finish(pos, yaw)
    elif name.startswith(("trunk_", "suitcase_")):
        col = M["leather"] if (name.startswith("suitcase") or name in ("trunk_g", "trunk_h", "trunk_i")) else (M["trunk_red"] if name in ("trunk_a", "trunk_b", "trunk_c") else M["trunk_teal"])
        sx, sy, sz = it["size"]
        h = sz
        mb.box((0, 0, h * 0.5), (sx * 0.96, sy * 0.96, h * 0.86), col)
        mb.box((0, 0, h * 0.93), (sx, sy, h * 0.14), col)
        for cxp in (-sx / 2, sx / 2):
            for cyp in (-sy / 2, sy / 2):
                mb.box((cxp, cyp, h * 0.5), (0.045, 0.045, h * 0.95), M["brass"])
        for bx in (-sx * 0.25, sx * 0.25):
            mb.box((bx, 0, h * 0.5), (0.05, sy * 0.98, h * 0.9), M["leather"] if col != M["leather"] else M["wood_furn"])
        mb.torus((0, sy / 2, h * 0.55), 0.05, 0.012, M["brass"], axis='x', segs=10)
        mb.finish(pos, yaw)
    elif name.startswith("crate"):
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz / 2), (sx * 0.9, sy * 0.9, sz * 0.9), M["canvas"])
        for e in (-1, 1):
            mb.box((e * sx * 0.44, sy / 2, sz * 0.5), (0.06, 0.04, sz), M["wood_furn"])
            mb.box((e * sx * 0.44, -sy / 2, sz * 0.5), (0.06, 0.04, sz), M["wood_furn"])
            mb.box((sx / 2, e * sy * 0.44, sz * 0.5), (0.04, 0.06, sz), M["wood_furn"])
            mb.box((-sx / 2, e * sy * 0.44, sz * 0.5), (0.04, 0.06, sz), M["wood_furn"])
            mb.box((0, e * sy * 0.47, sz * 0.22), (sx, 0.035, 0.06), M["wood_furn"])
            mb.box((0, e * sy * 0.47, sz * 0.78), (sx, 0.035, 0.06), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name.startswith("ladder"):
        sx, sy, sz = it["size"]
        if name == "ladder_left":
            for e in (-1, 1):
                mb.box((e * sx * 0.42, 0, sz / 2), (0.055, 0.07, sz), M["wood_furn"])
            for i in range(7):
                mb.cyl((0, 0, 0.25 + i * (sz - 0.5) / 6), 0.025, sx * 0.84, M["wood_furn"], axis='x', segs=8)
            mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
        else:
            # A-frame step-ladder with a box on a step
            half = sy / 2
            for e in (-1, 1):
                for ex in (-sx * 0.42, sx * 0.42):
                    mb.beam((ex, e * half, 0.0), (ex * 0.7, 0.0, sz), 0.05, 0.06, M["wood_furn"])
                for k in range(5):
                    z = 0.25 + k * (sz - 0.35) / 5
                    t = z / sz
                    mb.box((0, e * half * (1 - t * 0.65), z), (sx * 0.86, 0.22, 0.035), M["wood_furn"])
            mb.box((0.1, half * 0.35, sz * 0.55), (0.3, 0.26, 0.18), M["trunk_teal"])
            mb.finish(pos, yaw)
    elif name.startswith("frames"):
        sx, sy, sz = it["size"]
        for i, (dx, w, h, yoff) in enumerate([(-0.22, 0.42, sz, 0.0), (0.12, 0.36, sz * 0.86, 0.05), (0.3, 0.26, sz * 0.7, 0.09)]):
            mb.box((dx, yoff, h / 2), (w, 0.05, h), M["wood_furn"])
            mb.box((dx, yoff - 0.032, h / 2), (w * 0.75, 0.02, h * 0.82), M["canvas"])
        mb.finish(pos, yaw, tilt_x=it.get("tilt_x", 0))
    elif name.startswith("chains"):
        sx, sy, sz = it["size"]
        import random
        random.seed(hash(name) % 1000)
        for i in range(6):
            x = -sx / 2 + sx * (i + 0.5) / 6
            length = random.uniform(0.45, 0.95)
            for k in range(int(length / 0.09)):
                mb.torus((x, 0, -k * 0.09 - 0.05), 0.045, 0.012, M["iron"], axis=('x' if k % 2 else 'z'), segs=8, sides=4)
            mb.box((x, -0.02, 0.02), (0.03, 0.06, 0.05), M["iron"])
        mb.finish(pos, yaw)
    elif name.startswith("hoop"):
        mb.torus((0, 0, 0), 0.25, 0.025, M["iron"], axis='x', segs=20, sides=6)
        mb.finish(pos, yaw)
    elif name.startswith("birdcage_resting"):
        # same body as the hanging cage, base ring underside at local z = 0, dome top at 0.62
        cage_top = 0.36
        mb.cyl((0, 0, cage_top + 0.04), 0.2, 0.03, M["brass"], segs=12)
        mb.cyl((0, 0, cage_top + 0.16), 0.19, 0.2, M["brass"], segs=10, r2=0.04)
        mb.cyl((0, 0, cage_top - 0.345), 0.2, 0.03, M["brass"], segs=12)
        mb.cyl((0, 0, cage_top - 0.18), 0.012, 0.36, M["brass"], segs=6)
        for i in range(8):
            a = 2 * pi * i / 8
            mb.beam((0.185 * cos(a), 0.185 * sin(a), cage_top - 0.35), (0.185 * cos(a), 0.185 * sin(a), cage_top + 0.04),
                    0.014, 0.014, M["brass"])
        mb.torus((0, 0, cage_top + 0.02), 0.11, 0.012, M["iron"], axis='y', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("birdcage"):
        drop = it.get("drop", 1.2)
        # dome top sits exactly at anchor - drop; cage body extends 0.62 below it
        cage_top = -drop - 0.26
        chain_len = -cage_top - 0.02
        mb.cyl((0, 0, -chain_len / 2), 0.012, chain_len, M["iron"], segs=6)
        mb.cyl((0, 0, cage_top + 0.04), 0.2, 0.03, M["brass"], segs=12)
        mb.cyl((0, 0, cage_top + 0.16), 0.19, 0.2, M["brass"], segs=10, r2=0.04)
        mb.cyl((0, 0, cage_top - 0.345), 0.2, 0.03, M["brass"], segs=12)
        mb.cyl((0, 0, cage_top - 0.18), 0.012, 0.36, M["brass"], segs=6)
        for i in range(8):
            a = 2 * pi * i / 8
            mb.beam((0.185 * cos(a), 0.185 * sin(a), cage_top - 0.35), (0.185 * cos(a), 0.185 * sin(a), cage_top + 0.04),
                    0.014, 0.014, M["brass"])
        mb.torus((0, 0, cage_top + 0.02), 0.11, 0.012, M["iron"], axis='y', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("pier_lantern"):
        mb.cyl((0, 0, 0.0), 0.075, 0.26, M["glass"], segs=10)
        mb.cyl((0, 0, -0.03), 0.03, 0.13, M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"], segs=8)
        mb.cyl((0, 0, -0.145), 0.095, 0.04, M["iron"], segs=10)
        mb.cyl((0, 0, 0.145), 0.09, 0.05, M["iron"], segs=10, r2=0.04)
        mb.torus((0, 0, 0.2), 0.05, 0.01, M["iron"], axis='y', segs=10)
        for i in range(4):
            a = pi / 2 * i + pi / 4
            mb.beam((0.07 * cos(a), 0.07 * sin(a), -0.13), (0.07 * cos(a), 0.07 * sin(a), 0.13), 0.015, 0.015, M["iron"])
        mb.beam((0, 0, 0.2), (0.15, 0, 0.30), 0.035, 0.035, M["iron"])
        mb.finish(pos, yaw)
    elif name == "workbench_lamp":
        mb.cyl((0, 0, 0.015), 0.09, 0.03, M["brass"], segs=12)
        mb.beam((0, 0, 0.03), (0, 0.02, 0.26), 0.025, 0.025, M["brass"])
        mb.beam((0, 0.02, 0.26), (0, 0.18, 0.24), 0.025, 0.025, M["brass"])
        mb.cyl((0, 0.2, 0.21), 0.11, 0.1, M["brass"], segs=12, r2=0.04)
        mb.sphere((0, 0.2, 0.15), 0.032, M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"], segs=8, rings=5)
        mb.finish(pos, yaw)
    elif name.startswith("hanging_lantern") or name.startswith("door_lantern"):
        drop = it.get("drop", 0.0)
        if name.startswith("hanging"):
            chain = drop
            mb.cyl((0, 0, -chain / 2), 0.012, chain, M["iron"], segs=6)
            top = -chain
        else:
            top = 0.0
            mb.beam((0, 0, 0.0), (0, 0.25, 0.0), 0.03, 0.03, M["iron"])
        mb.torus((0, 0, top - 0.04), 0.05, 0.01, M["iron"], axis='y', segs=10)
        mb.cyl((0, 0, top - 0.15), 0.085, 0.05, M["brass"], segs=10, r2=0.04)
        mb.cyl((0, 0, top - 0.33), 0.075, 0.28, M["glass"], segs=10)
        mb.cyl((0, 0, top - 0.36), 0.03, 0.14, M["bulb_on"] if M["bulb_on"]["_on"] else M["bulb_off"], segs=8)
        mb.cyl((0, 0, top - 0.48), 0.09, 0.04, M["brass"], segs=10)
        for i in range(4):
            a = pi / 2 * i + pi / 4
            mb.beam((0.07 * cos(a), 0.07 * sin(a), top - 0.47), (0.07 * cos(a), 0.07 * sin(a), top - 0.18), 0.013, 0.013, M["brass"])
        mb.finish(pos, yaw)
    elif name.startswith("wall_shelf"):
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz / 2), (0.03, sy, sz), M["wood_furn"])
        for ey in (-sy / 2, sy / 2):
            mb.box((-sx * 0.25, ey, sz / 2), (sx, 0.05, sz), M["wood_furn"])
        levels = [0.12, 0.55, 0.98, 1.41, 1.84]
        for lz in levels:
            mb.box((-sx * 0.22, 0, lz), (sx, sy, 0.04), M["wood_furn"])
        cols = ["trunk_red", "trunk_teal", "canvas", "leather", "wood_furn"]
        import random
        random.seed(hash(name) % 1000)
        for li, lz in enumerate(levels[:-1]):
            yy = -sy / 2 + 0.18
            while yy < sy / 2 - 0.12:
                bw = random.uniform(0.18, 0.34); bh = random.uniform(0.14, min(0.32, levels[li + 1] - lz - 0.08))
                mb.box((-sx * 0.24, yy + bw / 2, lz + 0.02 + bh / 2), (sx * 0.72, bw * 0.92, bh), M[cols[random.randrange(len(cols))]])
                yy += bw + random.uniform(0.05, 0.12)
        mb.finish(pos, yaw)
    elif name.startswith(("rope_coil", "rope_floor")):
        for i, (r, z) in enumerate([(0.17, 0.025), (0.155, 0.06), (0.135, 0.095)]):
            mb.torus((0.01 * (i - 1), -0.01 * i, z), r, 0.026, M["rope"], axis='z', segs=14, sides=5)
        mb.beam((0.16, 0.02, 0.03), (0.3, 0.1, 0.02), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name.startswith("chains_floor"):
        for i in range(3):
            mb.torus((0.06 * (i - 1), 0.03 * i, 0.025 + 0.01 * i), 0.11 - 0.015 * i, 0.022, M["iron"], axis='z', segs=12, sides=5)
        mb.beam((0.12, 0.02, 0.02), (0.28, 0.12, 0.015), 0.04, 0.04, M["iron"])
        mb.finish(pos, yaw)
    elif name.startswith("hooks_wall"):
        mb.box((0, -0.02, 0), (0.5, 0.04, 0.05), M["iron"])
        for k in range(4):
            x = -0.18 + k * 0.12
            mb.beam((x, 0.03, 0), (x, 0.13, 0.02), 0.035, 0.035, M["iron"])
            mb.torus((x, 0.11, -0.1), 0.05, 0.013, M["iron"], axis='y', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name == "diamond_box":
        for sx in (-0.2, 0.2):
            for sy in (-0.15, 0.15):
                mb.box((sx, sy, 0.45), (0.05, 0.05, 0.9), M["wood_furn"])
        mb.box((0, 0, 0.92), (0.5, 0.4, 0.04), M["wood_furn"])
        mb.box((0, 0, 1.25), (0.5, 0.4, 0.58), M["wood_furn"])
        mb.box((0, 0.202, 1.25), (0.3, 0.02, 0.3), M["black"], rot=(0, pi / 4, 0))
        mb.box((0, 0.215, 1.25), (0.26, 0.02, 0.26), M["brass"], rot=(0, pi / 4, 0))
        mb.box((0, 0.222, 1.25), (0.2, 0.02, 0.2), M["black"], rot=(0, pi / 4, 0))
        mb.beam((-0.24, 0.18, 1.38), (0.24, 0.18, 1.1), 0.045, 0.02, M["trunk_red"])
        mb.finish(pos, yaw)
    elif name == "side_table":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz - 0.04), (sx, sy, 0.08), M["wood_furn"])
        for ex in (-sx / 2 + 0.06, sx / 2 - 0.06):
            for ey in (-sy / 2 + 0.08, sy / 2 - 0.08):
                mb.box((ex, ey, (sz - 0.08) / 2), (0.07, 0.07, sz - 0.08), M["wood_furn"])
        mb.box((0, 0, sz + 0.12), (0.34, 0.4, 0.24), M["trunk_red"])
        mb.box((0, 0, sz + 0.245), (0.36, 0.42, 0.03), M["brass"])
        mb.box((0.02, -0.34, sz + 0.03), (0.24, 0.18, 0.06), M["paper"])
        mb.finish(pos, yaw)
    elif name == "prop_table":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz - 0.04), (sx, sy, 0.08), M["wood_furn"])
        for ex in (-sx / 2 + 0.06, sx / 2 - 0.06):
            for ey in (-sy / 2 + 0.08, sy / 2 - 0.08):
                mb.box((ex, ey, (sz - 0.08) / 2), (0.07, 0.07, sz - 0.08), M["wood_furn"])
        mb.box((0, 0, 0.22), (sx * 0.85, sy * 0.9, 0.05), M["wood_furn"])
        mb.box((0.02, 0.45, sz + 0.09), (0.3, 0.28, 0.18), M["trunk_red"])
        mb.box((0.04, -0.45, sz + 0.07), (0.26, 0.24, 0.14), M["leather"])
        mb.finish(pos, yaw)
    elif name == "arch_lantern":
        mb.cyl((0, 0, 0.04), 0.12, 0.08, M["wood_furn"], segs=10)
        mb.box((0, 0, 0.3), (0.34, 0.26, 0.44), M["black"])
        mb.cyl((0, 0, 0.52), 0.16, 0.12, M["black"], axis='x', segs=12, r2=0.16)
        mb.box((0, 0.132, 0.3), (0.24, 0.02, 0.32), M["brass"])
        mb.cyl((0, 0, 0.3), 0.07, 0.02, M["brass"], axis='y', segs=12)
        mb.finish(pos, yaw)
    elif name.startswith("chair_left"):
        mb.box((0, 0, 0.45), (0.44, 0.44, 0.05), M["wood_furn"])
        mb.box((0, -0.2, 0.72), (0.42, 0.05, 0.55), M["wood_furn"])
        for ex in (-0.19, 0.19):
            for ey in (-0.19, 0.19):
                mb.box((ex, ey, 0.225), (0.045, 0.045, 0.45), M["wood_furn"])
        mb.finish(pos, yaw)
    elif name.startswith("stool"):
        mb.cyl((0, 0, 0.47), 0.2, 0.05, M["wood_furn"], segs=12)
        for i in range(3):
            a = 2 * pi * i / 3 + 0.3
            mb.beam((0, 0, 0.45), (0.17 * cos(a), 0.17 * sin(a), 0.0), 0.045, 0.045, M["wood_furn"])
        mb.finish(pos, yaw)
    elif name == "entrance_chest_table":
        sx, sy, sz = it["size"]
        mb.box((0, 0, sz - 0.04), (sx, sy, 0.08), M["wood_furn"])
        for ex in (-sx / 2 + 0.05, sx / 2 - 0.05):
            for ey in (-sy / 2 + 0.07, sy / 2 - 0.07):
                mb.box((ex, ey, (sz - 0.08) / 2), (0.06, 0.06, sz - 0.08), M["wood_furn"])
        mb.box((0.02, -0.18, sz + 0.09), (0.36, 0.42, 0.18), M["leather"])
        mb.box((0.02, -0.18, sz + 0.2), (0.38, 0.44, 0.04), M["wood_furn"])
        mb.box((0.0, 0.28, sz + 0.2), (0.32, 0.3, 0.4), M["wood_furn"])
        mb.box((0.0, 0.435, sz + 0.2), (0.22, 0.02, 0.22), M["brass"])
        mb.finish(pos, yaw)
    elif name == "pulley_right":
        mb.cyl((0, 0, -0.47), 0.014, 0.94, M["rope"], segs=6)
        mb.box((0, 0, -1.10), (0.2, 0.14, 0.32), M["wood_furn"])
        mb.cyl((0, 0, -1.10), 0.11, 0.06, M["wood_furn"], axis='x', segs=14)
        mb.torus((0, 0, -1.10), 0.12, 0.02, M["iron"], axis='x', segs=14, sides=4)
        mb.cyl((-0.14, 0, -1.64), 0.014, 0.76, M["rope"], segs=6)
        mb.cyl((0.14, 0, -1.66), 0.014, 0.80, M["rope"], segs=6)
        mb.torus((0.14, 0, -2.08), 0.06, 0.014, M["iron"], axis='x', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name == "backdrops_room_bundle":
        cols = ["canvas_blue", "canvas_red", "canvas"]
        for i, (dx, dy, h, r) in enumerate([(-0.10, 0.0, 2.25, 0.075), (0.0, -0.12, 2.50, 0.10), (0.08, 0.10, 2.35, 0.08)]):
            mb.cyl((dx, dy, h / 2), r, h, M[cols[i]], segs=10)
        mb.finish(pos, yaw, tilt_y=it.get("tilt_y", -11))
    elif name == "rolled_poles_left":
        import math as _m
        cols = ["canvas", "canvas_blue", "canvas_red"]
        for i, (dx, h, r) in enumerate([(-0.14, 2.2, 0.075), (0.0, 2.4, 0.085), (0.14, 2.3, 0.07)]):
            mb.cyl((dx, 0.02 * i, h / 2), r, h, M[cols[i]], segs=10)
        mb.finish(pos, yaw, tilt_y=it.get("tilt_y", 25))
    elif name == "tub_left":
        mb.cyl((0, 0, 0.225), 0.23, 0.45, M["wood_furn"], segs=12, r2=0.25)
        for z in (0.1, 0.35):
            mb.torus((0, 0, z), 0.245, 0.018, M["iron"], axis='z', segs=14, sides=4)
        mb.cyl((0, 0, 0.44), 0.235, 0.02, M["leather"], segs=12)
        mb.finish(pos, yaw)
    elif name == "bench_jug_left":
        mb.cyl((0, 0, 0.1), 0.075, 0.2, M["iron"], segs=10, r2=0.055)
        mb.cyl((0, 0, 0.22), 0.055, 0.04, M["iron"], segs=10)
        mb.beam((0.06, 0, 0.12), (0.12, 0, 0.2), 0.035, 0.03, M["iron"])
        mb.torus((-0.08, 0, 0.13), 0.055, 0.012, M["iron"], axis='y', segs=10, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("post_rope"):
        mb.torus((0, 0, -0.35), 0.16, 0.03, M["rope"], axis='x', segs=14, sides=5)
        mb.torus((0.03, 0, -0.02), 0.14, 0.03, M["rope"], axis='x', segs=14, sides=5)
        mb.beam((0.02, 0.08, 0.15), (0.02, 0.2, -0.15), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name.startswith("post_chain"):
        mb.box((0, 0, 0.0), (0.05, 0.07, 0.09), M["iron"])
        for k in range(5):
            z = -0.07 - k * 0.09
            mb.torus((0.02, 0, z), 0.045, 0.011, M["iron"], axis=('x' if k % 2 else 'y'), segs=8, sides=4)
        # large oval ring/weight at the chain end
        mb.torus((0.0, 0, -0.60), 0.085, 0.018, M["iron"], axis='x', segs=14, sides=5, )
        mb.finish(pos, yaw)
    elif name.startswith("post_ring"):
        mb.box((0, 0, 0.0), (0.05, 0.07, 0.08), M["iron"])
        mb.torus((0.0, 0, -0.14), 0.12, 0.02, M["iron"], axis='x', segs=14, sides=5)
        mb.finish(pos, yaw)
    elif name == "post_ladle_left":
        mb.box((0, 0, 0.0), (0.04, 0.07, 0.07), M["iron"])
        mb.beam((0, 0, 0.0), (-0.02, 0, -0.10), 0.025, 0.025, M["iron"])
        mb.cyl((-0.02, 0, -0.19), 0.07, 0.11, M["iron"], segs=10, r2=0.05)
        mb.finish(pos, yaw)
    elif name.startswith("beam_rope"):
        mb.box((0, 0, 0.0), (0.06, 0.07, 0.07), M["iron"])
        mb.beam((0, 0, 0.0), (0, 0, -0.22), 0.03, 0.03, M["rope"])
        mb.torus((0, 0, -0.30), 0.11, 0.025, M["rope"], axis='x', segs=14, sides=5)
        mb.beam((0.01, 0.06, -0.36), (0.02, 0.12, -0.72), 0.045, 0.04, M["rope"])
        mb.finish(pos, yaw)
    elif name.startswith("workbench_kettle"):
        mb.cyl((0, 0, 0.10), 0.10, 0.18, M["iron"], segs=12, r2=0.085)
        mb.cyl((0, 0, 0.20), 0.055, 0.025, M["brass"], segs=10)
        mb.sphere((0, 0, 0.225), 0.018, M["brass"], segs=8, rings=5)
        mb.beam((0.08, 0, 0.14), (0.19, 0, 0.19), 0.035, 0.03, M["iron"])
        mb.torus((-0.02, 0, 0.20), 0.085, 0.012, M["iron"], axis='x', segs=12, sides=4)
        mb.finish(pos, yaw)
    elif name.startswith("bench_tools"):
        for dx, dy, a in ((-0.06, 0.0, 0.2), (0.02, 0.07, -0.5), (0.08, -0.05, 0.9)):
            mb.beam((dx, dy, 0.01), (dx + 0.16 * cos(a), dy + 0.16 * sin(a), 0.01), 0.018, 0.018, M["iron"])
            mb.beam((dx, dy, 0.02), (dx + 0.05 * cos(a), dy + 0.05 * sin(a), 0.02), 0.035, 0.03, M["wood_furn"])
        mb.finish(pos, yaw)
    elif name.startswith("table_beads"):
        for k in range(8):
            ang = k * 0.7
            mb.sphere((0.06 * cos(ang), 0.05 * sin(ang), 0.012), 0.015, M["brass"], segs=6, rings=4)
        mb.finish(pos, yaw)
    elif name.startswith("table_key"):
        mb.beam((0, 0, 0.008), (0.11, 0.02, 0.008), 0.012, 0.008, M["brass"])
        mb.torus((0.115, 0.022, 0.008), 0.02, 0.005, M["brass"], axis='z', segs=10, sides=4)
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
    elif name == "hatbox_left_entrance":
        mb.cyl((0, 0, 0.14), 0.18, 0.28, M["leather"], segs=14)
        mb.cyl((0, 0, 0.29), 0.185, 0.03, M["leather"], segs=14)
        mb.torus((0, 0, 0.20), 0.182, 0.01, M["brass"], segs=14, sides=4)
        mb.finish(pos, yaw)
    else:
        return None

def build_items():
    for it in LAYOUT["items"]:
        if it["id"] == "human_scale_figure":
            build_human(it["pos"], it.get("yaw", 0))
        else:
            build_item(it)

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
        bg.inputs[0].default_value = (0.52, 0.68, 0.95, 1.0); bg.inputs[1].default_value = 3.0
    else:
        bg.inputs[0].default_value = (0.035, 0.055, 0.13, 1.0); bg.inputs[1].default_value = 0.10

def build_lights(state):
    if state == "afternoon":
        add_sun("sun", (-0.82, 0.15, -0.51), 10.0, (1.0, 0.95, 0.86), 1.2)
    else:
        add_sun("sun", (0.74, 0.12, -0.48), 0.65, (1.0, 0.40, 0.12), 1.5)
        warm = (1.0, 0.68, 0.36)
        # stage spots
        add_spot("spot_stage_left", (2.23, -10.18, 1.97), (1.1, -13.0, 1.45), 800, (1.0, 0.78, 0.52), 32, 0.45, 0.06)
        add_spot("spot_stage_right", (-2.23, -10.18, 1.97), (-1.1, -13.0, 1.45), 800, (1.0, 0.78, 0.52), 32, 0.45, 0.06)
        # hanging lanterns
        add_point("lamp_hang_stage", (0.3, -8.4, 4.95 - 1.0 - 0.33), 460, warm, 0.06)
        add_point("lamp_hang_aisle_a", (1.1, -2.8, 4.95 - 0.8 - 0.33), 960, warm, 0.06)
        add_point("lamp_hang_aisle_b", (-0.9, 2.8, 4.95 - 0.8 - 0.33), 960, warm, 0.06)
        add_point("lamp_hang_work", (-2.8, 2.8, 4.95 - 1.2 - 0.33), 840, warm, 0.06)
        add_point("lamp_hang_entrance", (0.5, 8.4, 4.95 - 1.5 - 0.33), 640, warm, 0.06)
        # fortune table
        add_point("lamp_candle_a", (-2.50, 9.40, 0.78 + 0.44), 35, (1.0, 0.55, 0.22), 0.02)
        add_point("lamp_candle_b", (-1.82, 9.42, 0.78 + 0.44), 35, (1.0, 0.55, 0.22), 0.02)
        add_point("lamp_candle_c", (-1.9, 9.18, 0.78 + 0.44), 35, (1.0, 0.55, 0.22), 0.02)
        add_point("lamp_table_lantern", (-1.88, 9.72, 0.78 + 0.16), 330, warm, 0.05)
        # pier lantern, floor lantern and work lamp
        add_point("lamp_pier", (4.47, 2.8, 2.55), 430, warm, 0.05)
        add_point("lamp_pier_right", (-4.47, 2.8, 2.55), 430, warm, 0.05)
        add_point("lamp_floor_lantern", (-6.05, 2.95, 0.25), 130, warm, 0.05)
        add_point("lamp_workbench", (-6.05, 0.24, 1.02), 55, (1.0, 0.85, 0.65), 0.04)
        # door lanterns
        add_point("lamp_door_left", (3.3, 13.7, 2.5), 270, warm, 0.05)
        add_point("lamp_door_right", (-3.3, 13.7, 2.5), 270, warm, 0.05)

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

def build_scene(state):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    define_materials()
    state_mats(state)
    build_shell()
    build_items()
    fig = bpy.data.objects.get("human_scale_figure")
    if fig: fig.hide_render = True  # scale aid shown in the grey pass only
    setup_world(state)
    build_lights(state)
    apply_x_scale(H.get("x_scale", 1.0))
    setup_render()

def main():
    for state in STATES:
        build_scene(state)
        sc = bpy.context.scene
        sc.view_settings.exposure = 3.55 if state == "afternoon" else 1.82
        SX = H.get("x_scale", 1.0)
        def _sx(p): return (p[0] * SX, p[1], p[2])
        cams = {k: make_camera(k, _sx(v["pos"]), _sx(v["target"]), v["lens"]) for k, v in LAYOUT["cameras"].items()}
        views = ["hero"] if ONLY is None and False else ["hero", "back", "side_right", "side_left"]
        if ONLY:
            views = [ONLY]
        for v in views:
            render_view(cams[v], os.path.join(RENDERS, f"{state}_{v}.png"))
        if ONLY is None:
            # top plan and cutaway (roof hidden)
            for name in ("shell_roof", "shell_trusses"):
                o = bpy.data.objects.get(name)
                if o: o.hide_render = True
            sc.render.resolution_x = 1280; sc.render.resolution_y = 720
            top = make_ortho("top", (0, 0, 22), (0, 0.01, 0), 30)
            top.rotation_euler = (0, 0, radians(90))  # hall length along the wide frame
            saved_exp = sc.view_settings.exposure
            sc.view_settings.exposure = 0.0
            render_view(top, os.path.join(RENDERS, f"{state}_top_plan.png"))
            tr = bpy.data.objects.get("shell_trusses")
            if tr: tr.hide_render = False
            cut = make_camera("cutaway", (8.5 * SX, 14.5, 8.0), (0, -3.0, 1.2), 20)
            sc.view_settings.exposure = 0.4
            render_view(cut, os.path.join(RENDERS, f"{state}_cutaway.png"))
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
            render_view(cams["hero"], os.path.join(RENDERS, f"{state}_grey_hero.png"))
            for o, mats in saved:
                for i, m in enumerate(mats):
                    o.data.materials[i] = m
    print("DONE")

if __name__ == "__main__":
    main()
