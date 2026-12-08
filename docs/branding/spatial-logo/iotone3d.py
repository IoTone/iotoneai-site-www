# IoTone Japan Concept B glyph, re-imagined in 3D: 9 spatial variants.
# Run: Blender -b -P iotone3d.py -- <variant 1..9> <outdir> [frames] [res] [samples]
# Glyph source: concept-b-icon.svg (viewBox 120). Every loop is seamless:
# all motion is a driver of `frame` with whole-number cycles per loop.
import bpy, bmesh, math, sys, random
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:]
V = int(argv[0]); OUT = argv[1]
F = int(argv[2]) if len(argv) > 2 else 72
RES = int(argv[3]) if len(argv) > 3 else 540
SAMPLES = int(argv[4]) if len(argv) > 4 else 48

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, F
sc.render.resolution_x = sc.render.resolution_y = RES
sc.render.fps = 24
sc.render.engine = 'CYCLES'
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
import os
try:
    if os.environ.get("IOT_CPU"): raise RuntimeError("CPU requested")
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'METAL'
    pr.get_devices()
    for d in pr.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as e:
    print("GPU setup failed:", e)
sc.view_settings.view_transform = 'Standard'
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = f"{OUT}/f"

INK = (0.0030, 0.0030, 0.0048)          # 0A0A0F, linear
CYAN = (0.0, 0.871, 1.0)                 # 00F0FF, linear
FRAME = (0.023, 0.026, 0.042)            # 2A2D3A, linear
TAU = math.tau

world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (*INK, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

# ---------------------------------------------------------------- geometry
def P(x, y, d=0.0):
    """SVG (x, y) -> world; glyph lies in XZ facing -Y, d = depth along Y."""
    return Vector(((x - 60) / 50, d, (60 - y) / 50))

def tube(bm, a, b, r, segs=16):
    v = b - a; L = v.length
    if L < 1e-6: return
    M = Matrix.Translation((a + b) / 2) @ v.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=r, depth=L, matrix=M)

def ball(bm, c, r, u=24, v=12):
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r, matrix=Matrix.Translation(c))

def box(bm, c, sx, sy, sz):
    M = Matrix.Translation(c) @ Matrix.Diagonal((sx, sy, sz, 1))
    bmesh.ops.create_cube(bm, size=1.0, matrix=M)

def bar(bm, a, b, w, d):
    """Rectangular bar from a to b (axis-aligned in XZ), width w, depth d."""
    c = (a + b) / 2; v = b - a
    sx = abs(v.x) + w; sz = abs(v.z) + w
    box(bm, c, sx, d, sz)

def obj(name, bm, mat, parent=None, smooth=True):
    me = bpy.data.meshes.new(name)
    if smooth:
        for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    o.data.materials.append(mat)
    if parent: o.parent = parent
    return o

def empty(name, parent=None):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e)
    if parent: e.parent = parent
    return e

def drive(o, path, idx, expr):
    fc = o.driver_add(path, idx) if idx is not None else o.driver_add(path)
    fc.driver.type = 'SCRIPTED'; fc.driver.expression = expr
    return fc

# ---------------------------------------------------------------- materials
def m_emit(name, color, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    nt.links.new(e.outputs[0], o.inputs[0])
    return m

def m_pulse(name, color, lo, hi, cycles=2):
    m = m_emit(name, color, hi)
    e = [n for n in m.node_tree.nodes if n.type == 'EMISSION'][0]
    fc = e.inputs[1].driver_add("default_value")
    fc.driver.type = 'SCRIPTED'
    fc.driver.expression = f"{lo}+({hi}-{lo})*(0.5+0.5*sin(frame*{TAU*cycles/F:.6f}))"
    return m

def m_pbr(name, color, metal=0.0, rough=0.5, transmission=0.0, ior=1.45, emit=None, emit_s=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = transmission
    b.inputs["IOR"].default_value = ior
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_s
    return m

def m_holo(name, color, strength, alpha):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); t = nt.nodes.new('ShaderNodeBsdfTransparent')
    mx = nt.nodes.new('ShaderNodeMixShader'); o = nt.nodes.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    mx.inputs[0].default_value = alpha
    nt.links.new(t.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    return m

# ---------------------------------------------------------------- glyph parts
I_TOP, I_BOT, I_MID = (35, 25), (35, 95), (35, 60)
O = [(58, 30), (92, 30), (92, 90), (58, 90)]
GRID = [30, 50, 70, 90]
DASHES = [(x, min(x + 4, 58)) for x in range(35, 58, 7)]

def trace_segs():
    s = [(I_TOP, I_BOT)]
    s += [(O[i], O[(i + 1) % 4]) for i in range(4)]
    return s

def node_pts():
    return [I_TOP, I_MID, I_BOT] + O

def build_glyph(parent, r_trace, r_node, mt, mn, md, d=0.0, scale=1.0, name="g"):
    """Tubes + spheres version of the glyph."""
    def Q(p, dd=d): return P(*p, dd) * scale
    bm = bmesh.new()
    for a, b in trace_segs(): tube(bm, Q(a), Q(b), r_trace * scale)
    obj(name + "_trace", bm, mt, parent)
    bm = bmesh.new()
    for p in node_pts(): ball(bm, Q(p), r_node * scale)
    obj(name + "_node", bm, mn, parent)
    bm = bmesh.new()
    for x0, x1 in DASHES: tube(bm, Q((x0, 60)), Q((x1, 60)), r_trace * 0.55 * scale)
    ball(bm, Q((58, 60)), r_node * 0.6 * scale)
    obj(name + "_dash", bm, md, parent)

def build_frame(parent, r, mf, mg=None, rg=None, d=0.0, scale=1.0, name="fr"):
    c = [P(10, 10, d), P(110, 10, d), P(110, 110, d), P(10, 110, d)]
    bm = bmesh.new()
    for i in range(4): tube(bm, c[i] * scale, c[(i + 1) % 4] * scale, r * scale, 8)
    for q in c: ball(bm, q * scale, r * scale, 8, 4)
    obj(name, bm, mf, parent)
    if mg:
        bm = bmesh.new()
        for g in GRID:
            tube(bm, P(10, g, d) * scale, P(110, g, d) * scale, rg * scale, 6)
            tube(bm, P(g, 10, d) * scale, P(g, 110, d) * scale, rg * scale, 6)
        obj(name + "_grid", bm, mg, parent)

# ---------------------------------------------------------------- camera & light
def camera(elev_deg=12.0, dist=5.6, lens=50, target=(0, 0, 0)):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = lens
    dist *= 0.8
    e = math.radians(elev_deg); t = Vector(target)
    cam.location = t + Vector((0, -dist * math.cos(e), dist * math.sin(e)))
    cam.rotation_euler = (t - cam.location).to_track_quat('-Z', 'Y').to_euler()
    return cam

def area(loc, energy, size=3.0, color=(1, 1, 1)):
    l = bpy.data.lights.new("a", 'AREA'); l.energy = energy; l.size = size; l.color = color
    o = bpy.data.objects.new("a", l); sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def spin(o, axis=2, turns=1, phase=0.0):
    drive(o, "rotation_euler", axis, f"{phase}+frame*{TAU*turns/F:.6f}")

def wobble(o, axis, amp, cycles=1):
    drive(o, "rotation_euler", axis, f"{amp}*sin(frame*{TAU*cycles/F:.6f})")

# ---------------------------------------------------------------- variants
cyan3 = lambda: m_emit("cyan", CYAN, 3.0)
frame_dim = lambda: m_emit("frame", (0.06, 0.07, 0.10), 1.0)
grid_dim = lambda: m_emit("grid", (0.03, 0.035, 0.05), 1.0)

def v1_neon():
    """Neon tube sculpture: the logo drawn in light, turning in place."""
    rig = empty("rig"); spin(rig)
    build_frame(rig, 0.012, frame_dim(), grid_dim(), 0.004)
    build_glyph(rig, 0.03, 0.1, cyan3(), m_emit("node", CYAN, 4.0), m_pulse("dash", CYAN, 0.6, 4.5))
    camera(10)

def v2_layers():
    """Exploded strata: grid, I, link and O on separate depth planes."""
    rig = empty("rig"); spin(rig)
    build_frame(rig, 0.014, frame_dim(), grid_dim(), 0.005, d=0.6)
    build_glyph(rig, 0.03, 0.1, cyan3(), m_emit("node", CYAN, 4), m_pulse("dash", CYAN, 0.3, 3), d=0.0, name="i")
    # move the O and the dashes forward: rebuild them on their own planes
    for n in ("i_trace", "i_node", "i_dash"): bpy.data.objects.remove(bpy.data.objects[n])
    mt, mn = cyan3(), m_emit("node", CYAN, 4)
    bm = bmesh.new(); tube(bm, P(*I_TOP, 0.2), P(*I_BOT, 0.2), 0.03); obj("I", bm, mt, rig)
    bm = bmesh.new()
    for p in (I_TOP, I_MID, I_BOT): ball(bm, P(*p, 0.2), 0.1)
    obj("In", bm, mn, rig)
    bm = bmesh.new()
    for i in range(4): tube(bm, P(*O[i], -0.6), P(*O[(i + 1) % 4], -0.6), 0.03)
    obj("O", bm, mt, rig)
    bm = bmesh.new()
    for p in O: ball(bm, P(*p, -0.6), 0.1)
    obj("On", bm, mn, rig)
    bm = bmesh.new()  # the link now bridges planes: I (0.2) -> O (-0.6)
    a, b = P(*I_MID, 0.2), P(58, 60, -0.6)
    for k in range(6):
        t0, t1 = k / 6, k / 6 + 0.09
        tube(bm, a.lerp(b, t0), a.lerp(b, t1), 0.017)
    ball(bm, b, 0.06)
    obj("link", bm, m_pulse("dash", CYAN, 0.4, 4), rig)
    bm = bmesh.new()  # pins from O corners back to the grid plane
    for p in O: tube(bm, P(*p, -0.6), P(*p, 0.6), 0.005, 6)
    for p in (I_TOP, I_BOT): tube(bm, P(*p, 0.2), P(*p, 0.6), 0.005, 6)
    obj("pins", bm, m_emit("pin", (0.0, 0.25, 0.3), 1.0), rig)
    rig.rotation_euler.x = 0.0
    camera(18, 6.2)

def v3_cube():
    """Circuit cube: the frame becomes a lattice cube; glyph extruded inside."""
    rig = empty("rig"); spin(rig); wobble(rig, 0, 0.35)
    mf = m_pbr("steel", (0.05, 0.06, 0.08), metal=1, rough=0.35)
    bm = bmesh.new()
    s = 1.0; cs = [Vector((x, y, z)) for x in (-s, s) for y in (-s, s) for z in (-s, s)]
    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            if (a - b).length < 2 * s + 1e-6: tube(bm, a, b, 0.02, 8)
    for c in cs: ball(bm, c, 0.045, 12, 6)
    obj("cube", bm, mf, rig)
    bm = bmesh.new()  # grid on the back and floor faces
    for g in GRID:
        u = (g - 60) / 50
        tube(bm, Vector((-s, s, u)), Vector((s, s, u)), 0.004, 6)
        tube(bm, Vector((u, s, -s)), Vector((u, s, s)), 0.004, 6)
        tube(bm, Vector((-s, u, -s)), Vector((s, u, -s)), 0.004, 6)
        tube(bm, Vector((u, -s, -s)), Vector((u, s, -s)), 0.004, 6)
    obj("grid", bm, grid_dim(), rig)
    mt = m_pbr("trace", (0.0, 0.55, 0.65), metal=0.6, rough=0.25, emit=CYAN, emit_s=0.35)
    bm = bmesh.new()
    for a, b in trace_segs(): bar(bm, P(*a), P(*b), 0.06, 0.22)
    obj("glyph", bm, mt, rig, smooth=False)
    bm = bmesh.new()
    for p in node_pts():
        M = Matrix.Translation(P(*p)) @ Matrix.Rotation(math.pi / 2, 4, 'X')
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.11, radius2=0.11, depth=0.3, matrix=M)
    obj("nodes", bm, m_emit("node", CYAN, 3), rig)
    bm = bmesh.new()
    for x0, x1 in DASHES: box(bm, P(x0 + 2, 60), 4 / 50, 0.14, 0.035)
    obj("dash", bm, m_pulse("dash", CYAN, 0.5, 4), rig, smooth=False)
    area((3, -4, 4), 400); area((-4, 2, 3), 200, color=(0.6, 0.9, 1.0))
    camera(16, 6.6)

def v4_glass():
    """Glass tablet: the glyph suspended in a clear slab, refracting as it turns."""
    rig = empty("rig"); spin(rig)
    glass = m_pbr("glass", (0.92, 0.98, 1.0), rough=0.03, transmission=1.0, ior=1.5)
    bm = bmesh.new(); box(bm, Vector((0, 0, 0)), 2.1, 0.42, 2.1)
    bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=0.05, segments=4, affect='EDGES')
    obj("slab", bm, glass, rig)
    build_glyph(rig, 0.028, 0.085, cyan3(), m_emit("node", CYAN, 4), m_pulse("dash", CYAN, 0.6, 4))
    bm = bmesh.new()  # etched grid on the slab's back face
    for g in GRID:
        tube(bm, P(10, g, 0.205), P(110, g, 0.205), 0.004, 6)
        tube(bm, P(g, 10, 0.205), P(g, 110, 0.205), 0.004, 6)
    obj("etch", bm, m_emit("etch", (0.05, 0.12, 0.16), 1.0), rig)
    # a floor of light lines for the glass to bend
    bm = bmesh.new()
    for k in range(-8, 9):
        tube(bm, Vector((k * 0.5, -4, -1.6)), Vector((k * 0.5, 4, -1.6)), 0.006, 6)
        tube(bm, Vector((-4, k * 0.5, -1.6)), Vector((4, k * 0.5, -1.6)), 0.006, 6)
    obj("floor", bm, m_emit("floor", (0.02, 0.10, 0.13), 1.5))
    area((2, -3, 4), 300, 4); area((-3, 3, 2), 250, 4, (0.6, 0.95, 1.0))
    camera(14, 6.0)
    sc.cycles.max_bounces = 12; sc.cycles.transmission_bounces = 12

def v5_gimbal():
    """Gimbal: three nested frames on three axes around a slowly turning glyph."""
    steel = m_pbr("steel", (0.10, 0.11, 0.14), metal=1, rough=0.28)
    tick = m_emit("tick", CYAN, 3.5)
    def ring(name, half, axis_parent, axis, turns):
        e = empty(name, axis_parent); spin(e, axis, turns)
        c = [Vector((-half, 0, -half)), Vector((half, 0, -half)), Vector((half, 0, half)), Vector((-half, 0, half))]
        bm = bmesh.new()
        for i in range(4): tube(bm, c[i], c[(i + 1) % 4], 0.036, 10)
        obj(name + "_r", bm, steel, e)
        bm = bmesh.new()
        for q in c: ball(bm, q, 0.06, 16, 8)
        obj(name + "_n", bm, tick, e)
        return e
    outer = ring("outer", 1.25, None, 2, 1)
    mid = ring("mid", 1.06, outer, 0, 1)
    inner = ring("inner", 0.88, mid, 1, 2)
    core = empty("core"); spin(core, 2, -1)
    build_glyph(core, 0.028, 0.09, cyan3(), m_emit("node", CYAN, 4), m_pulse("dash", CYAN, 0.6, 4), scale=0.62)
    area((3, -4, 4), 500); area((-4, 1, 2), 250, color=(0.6, 0.9, 1.0))
    camera(12, 6.4)

def v6_voxel():
    """Voxel relief: the glyph rasterised onto its grid and raised as blocks."""
    rig = empty("rig"); spin(rig)
    def dseg(p, a, b):
        p, a, b = Vector(p), Vector(a), Vector(b); ab = b - a
        t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
        return (p - (a + ab * t)).length
    cell = 5.0; n = 20
    tiles, glow, nodes = bmesh.new(), bmesh.new(), bmesh.new()
    s = cell / 50 * 0.92
    for i in range(n):
        for j in range(n):
            cx, cy = 10 + cell * (i + 0.5), 10 + cell * (j + 0.5)
            dn = min((Vector((cx, cy)) - Vector(p)).length for p in node_pts())
            dt = min(dseg((cx, cy), a, b) for a, b in trace_segs())
            dd = min(dseg((cx, cy), (x0, 60), (x1, 60)) for x0, x1 in DASHES)
            base = P(cx, cy)
            if dn <= 5.0:
                h = 0.42; box(nodes, base + Vector((0, -h / 2, 0)), s, h, s)
            elif dt <= 2.6:
                h = 0.24; box(glow, base + Vector((0, -h / 2, 0)), s, h, s)
            elif dd <= 1.8:
                h = 0.12; box(glow, base + Vector((0, -h / 2, 0)), s, h, s)
            else:
                h = 0.04; box(tiles, base + Vector((0, -h / 2, 0)), s, h, s)
    obj("tiles", tiles, m_pbr("tile", (0.035, 0.04, 0.06), metal=0.5, rough=0.5), rig, smooth=False)
    obj("glow", glow, m_pbr("vox", (0.0, 0.5, 0.6), metal=0.2, rough=0.35, emit=CYAN, emit_s=0.25), rig, smooth=False)
    obj("nodes", nodes, m_pulse("node", CYAN, 1.2, 3.5), rig, smooth=False)
    area((3, -4, 5), 500); area((-4, -1, 2), 200, color=(0.6, 0.9, 1.0))
    camera(28, 6.0)

def v7_chrome():
    """Chrome object: machined bars with lit cyan nodes, on a dark mirror."""
    rig = empty("rig"); spin(rig)
    chrome = m_pbr("chrome", (0.9, 0.93, 0.96), metal=1, rough=0.08)
    bm = bmesh.new()
    for a, b in trace_segs(): bar(bm, P(*a), P(*b), 0.075, 0.16)
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.012, segments=3, affect='EDGES')
    obj("bars", bm, chrome, rig)
    bm = bmesh.new()
    for p in node_pts():
        M = Matrix.Translation(P(*p)) @ Matrix.Rotation(math.pi / 2, 4, 'X')
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.12, radius2=0.12, depth=0.2, matrix=M)
    obj("collars", bm, chrome, rig)
    bm = bmesh.new()
    for p in node_pts(): ball(bm, P(*p, -0.1), 0.075)
    obj("lights", bm, m_emit("node", CYAN, 5), rig)
    bm = bmesh.new()
    for x0, x1 in DASHES: box(bm, P(x0 + 2, 60), 4 / 50, 0.06, 0.03)
    obj("dash", bm, m_pulse("dash", CYAN, 0.5, 4.5), rig, smooth=False)
    build_frame(rig, 0.012, m_pbr("gun", (0.08, 0.09, 0.11), metal=1, rough=0.4), d=0.0)
    bm = bmesh.new(); box(bm, Vector((0, 0, -1.35)), 12, 12, 0.02)
    obj("floor", bm, m_pbr("mirror", (0.02, 0.022, 0.03), metal=1, rough=0.32), smooth=False)
    # light panels the chrome can reflect
    for loc, e, col in (((4, 1, 4.5), 500, (1, 1, 1)), ((-4, 1.5, 3.5), 380, (0.55, 0.9, 1.0)), ((0, 4, 4), 300, (1, 1, 1))):
        area(loc, e, 2.5, col)
    w = world.node_tree.nodes["Background"]; w.inputs[0].default_value = (0.012, 0.014, 0.02, 1)
    camera(12, 6.0)

def v8_holo():
    """Hologram: the glyph as a cloud of light points, swept by a scan plane."""
    rig = empty("rig"); spin(rig)
    rnd = random.Random(7)
    hot, dim = bmesh.new(), bmesh.new()
    def speck(bm, c, r): bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r, matrix=Matrix.Translation(c))
    for a, b in trace_segs():
        A, B = P(*a), P(*b); L = (B - A).length; k = int(L / 0.011)
        for i in range(k):
            c = A.lerp(B, i / k) + Vector([rnd.gauss(0, 0.018) for _ in range(3)])
            speck(hot if rnd.random() < 0.8 else dim, c, rnd.uniform(0.006, 0.012))
    for p in node_pts():
        for _ in range(110):
            v = Vector([rnd.gauss(0, 1) for _ in range(3)]).normalized() * 0.1 * rnd.uniform(0.6, 1.0)
            speck(hot, P(*p) + v, rnd.uniform(0.006, 0.011))
    for x0, x1 in DASHES:
        for i in range(10):
            speck(hot, P(x0, 60).lerp(P(x1, 60), i / 9) + Vector([rnd.gauss(0, 0.008) for _ in range(3)]), 0.007)
    for _ in range(1600):  # the frame volume as faint dust
        c = Vector((rnd.uniform(-1, 1), rnd.uniform(-0.25, 0.25), rnd.uniform(-1, 1)))
        speck(dim, c, rnd.uniform(0.003, 0.006))
    obj("hot", hot, m_emit("hot", CYAN, 5), rig)
    obj("dim", dim, m_emit("dim", (0.0, 0.35, 0.42), 1.5), rig)
    build_frame(rig, 0.006, m_emit("fr", (0.0, 0.25, 0.3), 1.2))
    scan = empty("scan"); drive(scan, "location", 2, f"1.1*sin(frame*{TAU/F:.6f})")
    bm = bmesh.new(); box(bm, Vector((0, 0, 0)), 2.9, 2.9, 0.004)
    obj("scanplane", bm, m_holo("scan", CYAN, 1.2, 0.05), scan, smooth=False)
    bm = bmesh.new()
    c = [Vector((-1.45, -1.45, 0)), Vector((1.45, -1.45, 0)), Vector((1.45, 1.45, 0)), Vector((-1.45, 1.45, 0))]
    for i in range(4): tube(bm, c[i], c[(i + 1) % 4], 0.006, 6)
    obj("scanedge", bm, m_emit("se", CYAN, 4), scan)
    camera(16, 6.2)

def v9_orbit():
    """Orbit: the I stands as an axis; the O circles it on its link."""
    deck = m_pbr("deck", (0.03, 0.033, 0.045), metal=0.7, rough=0.35)
    bm = bmesh.new(); box(bm, Vector((0, 0, -1.02)), 2.6, 2.6, 0.05)
    obj("deck", bm, deck, smooth=False)
    bm = bmesh.new()
    for g in [-1.3] + [(-1.3 + k * 2.6 / 6) for k in range(1, 6)] + [1.3]:
        tube(bm, Vector((g, -1.3, -0.99)), Vector((g, 1.3, -0.99)), 0.004, 6)
        tube(bm, Vector((-1.3, g, -0.99)), Vector((1.3, g, -0.99)), 0.004, 6)
    obj("deckgrid", bm, m_emit("dg", (0.0, 0.2, 0.25), 1.5))
    mt, mn = cyan3(), m_emit("node", CYAN, 4.5)
    bm = bmesh.new(); tube(bm, Vector((0, 0, -0.98)), Vector((0, 0, 0.98)), 0.035)
    obj("I", bm, mt)
    bm = bmesh.new()
    for z in (-0.7, 0.0, 0.7): ball(bm, Vector((0, 0, z)), 0.1)
    obj("In", bm, mn)
    arm = empty("arm"); spin(arm, 2, 1)
    r0 = 0.62; h = 0.6
    c = [Vector((r0, 0, h)), Vector((r0 + 0.68, 0, h)), Vector((r0 + 0.68, 0, -h)), Vector((r0, 0, -h))]
    sub = empty("O", arm); spin(sub, 2, -2)  # the O also turns on itself
    sub.location = Vector((r0 + 0.34, 0, 0))
    bm = bmesh.new()
    for i in range(4): tube(bm, c[i] - sub.location, c[(i + 1) % 4] - sub.location, 0.035)
    obj("Ot", bm, mt, sub)
    bm = bmesh.new()
    for q in c: ball(bm, q - sub.location, 0.1)
    obj("On", bm, mn, sub)
    bm = bmesh.new()
    for k in range(4):
        x0 = 0.1 + k * 0.14
        tube(bm, Vector((x0, 0, 0)), Vector((x0 + 0.08, 0, 0)), 0.018)
    obj("link", bm, m_pulse("dash", CYAN, 0.5, 4.5, 3), arm)
    bm = bmesh.new()  # the orbit path on the deck
    seg = 96; R = r0 + 0.34
    for k in range(seg):
        if k % 2: continue
        a0, a1 = TAU * k / seg, TAU * (k + 1) / seg
        tube(bm, Vector((R * math.cos(a0), R * math.sin(a0), -0.985)), Vector((R * math.cos(a1), R * math.sin(a1), -0.985)), 0.006, 6)
    obj("path", bm, m_emit("path", (0.0, 0.4, 0.5), 2))
    area((3, -4, 4), 400); area((-3, 2, 3), 200, color=(0.6, 0.9, 1.0))
    camera(24, 6.4, target=(0, 0, -0.1))

VARIANTS = [v1_neon, v2_layers, v3_cube, v4_glass, v5_gimbal, v6_voxel, v7_chrome, v8_holo, v9_orbit]
VARIANTS[V - 1]()
if "--still" in argv:
    sc.frame_set(int(F / 8) + 1)
    sc.render.filepath = f"{OUT}/still.png"
    bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
