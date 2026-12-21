"""Slaanesh Subjugator v4 - open-shell daemon engine titan (mesh + rig + weights).
All decorative markings are painted in textures (textures/paint_atlas.png -> UV PaintUV -> final bake);
no pattern geometry is used.  Run: blender --background --python sl_build.py
"""
import bpy
import bmesh
import math
import os
import sys
from collections import defaultdict
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import sl_utils as U
import sl_materials as SM
import sl_design as D

TAU = 2.0 * math.pi
V = Vector
PI = math.pi
U.clamp = D.clamp


def log(*a):
    print("[SUBJ]", *a, flush=True)


# ----------------------------------------------------------------------------- scene reset
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
COL = bpy.data.collections.new("Subjugator")
scene.collection.children.link(COL)
U.set_collection(COL)
MAT = SM.build_all_materials()

CARAPACE_PAINTED = 'carapace_painted'
CARAPACE_DARK = 'carapace_dark'
MATS_PAINTED = lambda: [MAT['carapace_painted'], MAT['carapace_dark']]

# ============================================================================ shared helpers
def new_mesh_multi(name, verts, faces, mats, face_mats=None, uv_verts=None, smooth=True, recalc=True):
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    mesh.update()
    if face_mats is not None:
        for p, mi in zip(mesh.polygons, face_mats):
            p.material_index = mi
    if recalc:
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(mesh)
        bm.free()
    for m in mats:
        mesh.materials.append(m)
    if smooth:
        for p in mesh.polygons:
            p.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    COL.objects.link(obj)
    if uv_verts is not None:
        layer = mesh.uv_layers.new(name="PaintUV")
        for loop in mesh.loops:
            layer.data[loop.index].uv = uv_verts[loop.vertex_index]
    return obj


def add_paint_uv(obj, uv_verts):
    mesh = obj.data
    layer = mesh.uv_layers.get("PaintUV") or mesh.uv_layers.new(name="PaintUV")
    for loop in mesh.loops:
        layer.data[loop.index].uv = uv_verts[loop.vertex_index]
    return obj


def add_const_paint_uv(obj, tile='cannon', u=0.5, v=0.5):
    uv = D.tile_uv(tile, u, v)
    return add_paint_uv(obj, [uv] * len(obj.data.vertices))


def add_planar_paint_uv(obj, origin, bu, bv, radius_map, tile='gear'):
    origin = Vector(origin)
    bu = Vector(bu).normalized()
    bv = Vector(bv).normalized()
    uvs = []
    for vert in obj.data.vertices:
        d = vert.co - origin
        x = d.dot(bu)
        y = d.dot(bv)
        uvs.append(D.tile_uv(tile, 0.5 + x / (2.0 * radius_map), 0.5 - y / (2.0 * radius_map)))
    return add_paint_uv(obj, uvs)


def make_shell(name, outer_rings, inner_rings, mats, uv_rings, weight=None):
    """Closed double-walled open arc shell. outer_rings/inner_rings: [u][k] points, same K.
    Outer faces use material 0 and uv_rings[i][k]; inner, rims and caps use material 1."""
    S = len(outer_rings)
    K = len(outer_rings[0])
    verts, uvs = [], []
    outer_idx, inner_idx = [], []
    for i in range(S):
        ro, ri = [], []
        for j in range(K):
            ro.append(len(verts))
            verts.append(outer_rings[i][j])
            uvs.append(uv_rings[i][j])
        for j in range(K):
            ri.append(len(verts))
            verts.append(inner_rings[i][j])
            uvs.append((0.0, 0.0))
        outer_idx.append(ro)
        inner_idx.append(ri)
    faces, fm = [], []
    for i in range(S - 1):
        for j in range(K - 1):
            a, b, c, d = outer_idx[i][j], outer_idx[i + 1][j], outer_idx[i + 1][j + 1], outer_idx[i][j + 1]
            faces.append([a, b, c, d]); fm.append(0)
            a, b, c, d = inner_idx[i][j], inner_idx[i + 1][j], inner_idx[i + 1][j + 1], inner_idx[i][j + 1]
            faces.append([d, c, b, a]); fm.append(1)
        # rims along both arc edges
        a, b, c, d = outer_idx[i][0], outer_idx[i + 1][0], inner_idx[i + 1][0], inner_idx[i][0]
        faces.append([a, b, c, d]); fm.append(1)
        a, b, c, d = outer_idx[i][K - 1], outer_idx[i + 1][K - 1], inner_idx[i + 1][K - 1], inner_idx[i][K - 1]
        faces.append([d, c, b, a]); fm.append(1)
    # end caps (u = 0 and u = 1): thin curved strips closed with an n-gon
    ring0 = outer_idx[0] + inner_idx[0][::-1]
    ring1 = outer_idx[-1] + inner_idx[-1][::-1]
    faces.append(ring0[::-1]); fm.append(1)
    faces.append(ring1); fm.append(1)
    obj = new_mesh_multi(name, verts, faces, mats, fm, uvs)
    if weight is not None:
        U.set_weight(obj, weight)
    return obj


def sample_t(curve, t):
    t = max(0.0, min(1.0, t))
    f = t * (len(curve) - 1)
    i = min(len(curve) - 2, int(f))
    return curve[i].lerp(curve[i + 1], f - i)


def subcurve_t(curve, t0, t1, n):
    return [sample_t(curve, U.lerp(t0, t1, i / (n - 1))) for i in range(n)]


def frame_at(curve, frames, t):
    f = max(0.0, min(1.0, t)) * (len(curve) - 1)
    i = min(len(curve) - 2, int(f))
    k = f - i
    P = curve[i].lerp(curve[i + 1], k)
    T = frames[i][0].lerp(frames[i + 1][0], k).normalized()
    B = frames[i][1].lerp(frames[i + 1][1], k).normalized()
    N = frames[i][2].lerp(frames[i + 1][2], k).normalized()
    return P, (T, B, N)


def chain_weights_t(t, bones, blend):
    m = len(bones)
    t = max(0.0, min(1.0, t))
    for j in range(1, m):
        jt = j / m
        if abs(t - jt) < blend:
            w = U.smoothstep(jt - blend, jt + blend, t)
            return {bones[j - 1]: 1.0 - w, bones[j]: w}
    return {bones[min(m - 1, int(t * m))]: 1.0}


def chain_weight_curve(curve, bones, blend):
    pts = [Vector(p) for p in curve]

    def fn(co):
        best, bd = 0, 1e18
        for i, p in enumerate(pts):
            d = (co - p).length_squared
            if d < bd:
                bd, best = d, i
        return chain_weights_t(best / (len(pts) - 1), bones, blend)
    return fn


def chain_weight_t_fn(bones, blend):
    def fn(co):
        # co is expected to carry t in co.z? not used
        return chain_weights_t(0.0, bones, blend)
    return fn


def blend_weight_x(stops, blend):
    def fn(co):
        x = co.x
        if x <= stops[0][0]:
            return {stops[0][1]: 1.0}
        if x >= stops[-1][0]:
            return {stops[-1][1]: 1.0}
        for i in range(len(stops) - 1):
            a, b = stops[i], stops[i + 1]
            if a[0] <= x <= b[0]:
                mid = 0.5 * (a[0] + b[0])
                w = U.smoothstep(mid - blend, mid + blend, x)
                return {a[1]: 1.0 - w, b[1]: w}
        return {stops[-1][1]: 1.0}
    return fn


def basis_from_z(zdir):
    z = Vector(zdir).normalized()
    alpha = V((1, 0, 0)) if abs(z.x) < 0.85 else V((0, 1, 0))
    x = (alpha - z * z.dot(alpha)).normalized()
    y = z.cross(x).normalized()
    return x, y, z


def ribbon_on_path(name, centers, normals, halfwidths, thickness, mat, embed=0.02, weight=None):
    n = len(centers)
    rings = []
    for i in range(n):
        P = Vector(centers[i])
        N = Vector(normals[i]).normalized()
        if i == 0:
            T = Vector(centers[1]) - Vector(centers[0])
        elif i == n - 1:
            T = Vector(centers[-1]) - Vector(centers[-2])
        else:
            T = Vector(centers[i + 1]) - Vector(centers[i - 1])
        if T.length < 1e-9:
            T = V((1, 0, 0))
        T.normalize()
        side = N.cross(T)
        if side.length < 1e-6:
            side = V((1, 0, 0))
        side.normalize()
        w = halfwidths[i] if isinstance(halfwidths, (list, tuple)) else halfwidths
        # closed profile: 7 points around a raised rounded strip; base is embedded
        prof = [(-w, -embed), (-w, 0.35 * thickness), (-0.60 * w, 0.85 * thickness), (0.0, thickness),
                (0.60 * w, 0.85 * thickness), (w, 0.35 * thickness), (w, -embed)]
        rings.append([P + side * u + N * v for u, v in prof])
    obj = U.loft_rings(name, rings, mat)
    if weight is not None:
        U.set_weight(obj, weight)
    return obj


def ribbed_tube(name, pts, r, ridges, mat, sides=12, ref_side=(0, 1, 0), weight=None, amp=0.10, frames=None,
                cap_start=True, cap_end=True):
    def sec(t, i):
        rr = r(t) if callable(r) else r
        rr *= 1.0 + amp * abs(math.sin(t * math.pi * ridges))
        return [(math.cos(TAU * k / sides) * rr, math.sin(TAU * k / sides) * rr) for k in range(sides)]
    obj = U.loft_along(name, pts, sec, mat, ref_side=ref_side, frames=frames, cap_start=cap_start, cap_end=cap_end)
    if weight is not None:
        U.set_weight(obj, weight)
    return obj


def cone_tooth(name, base, direction, length, radius, mat, sides=10, weight=None):
    d = Vector(direction).normalized()
    ref = V((0, 0, 1)) if abs(d.z) < 0.85 else V((0, 1, 0))
    bv = (ref - d * d.dot(ref)).normalized()
    nv = d.cross(bv).normalized()
    stations = [(-0.08, 1.02), (0.14, 1.0), (0.42, 0.80), (0.68, 0.55), (0.86, 0.30), (1.0, 0.02)]
    rings = []
    for s, rs in stations:
        rr = radius * rs
        P = Vector(base) + d * (s * length)
        rings.append([P + nv * math.cos(TAU * k / sides) * rr + bv * math.sin(TAU * k / sides) * rr for k in range(sides)])
    obj = U.loft_rings(name, rings, mat)
    if weight is not None:
        U.set_weight(obj, weight)
    return obj


def eye_dot(name, center, out_dir, radius, mat, weight, flat=0.42):
    d = Vector(out_dir).normalized()
    x, y, z = basis_from_z(d)
    rot = Matrix((x, y, z)).transposed()
    obj = U.uv_sphere(name, Vector(center) + d * (radius * 0.05), radius, mat, segs=16, rings=9,
                      scale=(1.0, 1.0, flat), rotation=rot)
    U.set_weight(obj, weight)
    return obj


def leg_points_hip(s):
    return V((-0.12, s * 1.22, 5.82))


def add_band_torus(name, center, axis, R, r, mat, weight, sides=20, rsegs=8, painted_pink=False):
    obj = U.torus(name, center, axis, R, r, mat, sides=sides, rsegs=rsegs)
    if painted_pink:
        add_const_paint_uv(obj, 'cannon', 0.5, 0.5)
    U.set_weight(obj, weight)
    return obj


# ============================================================================ torso surface (hunched local frame)
T_R0 = V(D.TORSO_R0)
T_A = V(D.TORSO_AXIS).normalized()
T_EX = V(D.TORSO_EX).normalized()
T_EY = V((0, 1, 0))
T_LEN = D.TORSO_LEN


def torso_axis_center(s):
    return T_R0 + T_A * (T_LEN * s)


def torso_point(s, theta, inset=0.0):
    shift, rx, ry = D.torso_params(s)
    e = 2.0 / D.TORSO_POWER
    ca, sa = math.cos(theta), math.sin(theta)
    x = T_R0 + T_A * (T_LEN * s) + T_EX * (shift + (rx - inset) * math.copysign(abs(ca) ** e, ca)) \
        + T_EY * ((ry - inset) * math.copysign(abs(sa) ** e, sa))
    return x


def torso_surface(s, theta, offset=0.0):
    P = torso_point(s, theta)
    es = 0.008
    ds = torso_point(min(1.0, s + es), theta) - torso_point(max(0.0, s - es), theta)
    dt = torso_point(s, theta + 0.02) - torso_point(s, theta - 0.02)
    N = dt.cross(ds)
    if N.length < 1e-10:
        N = T_EX.copy()
    N.normalize()
    radial = P - (T_R0 + T_A * (T_LEN * s))
    radial -= T_A * radial.dot(T_A)
    if N.dot(radial) < 0:
        N = -N
    return P + N * offset, N


def torso_weight(co):
    return "chest"


# ============================================================================ torso carapace
log("building torso carapace")
T_K = 42
T_RINGS = 24


def build_torso_shell():
    ss = sorted(set([(i / (T_RINGS - 1)) ** 0.94 for i in range(T_RINGS)] + [0.0, 1.0]))
    outer, inner, uvs = [], [], []
    for s in ss:
        shift, rx, ry = D.torso_params(s)
        thick = D.TORSO_THICK * U.clamp(min(rx, ry) / 0.36, 0.14, 1.0)
        ro, ri, ruv = [], [], []
        for k in range(T_K):
            th = -PI + TAU * k / T_K
            ro.append(torso_point(s, th))
            ri.append(torso_point(s, th, inset=thick))
            ruv.append(D.tile_uv('carapace', (th + PI) / TAU, 1.0 - s))
        outer.append(ro); inner.append(ri); uvs.append(ruv)
    S, K = len(ss), T_K
    verts, vuvs = [], []
    oi, ii = [], []
    for i in range(S):
        o_row, i_row = [], []
        for k in range(K):
            o_row.append(len(verts)); verts.append(outer[i][k]); vuvs.append(uvs[i][k])
        for k in range(K):
            i_row.append(len(verts)); verts.append(inner[i][k]); vuvs.append((0.0, 0.0))
        oi.append(o_row); ii.append(i_row)
    faces, fm = [], []
    for i in range(S - 1):
        for k in range(K):
            k2 = (k + 1) % K
            faces.append([oi[i][k], oi[i + 1][k], oi[i + 1][k2], oi[i][k2]]); fm.append(0)
            faces.append([ii[i][k], ii[i][k2], ii[i + 1][k2], ii[i + 1][k]]); fm.append(1)
    # open bottom rim wall (s=0)
    for k in range(K):
        k2 = (k + 1) % K
        faces.append([oi[0][k], oi[0][k2], ii[0][k2], ii[0][k]]); fm.append(1)
    # top closure (tiny crown)
    faces.append([oi[-1][k] for k in range(K)]); fm.append(0)
    faces.append([ii[-1][k] for k in reversed(range(K))]); fm.append(1)
    for k in range(K):
        k2 = (k + 1) % K
        faces.append([oi[-1][k], ii[-1][k], ii[-1][k2], oi[-1][k2]]); fm.append(1)
    obj = new_mesh_multi("Torso_Shell", verts, faces, MATS_PAINTED(), fm, vuvs)
    U.set_weight(obj, "chest")
    return obj


build_torso_shell()
# thick mechanical rim frame following the open bottom edge of the carapace
rim_loop = [torso_point(0.008, -PI + TAU * k / 48) + (torso_point(0.008, -PI + TAU * k / 48) - torso_axis_center(0.008)).normalized() * 0.008 for k in range(48)]
U.set_weight(U.tube_loop("Torso_RimFrame", rim_loop, 0.060, 9, MAT['metal_dark'], axis_hint=T_A), "chest")


def build_turbine(name, center, axis, radius, weight):
    axis = Vector(axis).normalized()
    ref = V((0, 0, 1)) if abs(axis.z) < 0.85 else V((0, 1, 0))
    u = (ref - axis * axis.dot(ref)).normalized()
    v = axis.cross(u).normalized()
    K = 22
    # housing cowl
    rings = []
    for s_, rf in [(-0.10, 0.80), (-0.05, 0.97), (0.03, 1.0), (0.10, 0.94), (0.12, 0.86)]:
        rr = radius * rf
        rings.append([center + axis * s_ + (u * math.cos(TAU * k / K) + v * math.sin(TAU * k / K)) * rr for k in range(K)])
    U.set_weight(U.loft_rings(name + "_Housing", rings, MAT['metal_dark']), weight)
    U.set_weight(U.cylinder_between(name + "_Back", center + axis * 0.075, center + axis * 0.09, radius * 0.80, MAT['rubber'], sides=22), weight)
    U.set_weight(U.torus(name + "_Bezel", center + axis * 0.105, axis, radius * 0.86, radius * 0.095, MAT['metal_mid'], sides=24, rsegs=8), weight)
    U.set_weight(U.cylinder_between(name + "_Hub", center + axis * 0.085, center + axis * 0.18, radius * 0.17, MAT['metal_mid'], sides=16), weight)
    U.set_weight(U.torus(name + "_HubRing", center + axis * 0.16, axis, radius * 0.22, radius * 0.04, MAT['metal_silver'], sides=18, rsegs=7), weight)
    for k in range(8):
        ang = TAU * k / 8
        radial = (u * math.cos(ang) + v * math.sin(ang)).normalized()
        tangent = (-u * math.sin(ang) + v * math.cos(ang)).normalized()
        rot = Matrix((tangent, radial, axis)).transposed()
        c = center + axis * 0.135 + radial * (radius * 0.49)
        blade = U.uv_sphere(f"{name}_Blade_{k}", c, 1.0, MAT['metal_mid'], segs=12, rings=7,
                            scale=(radius * 0.29, radius * 0.085, radius * 0.024), rotation=rot)
        U.set_weight(blade, weight)


# twin rear drive turbines flanking the tail root (clearly visible from side and back)
for s in (1, -1):
    Pt, Nt = torso_surface(0.40, PI + s * 0.46, 0.0)
    build_turbine(f"Torso_Turbine_{'L' if s > 0 else 'R'}", Pt + Nt * 0.035, Nt, 0.315, "chest")

# rear louvre vent panel above the turbines
Pv, Nv = torso_surface(0.615, PI, 0.0)
Uvec = V((0, 1, 0))
Vvec = Nv.cross(Uvec).normalized()
Ovent = Pv + Nv * 0.02
vent_frame_pts = [(-0.50, -0.29), (0.50, -0.29), (0.50, 0.29), (-0.50, 0.29)]
vframe = U.extrude_polygon("Torso_RearVent_Frame", vent_frame_pts, Ovent, Uvec, Vvec, 0.08, MAT['metal_dark'], center2d=(0, 0))
U.bevel(vframe, width=0.025, segments=2, angle=0.45)
U.set_weight(vframe, "chest")
for k, off in enumerate((-0.185, -0.062, 0.062, 0.185)):
    slat_pts = [(-0.41, -0.040), (0.41, -0.040), (0.41, 0.040), (-0.41, 0.040)]
    slat = U.extrude_polygon(f"Torso_RearVent_Slat_{k}", slat_pts, Ovent + Nv * 0.055 + Vvec * off, Uvec, Vvec, 0.040, MAT['metal_mid'], center2d=(0, 0))
    U.set_weight(slat, "chest")
# small locating bolts on the rear panel corners
for k, (ua, va) in enumerate([(-0.45, -0.24), (0.45, -0.24), (-0.45, 0.24), (0.45, 0.24)]):
    b = U.uv_sphere(f"Torso_RearVent_Bolt_{k}", Ovent + Uvec * ua + Vvec * va + Nv * 0.048, 0.036, MAT['metal_silver'], segs=10, rings=6, scale=(1, 1, 0.6), rotation=Matrix((Uvec, Vvec, Nv)).transposed())
    U.set_weight(b, "chest")

# ============================================================================ eyes
log("building eyes")


def build_front_eye(s):
    suf = '.L' if s > 0 else '.R'
    bone = 'eye' + suf
    s_e, th_e = 0.345, 0.58
    Pbase = torso_point(s_e, s * th_e)
    _, axis = torso_surface(s_e, s * th_e, 0.0)
    R = 0.300
    orb_c = Pbase - axis * 0.085
    orb = U.uv_sphere(f"Eye_Orb{suf}", orb_c, R, MAT['eye'], segs=28, rings=18)
    U.set_weight(orb, bone)
    lid = U.torus(f"Eye_Lid{suf}", Pbase - axis * 0.015, axis, 0.350, 0.090, MAT['carapace_dark'], sides=28, rsegs=11)
    U.set_weight(lid, "chest")
    add_band_torus(f"Eye_PinkRim{suf}", Pbase + axis * 0.020, axis, 0.304, 0.048, MAT['carapace_painted'], "chest",
                   sides=28, rsegs=8, painted_pink=True)
    gasket = U.torus(f"Eye_Gasket{suf}", Pbase + axis * 0.050, axis, 0.266, 0.028, MAT['metal_dark'], sides=24, rsegs=8)
    U.set_weight(gasket, "chest")
    # thin dark brow strip following the upper rim of the socket
    u = V((0, 0, 1)).cross(axis)
    if u.length < 0.1:
        u = V((1, 0, 0))
    u.normalize()
    v = axis.cross(u).normalized()
    cents, nrms, ws = [], [], []
    for i in range(17):
        a = U.lerp(-0.95, 0.95, i / 16)
        d = (v * math.cos(a) + u * math.sin(a)).normalized()
        cents.append(orb_c + d * (R + 0.058))
        nrms.append(d)
        ws.append(0.060 + 0.036 * math.cos(a * 0.75))
    ribbon_on_path(f"Eye_Brow{suf}", cents, nrms, ws, 0.056, MAT['carapace_dark'], embed=0.018, weight="chest")
    dirs = [
        (axis * 1.0 + v * (-0.03) + u * (0.02)).normalized(),
        (axis * 1.0 + v * (-0.30) + u * (0.28)).normalized(),
        (axis * 1.0 + v * (-0.27) + u * (-0.31)).normalized(),
    ]
    for k, d in enumerate(dirs):
        eye_dot(f"Eye_Pupil{suf}_{k}", orb_c + d * R * 0.988, d, 0.052, MAT['eye_black'], bone, flat=0.40)


for s in (1, -1):
    build_front_eye(s)

# ============================================================================ mechanical jaw / mouth
log("building mechanical jaw")
# dark armoured chin cradle under the front rim
chin_ctrl = [V((0.66, 0, 5.86)), V((0.80, 0, 5.76)), V((0.91, 0, 5.62)), V((0.97, 0, 5.48))]
chin_pts = U.resample_polyline(U.catmull_rom(chin_ctrl, 8), 13)
chin_fr = U.frames_along(chin_pts, (0, 1, 0))
chin_t = [0.0, 0.2, 0.5, 0.8, 1.0]
chin_rn = [0.20, 0.21, 0.18, 0.13, 0.06]
chin_rb = [0.46, 0.52, 0.46, 0.34, 0.18]


def chin_sec(t, i):
    return U.superellipse_section(20, U.piecewise(chin_t, chin_rn, t), U.piecewise(chin_t, chin_rb, t), 2.55)


chin = U.loft_along("Jaw_ChinCowl", chin_pts, chin_sec, MAT['metal_dark'], frames=chin_fr)
U.set_weight(chin, "jaw")
# dark painted centre V plate (small, flat, structural lip plate on the chin)
bv_ctrl = [V((0.86, 0, 5.80)), V((0.95, 0, 5.68)), V((1.00, 0, 5.55)), V((1.01, 0, 5.44))]
bv_pts = U.resample_polyline(U.catmull_rom(bv_ctrl, 8), 11)
bv_fr = U.frames_along(bv_pts, (0, 1, 0))
bv_t = [0.0, 0.25, 0.55, 0.82, 1.0]
bv_rn = [0.060, 0.062, 0.050, 0.032, 0.012]
bv_rb = [0.22, 0.24, 0.18, 0.10, 0.02]


def bv_sec(t, i):
    return U.superellipse_section(18, U.piecewise(bv_t, bv_rn, t), U.piecewise(bv_t, bv_rb, t), 2.3)


bv = U.loft_along("Jaw_PinkLip", bv_pts, bv_sec, MAT['carapace_painted'], frames=bv_fr)
add_const_paint_uv(bv, 'cannon', 0.5, 0.5)
U.set_weight(bv, "jaw")
# side mechanical mandibles
for s in (1, -1):
    ctrl = [V((0.62, s * 0.38, 5.88)), V((0.82, s * 0.44, 5.76)), V((1.00, s * 0.34, 5.60)), V((1.12, s * 0.20, 5.50))]
    hp = U.resample_polyline(U.catmull_rom(ctrl, 8), 11)
    U.tube_along(f"Jaw_Mandible_{'L' if s > 0 else 'R'}", hp,
                 lambda t: U.piecewise([0.0, 0.2, 0.7, 1.0], [0.095, 0.105, 0.065, 0.012], t),
                 10, MAT['metal_mid'], ref_side=(0, 1, 0), weight="jaw")
# central grille grille / throat tube below
thr_ctrl = [V((0.56, 0, 5.72)), V((0.74, 0, 5.62)), V((0.90, 0, 5.48)), V((1.00, 0, 5.36))]
thr_pts = U.resample_polyline(U.catmull_rom(thr_ctrl, 8), 13)
ribbed_tube("Jaw_ThroatTube", thr_pts, lambda t: 0.145 * (1 - 0.45 * t), 5, MAT['rubber'], sides=12,
            ref_side=(0, 1, 0), weight="jaw", amp=0.10)
# two tiny blue-glowing optic slits / bolts on the chin
for s in (1, -1):
    U.uv_sphere(f"Jaw_Sensor_{'L' if s > 0 else 'R'}", V((0.895, s * 0.17, 5.74)), 0.040, MAT['eye'], segs=12, rings=8, scale=(0.6, 1.0, 1.0))
    U.set_weight(bpy.data.objects[f"Jaw_Sensor_{'L' if s > 0 else 'R'}"], "jaw")

# ============================================================================ torso internals & pelvis chassis
log("building torso mechanics & pelvis")
sp0 = T_R0 + T_A * (T_LEN * 0.18)
sp1 = T_R0 + T_A * (T_LEN * 0.90)
U.cylinder_between("Mech_TorsoSpine", sp0, sp1, 0.29, MAT['metal_dark'], sides=16)
U.set_weight(bpy.data.objects["Mech_TorsoSpine"], "spine_02")
ribbed_tube("Mech_TorsoSpineRib", [sp0.lerp(sp1, 0.08), sp0.lerp(sp1, 0.5), sp0.lerp(sp1, 0.94)], 0.33, 7, MAT['rubber'], sides=14,
            ref_side=(0, 1, 0), weight="spine_02", amp=0.07)
C_sh = V((0.14, 0, 6.98))
U.cylinder_between("Mech_ShoulderAxle", C_sh + V((0, -1.86, 0)), C_sh + V((0, 1.86, 0)), 0.17, MAT['metal_mid'], sides=18)
U.set_weight(bpy.data.objects["Mech_ShoulderAxle"], "spine_02")
U.set_weight(U.uv_sphere("Mech_ShoulderHub", C_sh, 0.40, MAT['metal_dark'], segs=18, rings=12, scale=(0.95, 1.0, 0.9)), "spine_02")
for s in (1, -1):
    U.torus(f"Mech_ShoulderBearing_{'L' if s > 0 else 'R'}", C_sh + V((0, s * 1.42, 0)), V((0, 1, 0)), 0.26, 0.07, MAT['metal_mid'], sides=22, rsegs=8)
    U.set_weight(bpy.data.objects[f"Mech_ShoulderBearing_{'L' if s > 0 else 'R'}"], "chest")

# pelvis core
C_pel = V((0.06, 0, 5.55))
pel = U.uv_sphere("Pelvis_Core", C_pel, 1.0, MAT['metal_dark'], segs=20, rings=12, scale=(0.60, 0.78, 0.46))
U.set_weight(pel, "pelvis")
for k, (ry_, rz_, rx_off) in enumerate([(0.72, 0.45, 0.22)]):
    loop = [C_pel + V((rx_off, ry_ * math.cos(TAU * j / 28), rz_ * math.sin(TAU * j / 28))) for j in range(28)]
    tor = U.tube_loop(f"Pelvis_Band_{k}", loop, 0.048, 8, MAT['metal_mid'], axis_hint=V((1, 0, 0)))
    U.set_weight(tor, "pelvis")
# front hub
U.cylinder_between("Pelvis_FrontHub", V((0.62, 0, 5.58)), V((0.98, 0, 5.58)), 0.26, MAT['metal_mid'], sides=20)
U.set_weight(bpy.data.objects["Pelvis_FrontHub"], "pelvis")
U.torus("Pelvis_FrontHubRing", V((0.97, 0, 5.58)), V((1, 0, 0)), 0.24, 0.055, MAT['metal_silver'], sides=24, rsegs=8)
U.set_weight(bpy.data.objects["Pelvis_FrontHubRing"], "pelvis")
# waist bellows toward torso rim
ribbed_tube("Waist_Bellows", [C_pel + V((0.02, 0, 0.20)), V((-0.02, 0, 5.98)), V((-0.10, 0, 6.20))], 0.40, 5, MAT['rubber'], sides=16,
            ref_side=(0, 1, 0), weight="spine_01", amp=0.08)
# pink-painted pelvic guard hanging below the torso rim
pel_ctrl = [V((0.90, 0, 5.78)), V((1.06, 0, 5.66)), V((1.17, 0, 5.42)), V((1.16, 0, 5.18)), V((1.04, 0, 5.00))]
pel_pts = U.resample_polyline(U.catmull_rom(pel_ctrl, 8), 13)
pelfr = U.frames_along(pel_pts, (0, 1, 0))
pel_t = [0.0, 0.2, 0.45, 0.7, 0.9, 1.0]
pel_rn = [0.055, 0.060, 0.055, 0.045, 0.030, 0.012]
pel_rb = [0.34, 0.42, 0.40, 0.30, 0.15, 0.03]


def pel_sec(t, i):
    return U.superellipse_section(20, U.piecewise(pel_t, pel_rn, t), U.piecewise(pel_t, pel_rb, t), 2.4)


pelplate = U.loft_along("Pelvis_PaintedPlate", pel_pts, pel_sec, MAT['carapace_painted'], frames=pelfr)
add_const_paint_uv(pelplate, 'cannon', 0.5, 0.5)
U.set_weight(pelplate, "pelvis")
U.uv_sphere("Pelvis_Optic", V((1.185, 0, 5.34)), 0.082, MAT['eye'], segs=18, rings=12, scale=(0.55, 0.92, 1.0))
U.set_weight(bpy.data.objects["Pelvis_Optic"], "pelvis")
U.torus("Pelvis_OpticRing", V((1.18, 0, 5.34)), V((1, 0, 0)), 0.096, 0.030, MAT['metal_dark'], sides=20, rsegs=8)
U.set_weight(bpy.data.objects["Pelvis_OpticRing"], "pelvis")
# hip axles, hoses, struts
for s in (1, -1):
    hp = leg_points_hip(s)
    U.cylinder_between(f"Hip_Axle_{'L' if s > 0 else 'R'}", C_pel + V((-0.02, s * 0.58, 0.06)), hp, 0.155, MAT['metal_silver'], sides=16)
    U.set_weight(bpy.data.objects[f"Hip_Axle_{'L' if s > 0 else 'R'}"], "pelvis")
    ribbed_tube(f"Pelvis_Hose_{'L' if s > 0 else 'R'}", [V((0.24, s * 0.42, 5.34)), V((0.14, s * 0.74, 5.24)), V((-0.02, s * 0.92, 5.46))],
                0.050, 8, MAT['rubber'], sides=10, ref_side=(0, 1, 0), weight="pelvis", amp=0.10)
    U.cylinder_between(f"Pelvis_HipStrut_{'L' if s > 0 else 'R'}", V((0.18, s * 0.52, 5.26)), C_pel + V((0.08, s * 0.74, 0.04)), 0.055, MAT['metal_silver'], sides=12)
    U.set_weight(bpy.data.objects[f"Pelvis_HipStrut_{'L' if s > 0 else 'R'}"], "pelvis")

# ============================================================================ tail mechanics + shells
log("building tail")
TAIL_CURVE = U.resample_polyline(U.catmull_rom(D.TAIL_Q, 20), 121)
TAIL_FR = U.frames_along(TAIL_CURVE, (0, 1, 0))
TAIL_BONES = [f"tail_{i:02d}" for i in range(1, 7)]
TAIL_JOINTS = [TAIL_CURVE[i * 20] for i in range(7)]
CLUB_CURVE = U.resample_polyline(U.catmull_rom(D.CLUB_CTRL, 12), 41)
CLUB_FR = U.frames_along(CLUB_CURVE, (0, 1, 0))

# flexible mechanical spine core
core_pts = subcurve_t(TAIL_CURVE, 0.0, 1.0, 45)
core_fr = U.frames_along(core_pts, (0, 1, 0))
ribbed_tube("Tail_MechSpine", core_pts, lambda t: D.tail_radius(t) * 0.43, 21, MAT['metal_dark'], sides=14,
            ref_side=(0, 1, 0), frames=core_fr,
            weight=chain_weight_curve(core_pts, TAIL_BONES, 0.05), amp=0.06)
# twin exposed hydraulic rods on the underside (front side = -N)
for sgn in (1, -1):
    rpts = []
    for i in range(31):
        t = U.lerp(0.04, 0.965, i / 30)
        P, (T, B, N) = frame_at(TAIL_CURVE, TAIL_FR, t)
        rr = D.tail_radius(t)
        rpts.append(P - N * (rr * 0.43) + B * (sgn * rr * 0.25))
    wfn = chain_weight_curve(rpts, TAIL_BONES, 0.055)
    tube = U.tube_along(f"Tail_Rod_{'L' if sgn > 0 else 'R'}", rpts[6:], 0.048, 12, MAT['metal_silver'], ref_side=(0, 1, 0), weight=wfn)
    sleeve = U.tube_along(f"Tail_RodSleeve_{'L' if sgn > 0 else 'R'}", rpts[:11], 0.072, 12, MAT['metal_dark'], ref_side=(0, 1, 0), weight=wfn)
    for j, idx in enumerate((0, len(rpts) - 1)):
        cap = U.uv_sphere(f"Tail_RodCap_{'L' if sgn > 0 else 'R'}_{j}", rpts[idx], 0.080, MAT['metal_mid'], segs=10, rings=8)
        U.set_weight(cap, wfn(rpts[idx]))
# braided hoses along the sides
for sgn in (1, -1):
    hpts = []
    for i in range(21):
        t = U.lerp(0.02, 0.98, i / 20)
        P, (T, B, N) = frame_at(TAIL_CURVE, TAIL_FR, t)
        rr = D.tail_radius(t)
        hpts.append(P - N * (rr * 0.34) + B * (sgn * rr * 0.46) + N * 0.02 * math.sin(t * 24))
    ribbed_tube(f"Tail_Hose_{'L' if sgn > 0 else 'R'}", hpts, 0.040, 26, MAT['rubber'], sides=9,
                ref_side=(0, 1, 0), weight=chain_weight_curve(hpts, TAIL_BONES, 0.06), amp=0.12)
# joint vertebrae
for j in range(1, 7):
    tj = j / 6.0
    Pj, (Tj, Bj, Nj) = frame_at(TAIL_CURVE, TAIL_FR, min(1.0, tj - 0.012))
    rj = D.tail_radius(tj)
    kn = U.uv_sphere(f"Tail_Joint_{j}", Pj, rj * 0.52, MAT['metal_dark'], segs=14, rings=10, scale=(1.0, 1.0, 0.9))
    U.set_weight(kn, TAIL_BONES[min(5, j)] if j < 6 else "tail_club")
    ring = U.torus(f"Tail_JointRing_{j}", Pj, Tj, rj * 0.54, 0.050, MAT['metal_mid'], sides=18, rsegs=8)
    U.set_weight(ring, TAIL_BONES[min(5, j)] if j < 6 else "tail_club")

# open armor shells, chevron swept rims
SEG_K = 19
for i in range(6):
    outer_rings, inner_rings, uv_rings = [], [], []
    for u in D.TAIL_SEG_U:
        ro, ri, ru = [], [], []
        for k in range(SEG_K):
            a = U.lerp(-D.TAIL_AMAX, D.TAIL_AMAX, k / (SEG_K - 1))
            gt = D.tail_gt(i, u, a)
            P, (T, B, N) = frame_at(TAIL_CURVE, TAIL_FR, gt)
            rr = D.tail_radius(gt) * D.piecewise(D.TAIL_SEG_U, D.TAIL_SEG_SCALE, u)
            exp = 2.0 / 2.32
            ca, sa = math.cos(a), math.sin(a)

            def sect(rad):
                nn = -math.copysign(abs(ca) ** exp, ca) * rad * 0.94
                bb = math.copysign(abs(sa) ** exp, sa) * rad * 1.045
                return P + N * nn + B * bb
            ro.append(sect(rr))
            ri.append(sect(max(rr - 0.075, rr * 0.72)))
            ru.append(D.tile_uv('tail', gt, (a + D.TAIL_AMAX) / (2 * D.TAIL_AMAX)))
        outer_rings.append(ro); inner_rings.append(ri); uv_rings.append(ru)
    make_shell(f"Tail_Shell_{i + 1:02d}", outer_rings, inner_rings, MATS_PAINTED(), uv_rings, TAIL_BONES[i])

# tail base mechanical saddle where the tail exits the rear upper torso shell
q0, (tq0, bq0, nq0) = frame_at(TAIL_CURVE, TAIL_FR, 0.095)
U.uv_sphere("Tail_BaseGimbal", q0, 0.40, MAT['metal_dark'], segs=18, rings=12, scale=(1.0, 1.15, 0.95))
U.set_weight(bpy.data.objects["Tail_BaseGimbal"], "chest")
saddle = U.torus("Tail_BaseCowl", q0 + tq0 * 0.03, tq0, 0.56, 0.125, MAT['carapace_dark'], sides=28, rsegs=10)
U.set_weight(saddle, "chest")
add_band_torus("Tail_BaseCowlPaint", q0 + tq0 * 0.105, tq0, 0.50, 0.046, MAT['carapace_painted'], "chest", sides=28, rsegs=8, painted_pink=True)
# short forward emitter mounted on the upper shell (visible above the crown in front view)
EB0, EB1 = V((-0.14, 0, 7.98)), V((0.50, 0, 8.00))
EAX = (EB1 - EB0).normalized()
U.uv_sphere("TailBase_EmitterGimbal", EB0 - EAX * 0.10, 0.24, MAT['metal_dark'], segs=18, rings=12, scale=(1.0, 1.12, 0.95))
U.set_weight(bpy.data.objects["TailBase_EmitterGimbal"], "chest")
U.cylinder_between("TailBase_EmitterBody", EB0, EB1, 0.158, MAT['metal_mid'], sides=18)
U.set_weight(bpy.data.objects["TailBase_EmitterBody"], "chest")
U.torus("TailBase_EmitterRingA", EB0 + EAX * 0.18, EAX, 0.176, 0.042, MAT['metal_dark'], sides=20, rsegs=8)
U.set_weight(bpy.data.objects["TailBase_EmitterRingA"], "chest")
U.torus("TailBase_EmitterMuzzle", EB1, EAX, 0.185, 0.050, MAT['metal_dark'], sides=22, rsegs=8)
U.set_weight(bpy.data.objects["TailBase_EmitterMuzzle"], "chest")
U.cylinder_between("TailBase_EmitterBore", EB1 - EAX * 0.015, EB1 + EAX * 0.028, 0.100, MAT['eye_black'], sides=16)
U.set_weight(bpy.data.objects["TailBase_EmitterBore"], "chest")
U.cylinder_between("TailBase_EmitterGlow", EB1 + EAX * 0.026, EB1 + EAX * 0.034, 0.044, MAT['glow_pink'], sides=12)
U.set_weight(bpy.data.objects["TailBase_EmitterGlow"], "chest")
for s in (1, -1):
    U.cylinder_between(f"TailBase_EmitterStrut_{'L' if s > 0 else 'R'}", EB0 + V((0.04, s * 0.36, -0.014)), EB0 + EAX * 0.20 + V((0, s * 0.15, 0.0)), 0.054, MAT['metal_dark'], sides=10)
    U.set_weight(bpy.data.objects[f"TailBase_EmitterStrut_{'L' if s > 0 else 'R'}"], "chest")

# ============================================================================ tail club hood
log("building tail club hood")
club_outer, club_inner, club_uv = [], [], []
CLUB_K = 21
CLUB_US = [i / 12 for i in range(13)]
for u in CLUB_US:
    P, (T, B, N) = frame_at(CLUB_CURVE, CLUB_FR, u)
    r = D.club_radius(u)
    ro, ri, ru = [], [], []
    rib_env = math.sin(PI * min(1.0, u * 1.08)) ** 0.45 if 0 < u < 1 else 0.0
    for k in range(CLUB_K):
        a = U.lerp(-D.CLUB_AMAX, D.CLUB_AMAX, k / (CLUB_K - 1))
        exp = 2.0 / 2.2
        ca, sa = math.cos(a), math.sin(a)
        bump = 1.0 + (0.032 * math.exp(-(a / 0.18) ** 2) + 0.024 * (math.exp(-((a - 0.78) / 0.18) ** 2) + math.exp(-((a + 0.78) / 0.18) ** 2))) * rib_env

        def sect(rad):
            nn = math.copysign(abs(ca) ** exp, ca) * rad * 0.97 * bump
            bb = math.copysign(abs(sa) ** exp, sa) * rad * 1.06 * bump
            return P + N * nn + B * bb
        ro.append(sect(r))
        ri.append(sect(max(r - D.CLUB_THICK, r * 0.72)))
        ru.append(D.tile_uv('club', u, (a + D.CLUB_AMAX) / (2 * D.CLUB_AMAX)))
    club_outer.append(ro); club_inner.append(ri); club_uv.append(ru)
make_shell("Tail_ClubHood", club_outer, club_inner, MATS_PAINTED(), club_uv, "tail_club")

# ============================================================================ tail rotary cannon
log("building tail cannon")
GD = V((1.0, 0, -0.015)).normalized()
B0 = V((-1.50, 0, 10.52))
GLEN = 2.28
B1 = B0 + GD * GLEN
GU = V((0, 1, 0))
GV = GD.cross(GU).normalized()


def gun_part(obj, bone="tail_cannon"):
    U.set_weight(obj, bone)
    return obj


# gimbal & heavy yokes inside the hood
gun_part(U.uv_sphere("TailCannon_Gimbal", B0 - GD * 0.14, 0.32, MAT['metal_dark'], segs=20, rings=14))
for sgn in (1, -1):
    y1 = V((-1.86, sgn * 0.48, 10.80))
    y2 = B0 - GD * 0.02 + GU * (sgn * 0.38)
    gun_part(U.cylinder_between(f"TailCannon_Yoke_{'L' if sgn > 0 else 'R'}", y1, y2, 0.085, MAT['metal_dark'], sides=14), "tail_club")
    gun_part(U.uv_sphere(f"TailCannon_YokeBolt_{'L' if sgn > 0 else 'R'}", y2, 0.115, MAT['metal_mid'], segs=14, rings=10), "tail_club")
# rear motor housing
hpts = [B0 + GD * U.lerp(-0.38, 0.26, i / 6) for i in range(7)]
hrad = [0.22, 0.31, 0.355, 0.375, 0.36, 0.32, 0.275]


def housing_sec(t, i):
    r = hrad[i]
    return U.superellipse_section(22, r * 0.95, r * 1.06, 2.45)


gun_part(U.loft_along("TailCannon_MotorHousing", hpts, housing_sec, MAT['metal_dark'], frames=U.frames_along(hpts, (0, 1, 0))))
for k in range(5):
    c = B0 + GD * (-0.28 + 0.10 * k)
    gun_part(U.cylinder_between(f"TailCannon_HousingFin_{k}", c - GD * 0.026, c + GD * 0.026, 0.405 - 0.008 * k, MAT['metal_mid'], sides=22))
# deep cooling shroud collar between motor and barrels
muz_t = [-0.24, -0.15, -0.05, 0.04, 0.075, 0.085]
muz_r = [0.225, 0.30, 0.355, 0.365, 0.31, 0.265]
muz_pts = [B1 + GD * s for s in muz_t]


def muz_sec(t, i):
    return U.superellipse_section(26, muz_r[i], muz_r[i] * 1.02, 2.35)


gun_part(U.loft_along("TailCannon_BarrelShroud", muz_pts, muz_sec, MAT['metal_dark'], frames=U.frames_along(muz_pts, (0, 1, 0))))
gun_part(U.torus("TailCannon_ShroudBandA", B1 - GD * 0.11, GD, 0.325, 0.045, MAT['metal_mid'], sides=26, rsegs=8))
gun_part(U.torus("TailCannon_MuzzleCrown", B1 + GD * 0.020, GD, 0.305, 0.058, MAT['metal_silver'], sides=28, rsegs=10))
# central shaft + six rotary barrels
gun_part(U.cylinder_between("TailCannon_CenterShaft", B0 + GD * 0.20, B1 + GD * 0.10, 0.115, MAT['metal_dark'], sides=18))
for bi in range(6):
    a = TAU * bi / 6 + PI / 6
    off = GU * (math.cos(a) * 0.158) + GV * (math.sin(a) * 0.158)
    p0 = B0 + GD * 0.24 + off
    p1 = B1 + GD * 0.10 + off
    gun_part(U.cylinder_between(f"TailCannon_Barrel_{bi}", p0, p1, 0.062, MAT['metal_mid'], sides=14))
    gun_part(U.cylinder_between(f"TailCannon_BarrelSleeve_{bi}", p0 + GD * 0.06, p0 + GD * 0.72, 0.088, MAT['metal_dark'], sides=14))
    gun_part(U.cylinder_between(f"TailCannon_BarrelBore_{bi}", p1 - GD * 0.010, p1 + GD * 0.022, 0.043, MAT['eye_black'], sides=12))
    # muzzle sleeves for each barrel
    gun_part(U.cylinder_between(f"TailCannon_BarrelMuzzle_{bi}", p1 - GD * 0.16, p1 + GD * 0.018, 0.077, MAT['metal_dark'], sides=14))
# clamps around the cluster
for k, s in enumerate((0.82, 1.34, 1.92)):
    c = B0 + GD * s
    gun_part(U.torus(f"TailCannon_ClusterClamp_{k}", c, GD, 0.262, 0.052, MAT['metal_dark'], sides=24, rsegs=8))
# central emitter and feed cable
gun_part(U.cylinder_between("TailCannon_CenterEmitter", B1 + GD * 0.085, B1 + GD * 0.135, 0.060, MAT['glow_pink'], sides=14))
cab_ctrl = [V((-1.84, 0.38, 10.72)), V((-1.74, 0.40, 10.60)), B0 + GD * 0.04 + GU * 0.31 + GV * 0.19]
cab_pts = U.resample_polyline(U.catmull_rom(cab_ctrl, 8), 13)
ribbed_tube("TailCannon_FeedCable", cab_pts, 0.052, 9, MAT['rubber'], sides=9, ref_side=(0, 1, 0), weight="tail_club", amp=0.10)

# ============================================================================ arms
log("building arms")


def arm_points(s):
    S = V((0.14, s * 1.84, 6.98))
    E = V((0.30, s * 2.62, 6.35))
    W = V((0.78, s * 3.20, 5.10))
    H = V((0.98, s * 3.28, 4.72))
    return {"S": S, "E": E, "W": W, "H": H}


def forearm_ctrl(s):
    E = arm_points(s)["E"]
    W = arm_points(s)["W"]
    return [E, V((0.46, s * 2.86, 5.90)), V((0.64, s * 3.06, 5.50)), W]


def finger_curves(s):
    outer_ctrl = [
        (1.00, s * 3.62, 4.72), (1.32, s * 3.98, 4.48), (1.85, s * 4.28, 4.02),
        (2.45, s * 4.38, 3.42), (2.95, s * 4.24, 2.82), (3.22, s * 3.86, 2.36),
        (3.32, s * 3.32, 2.08), (3.16, s * 2.86, 1.98),
    ]
    inner_ctrl = [
        (1.02, s * 2.96, 4.58), (1.28, s * 2.70, 4.16), (1.66, s * 2.52, 3.72),
        (2.00, s * 2.46, 3.22), (2.22, s * 2.58, 2.78), (2.30, s * 2.76, 2.40),
        (2.22, s * 2.86, 2.16), (2.04, s * 2.74, 2.04),
    ]
    return {
        "outer": U.resample_polyline(U.catmull_rom(outer_ctrl, 12), 49),
        "inner": U.resample_polyline(U.catmull_rom(inner_ctrl, 12), 49),
        "outer_ctrl": outer_ctrl, "inner_ctrl": inner_ctrl,
    }


def build_gear(name, G, axis, radius_scale, mat, weight, R_MAP=0.66):
    gu, gv, gn = basis_from_z(axis)
    teeth = 14
    r_in, r_out = 0.465 * radius_scale, 0.585 * radius_scale
    pts2d = []
    for k in range(teeth):
        a0 = TAU * k / teeth
        for da, rr in [(-0.150, r_in), (-0.075, r_in), (-0.042, r_out), (0.042, r_out), (0.075, r_in), (0.150, r_in)]:
            a = a0 + da
            pts2d.append((math.cos(a) * rr, math.sin(a) * rr))
    gear = U.extrude_polygon(name, pts2d, G, gu, gv, 0.15 * radius_scale, mat, center2d=(0, 0))
    add_planar_paint_uv(gear, G, gu, gv, R_MAP * radius_scale, tile='gear')
    U.bevel(gear, width=0.018 * radius_scale, segments=2, angle=0.45)
    U.set_weight(gear, weight)
    g = U.cylinder_between(name + "_Hub", G - gn * 0.12 * radius_scale, G + gn * 0.19 * radius_scale, 0.20 * radius_scale, MAT['metal_mid'], sides=20)
    U.set_weight(g, weight)
    cap = U.cylinder_between(name + "_Cap", G + gn * 0.185 * radius_scale, G + gn * 0.235 * radius_scale, 0.115 * radius_scale, MAT['metal_dark'], sides=18)
    U.set_weight(cap, weight)
    ring = U.torus(name + "_Bezel", G + gn * 0.09 * radius_scale, gn, 0.45 * radius_scale, 0.045 * radius_scale, MAT['metal_mid'], sides=28, rsegs=9)
    U.set_weight(ring, weight)
    return gear


def core_radius_fore(t):
    return U.piecewise([0.0, 0.25, 0.7, 1.0], [0.265, 0.255, 0.232, 0.212], max(0.0, min(1.0, t)))


def core_radius_upper(t):
    return U.lerp(0.245, 0.225, max(0.0, min(1.0, t)))


def add_painted_bracer(prefix, src_pts, src_fr, u0, u1, clear_n, clear_b, core_fn, weight, arc=1.62, K=13):
    us = [0.0, 0.06, 0.13, 0.22, 0.34, 0.47, 0.60, 0.72, 0.82, 0.89, 0.94, 0.975, 1.0]
    sc_t = [0.0, 0.075, 0.17, 0.29, 0.43, 0.57, 0.72, 0.835, 0.915, 0.962, 1.0]
    sc_v = [0.80, 0.93, 1.00, 1.025, 1.045, 1.065, 1.09, 1.12, 1.145, 1.075, 0.90]
    outer_rings, inner_rings, uv_rings = [], [], []
    for uu in us:
        gt = U.lerp(u0, u1, uu)
        P, (T, B, N) = frame_at(src_pts, src_fr, gt)
        cr = core_fn(gt)
        sc = D.piecewise(sc_t, sc_v, uu)
        ro, ri, ru = [], [], []
        for k in range(K):
            a = U.lerp(-arc, arc, k / (K - 1))
            exp = 2.0 / 2.4
            ca, sa = math.cos(a), math.sin(a)
            rn = (cr + clear_n) * sc
            rb = (cr + clear_b) * sc
            n = math.copysign(abs(ca) ** exp, ca) * rn
            b = math.copysign(abs(sa) ** exp, sa) * rb
            if ca > 0:
                n *= 1.0 + 0.11 * ca ** 3
            ro.append(P + N * n + B * b)
            rn_i = max(0.025, rn - 0.050)
            rb_i = max(0.025, rb - 0.050)
            n2 = math.copysign(abs(ca) ** exp, ca) * rn_i
            b2 = math.copysign(abs(sa) ** exp, sa) * rb_i
            if ca > 0:
                n2 *= 1.0 + 0.11 * ca ** 3
            ri.append(P + N * n2 + B * b2)
            ru.append(D.tile_uv('bracer', uu, (a + arc) / (2 * arc)))
        outer_rings.append(ro); inner_rings.append(ri); uv_rings.append(ru)
    return make_shell(f"{prefix}_Shell", outer_rings, inner_rings, MATS_PAINTED(), uv_rings, weight)


def build_arm(s):
    suf = '.L' if s > 0 else '.R'
    ap = arm_points(s)
    S, E, W, H = ap['S'], ap['E'], ap['W'], ap['H']
    up_b = 'upper_arm' + suf
    fore_b = 'forearm' + suf
    palm_b = 'claw_palm' + suf

    # torso shoulder mount and ball
    U.cylinder_between(f"Shoulder_Mount{suf}", V((0.14, s * 1.20, 6.98)), S, 0.19, MAT['metal_dark'], sides=16)
    U.set_weight(bpy.data.objects[f"Shoulder_Mount{suf}"], "chest")
    ball = U.uv_sphere(f"Shoulder_Ball{suf}", S, 0.35, MAT['metal_dark'], segs=20, rings=14)
    U.set_weight(ball, "chest")
    # shoulder rosace gear (painted sigil face, facing forward/out/up)
    ngear = V((0.66, s * 0.20, 0.72)).normalized()
    G = S + ngear * 0.14 + V((0.04, s * 0.04, 0.02))
    build_gear(f"Shoulder_Gear{suf}", G, ngear, 1.0, MAT['metal_painted'], up_b)
    # secondary elbow-side rosace disc
    ngear_e = V((0.66, s * 0.30, 0.69)).normalized()
    Ge = E + ngear_e * 0.14 + V((0.04, s * 0.05, 0.02))
    build_gear(f"Elbow_Gear{suf}", Ge, ngear_e, 0.64, MAT['metal_painted'], up_b)

    # upper arm core
    udir = (E - S).normalized()
    up_ctrl = [S + udir * 0.10, S.lerp(E, 0.5) + V((0.03, s * 0.02, 0.02)), E - udir * 0.02]
    up_pts = U.resample_polyline(U.catmull_rom(up_ctrl, 8), 21)
    up_fr = U.frames_along(up_pts, (0, 1, 0))
    ribbed_tube(f"UpperArm_Core{suf}", up_pts, core_radius_upper, 3, MAT['metal_mid'], sides=14, ref_side=(0, 1, 0),
                frames=up_fr, weight=up_b, amp=0.055)
    # external piston under the upper arm
    rod_a = S.lerp(E, 0.15) + V((0.02, s * 0.02, -0.25))
    rod_b = S.lerp(E, 0.88) + V((0.02, 0, -0.22))
    U.cylinder_between(f"UpperArm_Rod{suf}", rod_a, rod_b, 0.052, MAT['metal_silver'], sides=12)
    U.set_weight(bpy.data.objects[f"UpperArm_Rod{suf}"], up_b)
    U.cylinder_between(f"UpperArm_RodSleeve{suf}", rod_a, rod_a.lerp(rod_b, 0.46), 0.075, MAT['metal_mid'], sides=12)
    U.set_weight(bpy.data.objects[f"UpperArm_RodSleeve{suf}"], up_b)
    # upper arm armor plates (open half-shells with clear gaps showing mechanics)
    for bi, (a0, a1) in enumerate([(0.10, 0.48), (0.57, 0.94)]):
        add_painted_bracer(f"UpperArm_Bracer{suf}_{bi}", up_pts, up_fr, a0, a1, 0.145, 0.115, core_radius_upper, up_b, arc=1.62)

    # elbow joint
    U.uv_sphere(f"Elbow_Ball{suf}", E, 0.285, MAT['metal_mid'], segs=18, rings=12)
    U.set_weight(bpy.data.objects[f"Elbow_Ball{suf}"], fore_b)
    U.torus(f"Elbow_Ring{suf}", E + udir.cross(V((0, 0, 1))).normalized() * 0.01, udir.cross(V((0, 0, 1))).normalized(), 0.25, 0.06, MAT['metal_silver'], sides=20, rsegs=8)
    U.set_weight(bpy.data.objects[f"Elbow_Ring{suf}"], fore_b)

    # forearm core + hoses + piston
    fctrl = forearm_ctrl(s)
    f_pts = U.resample_polyline(U.catmull_rom(fctrl, 10), 33)
    f_fr = U.frames_along(f_pts, (0, 1, 0))

    def core_sec(t, i):
        r = core_radius_fore(i / 32)
        return U.superellipse_section(16, r, r, 2.05)
    core = U.loft_along(f"Forearm_Core{suf}", f_pts, core_sec, MAT['metal_mid'], frames=f_fr)
    U.set_weight(core, fore_b)
    # ribbed inner hose visible through open side of the plates
    hpts = []
    for i, P in enumerate(f_pts):
        T, B, N = f_fr[i]
        hpts.append(P - N * 0.19 + B * (s * 0.10))
    hpts = U.resample_polyline(hpts, 25)
    ribbed_tube(f"Forearm_Hose{suf}", hpts, 0.047, 16, MAT['rubber'], sides=9, ref_side=(0, 1, 0), weight=fore_b, amp=0.10)
    # chrome actuator along the inner/back
    ppts = [P - N * 0.11 for P, (T, B, N) in zip(f_pts[5:-2], f_fr[5:-2])]
    U.tube_along(f"Forearm_PistonSleeve{suf}", ppts[:9], 0.070, 12, MAT['metal_mid'], ref_side=(0, 1, 0), weight=fore_b)
    U.tube_along(f"Forearm_PistonRod{suf}", ppts[8:], 0.046, 12, MAT['metal_silver'], ref_side=(0, 1, 0), weight=fore_b)
    # overlapping painted armor bracers with exposed mechanical gaps
    ranges = [(0.030, 0.39, 0.155, 0.125), (0.47, 0.75, 0.148, 0.118), (0.82, 0.970, 0.138, 0.110)]
    for bi, (u0, u1, cn, cb) in enumerate(ranges):
        add_painted_bracer(f"Forearm_Bracer{suf}_{bi}", f_pts, f_fr, u0, u1, cn, cb, core_radius_fore, fore_b, arc=1.62)

    # wrist ball + ring
    wb = U.uv_sphere(f"Wrist_Ball{suf}", W, 0.275, MAT['metal_dark'], segs=20, rings=14)
    U.set_weight(wb, fore_b)
    wdir = (H - W).normalized()
    U.torus(f"Wrist_Bearing{suf}", W + wdir * 0.04, wdir, 0.285, 0.060, MAT['metal_silver'], sides=22, rsegs=8)
    U.set_weight(bpy.data.objects[f"Wrist_Bearing{suf}"], fore_b)

    # palm shell
    ppts2 = U.resample_polyline(U.catmull_rom([W, W.lerp(H, 0.5) + V((0.02, 0, 0.02)), H], 8), 13)
    pfr = U.frames_along(ppts2, (0, 1, 0))

    def palm_sec(t, i):
        r = U.piecewise([0.0, 0.25, 0.62, 0.88, 1.0], [0.26, 0.34, 0.40, 0.37, 0.30], t)
        return U.superellipse_section(20, r * 1.03, r * 0.94, 2.4)
    palm = U.loft_along(f"Claw_Palm{suf}", ppts2, palm_sec, MAT['carapace_dark'], frames=pfr)
    U.set_weight(palm, palm_b)
    Psp, (Tsp, Bsp, Nsp) = frame_at(ppts2, pfr, 0.44)
    cone_tooth(f"Claw_PalmSpur{suf}", Psp + Nsp * 0.34, (Nsp * 0.86 - Tsp * 0.25), 0.34, 0.115, MAT['carapace'], sides=10, weight=palm_b)
    # hinge
    hinge = U.cylinder_between(f"Claw_Hinge{suf}", H + V((0, -s * 0.40, 0)), H + V((0, s * 0.40, 0)), 0.16, MAT['metal_dark'], sides=18)
    U.set_weight(hinge, palm_b)
    for hy, tag in ((s * 0.40, 'A'), (-s * 0.40, 'B')):
        cap = U.cylinder_between(f"Claw_HingeCap{tag}{suf}", H + V((0, hy - s * 0.035, 0)), H + V((0, hy + s * 0.035, 0)), 0.195, MAT['metal_mid'], sides=16)
        U.set_weight(cap, palm_b)

    # pincer fingers: convex-edge-corrected frames with ref_side = forward axis X
    fc = finger_curves(s)
    bnames = {"outer": ['claw_outer_01' + suf, 'claw_outer_02' + suf],
              "inner": ['claw_inner_01' + suf, 'claw_inner_02' + suf]}
    rn_t = [0.0, 0.09, 0.22, 0.42, 0.62, 0.79, 0.90, 0.965, 1.0]
    rn_v = [0.232, 0.302, 0.357, 0.362, 0.312, 0.224, 0.126, 0.056, 0.009]
    for kind in ("outer", "inner"):
        curve = fc[kind]
        frames = U.frames_along(curve, (1, 0, 0))
        # orient N to point to the convex side of the curve (away from local curvature centre)
        curv_dot = 0.0
        n = len(curve)
        for i in range(2, n - 2, 3):
            d2 = curve[i + 2] - curve[i + 1] * 2 + curve[i]
            curv_dot += frames[i][2].dot(d2)
        if curv_dot > 0:
            frames = [(T, -B, -N) for (T, B, N) in frames]

        def blade_sec(t, idx, _rnt=rn_t, _rnv=rn_v):
            tt = idx / (n - 1)
            rn = U.piecewise(_rnt, _rnv, tt)
            return U.blade_section(16, rn, rn * 0.54)
        wfn = chain_weight_curve(curve, bnames[kind], 0.11)
        blade = U.loft_along(f"Claw_{kind.capitalize()}{suf}", curve, blade_sec, MAT['claw'], frames=frames)
        U.set_weight(blade, wfn)
        # convex dorsal ridge
        kpts = []
        for i in range(26):
            tt = U.lerp(0.015, 0.965, i / 25)
            P, (T, B, N) = frame_at(curve, frames, tt)
            rn = U.piecewise(rn_t, rn_v, tt)
            kpts.append(P + N * (rn * 0.97))
        U.tube_along(f"Claw_{kind.capitalize()}Ridge{suf}", kpts,
                     lambda t: 0.010 + 0.034 * math.sin(PI * t) ** 0.62, 8, MAT['claw'],
                     ref_side=(1, 0, 0), weight=chain_weight_curve(kpts, bnames[kind], 0.11))
        # serrated teeth along concave edge (-N)
        for k in range(11):
            tt = U.lerp(0.095, 0.91, k / 10) + 0.010 * math.sin(k * 2.7 + (0.5 if kind == "inner" else 0.0))
            P, (T, B, N) = frame_at(curve, frames, tt)
            rn = U.piecewise(rn_t, rn_v, tt)
            rb_ = rn * 0.54
            base = P - N * (rn * 0.62) + B * (0.08 * rb_ * math.sin(k * 2.1))
            direction = (N * (-0.88) + T * (0.17 + 0.10 * math.sin(k * 1.6 + 1.0)) + B * (0.10 * math.sin(k * 1.9))).normalized()
            env = math.sin(PI * min(1.0, max(0.0, (tt - 0.05) / 0.90)) ** 0.9)
            length = (0.165 + 0.285 * env) * (0.86 + 0.22 * (0.5 + 0.5 * math.sin(k * 2.1 + (1.2 if kind == "inner" else 0.0))))
            radius = (0.052 + 0.068 * env) * (0.90 + 0.12 * math.sin(k * 1.7 + 0.3))
            tooth = cone_tooth(f"Claw_{kind.capitalize()}Tooth{suf}_{k}", base, direction, length, radius, MAT['teeth'], sides=8)
            U.set_weight(tooth, wfn(base))


def leg_points(s):
    return {
        "Hp": V((-0.12, s * 1.22, 5.82)),
        "K": V((0.16, s * 1.46, 3.72)),
        "A": V((0.02, s * 1.44, 1.14)),
        "F": V((0.32, s * 1.46, 0.55)),
        "T": V((0.98, s * 1.46, 0.14)),
    }


def leg_points_hip(s):
    return leg_points(s)["Hp"]


for s in (1, -1):
    build_arm(s)

# ============================================================================ legs
log("building legs")


def st_at(st, z, idx):
    zs = [r[0] for r in st]
    ys = [r[idx] for r in st]
    return D.piecewise(zs, ys, max(zs[0], min(zs[-1], z)))


def build_thigh_shell(s, weight):
    K = 19
    ST = D.THIGH_ST
    zs = [U.lerp(D.THIGH_ZMIN, D.THIGH_ZMAX, (i / 25) ** 0.96) for i in range(26)]
    zs[0], zs[-1] = D.THIGH_ZMIN, D.THIGH_ZMAX
    outer_rings, inner_rings, uv_rings = [], [], []
    for z in zs:
        cx = st_at(ST, z, 1)
        cy = st_at(ST, z, 2)
        rx = st_at(ST, z, 3)
        ry = st_at(ST, z, 4)
        thick = D.THIGH_THICK * U.clamp(min(rx, ry) / 0.28, 0.12, 1.0)
        exp = 2.0 / 2.25
        ro, ri, ru = [], [], []
        for k in range(K):
            a = U.lerp(D.THIGH_AMIN, D.THIGH_AMAX, k / (K - 1))
            ca, sa = math.cos(a), math.sin(a)
            nx = math.copysign(abs(ca) ** exp, ca)
            ny = math.copysign(abs(sa) ** exp, sa)
            ro.append(V((cx + rx * nx, s * (cy + ry * ny), z)))
            ri.append(V((cx + max(0.02, rx - thick) * nx, s * (cy + max(0.02, ry - thick) * ny), z)))
            ru.append(D.tile_uv('thigh_L' if s > 0 else 'thigh_R', (a - D.THIGH_AMIN) / (D.THIGH_AMAX - D.THIGH_AMIN),
                                (D.THIGH_ZMAX - z) / (D.THIGH_ZMAX - D.THIGH_ZMIN)))
        outer_rings.append(ro); inner_rings.append(ri); uv_rings.append(ru)
    return make_shell(f"Thigh_Shell{suf_from(s)}", outer_rings, inner_rings, MATS_PAINTED(), uv_rings, weight)


def suf_from(s):
    return '.L' if s > 0 else '.R'


def shin_station_point(z, s, a, grow=0.0):
    ST = D.SHIN_ST
    cx = st_at(ST, z, 1)
    cy = st_at(ST, z, 2)
    rx = st_at(ST, z, 3) + grow
    ry = st_at(ST, z, 4) + grow
    exp = 2.0 / 2.3
    ca, sa = math.cos(a), math.sin(a)
    base_x = math.copysign(abs(ca) ** exp, ca) * rx
    base_y = math.copysign(abs(sa) ** exp, sa) * ry
    # integrated longitudinal flutes on outer face
    taper = U.clamp(min(st_at(ST, z, 3), st_at(ST, z, 4)) / 0.34, 0.0, 1.0) ** 0.5
    bump = 1.0 + taper * (0.016 * math.exp(-(a / 0.15) ** 2)
                          + 0.010 * (math.exp(-((a - 0.62) / 0.15) ** 2) + math.exp(-((a + 0.62) / 0.15) ** 2)))
    return V((cx + base_x * bump, s * (cy + base_y * bump), z))


def build_shin_shell(s, weight):
    K = 21
    ST = D.SHIN_ST
    zs = [U.lerp(D.SHIN_ZMIN, D.SHIN_ZMAX, (i / 27) ** 0.96) for i in range(28)]
    zs[0], zs[-1] = D.SHIN_ZMIN, D.SHIN_ZMAX
    outer_rings, inner_rings, uv_rings = [], [], []
    for z in zs:
        cx = st_at(ST, z, 1)
        cy = st_at(ST, z, 2)
        rx = st_at(ST, z, 3)
        ry = st_at(ST, z, 4)
        thick = D.SHIN_THICK * U.clamp(min(rx, ry) / 0.28, 0.12, 1.0)
        exp = 2.0 / 2.3
        ro, ri, ru = [], [], []
        for k in range(K):
            a = U.lerp(-D.SHIN_AMAX, D.SHIN_AMAX, k / (K - 1))
            ro.append(shin_station_point(z, s, a, 0.0))
            ca, sa = math.cos(a), math.sin(a)
            nx = math.copysign(abs(ca) ** exp, ca)
            ny = math.copysign(abs(sa) ** exp, sa)
            ri.append(V((cx + max(0.02, rx - thick) * nx, s * (cy + max(0.02, ry - thick) * ny), z)))
            ru.append(D.tile_uv('shin_L' if s > 0 else 'shin_R', (a + D.SHIN_AMAX) / (2 * D.SHIN_AMAX),
                                (D.SHIN_ZMAX - z) / (D.SHIN_ZMAX - D.SHIN_ZMIN)))
        outer_rings.append(ro); inner_rings.append(ri); uv_rings.append(ru)
    return make_shell(f"Shin_Shell{suf_from(s)}", outer_rings, inner_rings, MATS_PAINTED(), uv_rings, weight)


def build_leg(s):
    suf = suf_from(s)
    thigh_b = 'thigh' + suf
    shin_b = 'shin' + suf
    foot_b = 'foot' + suf
    toe_b = 'toe' + suf
    lp = leg_points(s)
    Hp, K, A, F, T = lp['Hp'], lp['K'], lp['A'], lp['F'], lp['T']

    # ------------------------------------------------ thigh mechanics
    hipball = U.uv_sphere(f"Hip_Ball{suf}", Hp, 0.35, MAT['metal_dark'], segs=20, rings=14)
    U.set_weight(hipball, thigh_b)
    # twin main struts
    axis_dir = (K - Hp).normalized()
    # perpendicular offsets mostly in X and a bit in Y
    perp1 = V((0.18, s * 0.04, 0.0))
    perp2 = V((-0.17, s * 0.03, 0.0))
    for pi, off in enumerate((perp1, perp2)):
        pts = [Hp + off * 0.9, Hp.lerp(K, 0.5) + off * 1.15, K + off * 0.75]
        U.tube_along(f"Thigh_Strut{suf}_{pi}", U.resample_polyline(pts, 11), 0.115, 12, MAT['metal_dark'] if pi == 0 else MAT['metal_mid'],
                     ref_side=(0, 1, 0), weight=thigh_b)
    # central actuator bellows
    cpts = U.resample_polyline([Hp.lerp(K, 0.12), Hp.lerp(K, 0.5) + V((0, s * 0.02, 0)), Hp.lerp(K, 0.9)], 15)
    ribbed_tube(f"Thigh_Actuator{suf}", cpts, lambda t: 0.155 * (1 - 0.06 * t), 7, MAT['rubber'], sides=14,
                ref_side=(0, 1, 0), weight=thigh_b, amp=0.09)
    # chrome piston at the outer front
    pa = Hp + V((0.24, s * 0.04, -0.22))
    pb = K + V((0.26, s * 0.06, 0.15))
    U.cylinder_between(f"Thigh_Piston{suf}", pa, pb, 0.052, MAT['metal_silver'], sides=12)
    U.set_weight(bpy.data.objects[f"Thigh_Piston{suf}"], thigh_b)
    U.cylinder_between(f"Thigh_PistonSleeve{suf}", pa, pa.lerp(pb, 0.46), 0.076, MAT['metal_dark'], sides=12)
    U.set_weight(bpy.data.objects[f"Thigh_PistonSleeve{suf}"], thigh_b)
    # ribbed cable on inner side
    hp_pts = U.resample_polyline([Hp + V((-0.10, s * -0.22, -0.12)), Hp.lerp(K, 0.5) + V((-0.16, s * -0.24, 0)),
                                  K + V((-0.06, s * -0.16, 0.10))], 17)
    ribbed_tube(f"Thigh_Hose{suf}", hp_pts, 0.046, 12, MAT['rubber'], sides=9, ref_side=(0, 1, 0), weight=thigh_b, amp=0.10)

    # thigh painted armor shell
    build_thigh_shell(s, thigh_b)
    # mechanical knee hinge (exposed)
    knee = U.uv_sphere(f"Knee_Core{suf}", K, 0.29, MAT['metal_dark'], segs=18, rings=12)
    U.set_weight(knee, thigh_b)
    hinge = U.cylinder_between(f"Knee_Hinge{suf}", K + V((0, -0.34, 0)), K + V((0, 0.34, 0)), 0.215, MAT['metal_mid'], sides=18)
    U.set_weight(hinge, thigh_b)
    for hy, tag in ((s * 0.355, 'A'), (-s * 0.355, 'B')):
        hc = U.cylinder_between(f"Knee_Cap{tag}{suf}", K + V((0, hy - s * 0.03, 0)), K + V((0, hy + s * 0.03, 0)), 0.235, MAT['metal_dark'], sides=18)
        U.set_weight(hc, thigh_b)
    # front knee armor spur / small guard (dark, structural)
    U.cylinder_between(f"Knee_FrontServo{suf}", K + V((0.24, 0, -0.16)), K + V((0.30, 0, 0.18)), 0.075, MAT['metal_silver'], sides=12)
    U.set_weight(bpy.data.objects[f"Knee_FrontServo{suf}"], thigh_b)

    # ------------------------------------------------ shin mechanics
    core_ctrl = [K, K.lerp(A, 0.5) + V((-0.05, 0, 0)), A]
    scpts = U.resample_polyline(core_ctrl, 13)
    ribbed_tube(f"Shin_Core{suf}", scpts, lambda t: 0.155 * (1 - 0.08 * t), 6, MAT['metal_dark'], sides=14,
                ref_side=(0, 1, 0), weight=shin_b, amp=0.06)
    # twin exposed rear actuators (back gap of the shin shell)
    for pi, off in enumerate((V((-0.17, s * 0.10, 0)), V((-0.15, s * -0.10, 0)))):
        pa = K + off + V((0, 0, -0.18))
        pb = A + off + V((0, 0, 0.20))
        U.cylinder_between(f"Shin_Rod{suf}_{pi}", pa, pb, 0.052, MAT['metal_silver'], sides=12)
        U.set_weight(bpy.data.objects[f"Shin_Rod{suf}_{pi}"], shin_b)
        U.cylinder_between(f"Shin_RodSleeve{suf}_{pi}", pa, pa.lerp(pb, 0.44), 0.078, MAT['metal_mid'], sides=12)
        U.set_weight(bpy.data.objects[f"Shin_RodSleeve{suf}_{pi}"], shin_b)
    shpts = U.resample_polyline([K + V((-0.20, s * 0.22, -0.12)), K.lerp(A, 0.5) + V((-0.24, s * 0.20, 0)), A + V((-0.12, s * 0.14, 0.06))], 15)
    ribbed_tube(f"Shin_Hose{suf}", shpts, 0.044, 10, MAT['rubber'], sides=9, ref_side=(0, 1, 0), weight=shin_b, amp=0.10)

    # shin painted armor shell (pink with flame motif on left)
    build_shin_shell(s, shin_b)

    # ------------------------------------------------ ankle & mechanical foot
    ankle = U.uv_sphere(f"Ankle_Ball{suf}", A, 0.245, MAT['metal_dark'], segs=18, rings=12)
    U.set_weight(ankle, shin_b)
    # ankle housing collar
    for k, hz in enumerate((0.98, 1.10)):
        tor = U.torus(f"Ankle_Bearing{suf}_{k}", V((0.03, s * 1.45, hz)), V((0, 0, 1)), 0.21 - 0.02 * k, 0.052, MAT['metal_mid'], sides=20, rsegs=8)
        U.set_weight(tor, foot_b if k == 0 else shin_b)
    # exposed ankle pistons
    for pi, dy in enumerate((0.15, -0.15)):
        pa = V((0.02, s * 1.45 + dy, 0.78))
        pb = V((0.04, s * 1.45 + dy * 0.8, 1.26))
        U.cylinder_between(f"Ankle_Piston{suf}_{pi}", pa, pb, 0.048, MAT['metal_silver'], sides=10)
        U.set_weight(bpy.data.objects[f"Ankle_Piston{suf}_{pi}"], foot_b)
        U.cylinder_between(f"Ankle_PistonSleeve{suf}_{pi}", pa, pa.lerp(pb, 0.5), 0.072, MAT['metal_dark'], sides=10)
        U.set_weight(bpy.data.objects[f"Ankle_PistonSleeve{suf}_{pi}"], foot_b)

    # heavy mechanical boot: wide plinth ring + tapered bell + bolted panels
    BCX, BCY = 0.20, 1.48
    plinth_st = [(0.00, 0.86, 0.76), (0.05, 1.00, 0.88), (0.12, 1.04, 0.92), (0.19, 1.02, 0.90), (0.24, 0.95, 0.84)]
    bell_st = [(0.22, 0.95, 0.84), (0.30, 0.90, 0.79), (0.44, 0.82, 0.71), (0.60, 0.68, 0.58),
               (0.76, 0.50, 0.42), (0.88, 0.34, 0.29), (0.94, 0.22, 0.20)]
    for nm, st_, npow, nsides in (("Foot_Plinth", plinth_st, 3.0, 22), ("Foot_Bell", bell_st, 2.55, 20)):
        rings = []
        for (z, rx, ry) in st_:
            sec = U.superellipse_section(nsides, rx, ry, npow)
            rings.append([V((BCX + a, s * (BCY + b), z)) for a, b in sec])
        obj = U.loft_rings(f"{nm}{suf}", rings, MAT['metal_dark'])
        U.set_weight(obj, foot_b)
    # structural bands
    for k, (bz, st_, npow, extra, rr, mname) in enumerate([
            (0.115, plinth_st, 3.0, 0.020, 0.060, 'metal_mid'),
            (0.325, bell_st, 2.55, 0.018, 0.040, 'metal_dark'),
            (0.585, bell_st, 2.55, 0.020, 0.040, 'metal_mid')]):
        rx = D.piecewise([r[0] for r in st_], [r[1] for r in st_], bz) + extra
        ry = D.piecewise([r[0] for r in st_], [r[2] for r in st_], bz) + extra
        loop = []
        for j in range(26):
            a = TAU * j / 26
            exp = 2.0 / npow
            loop.append(V((BCX + rx * math.copysign(abs(math.cos(a)) ** exp, math.cos(a)),
                           s * (BCY + ry * math.copysign(abs(math.sin(a)) ** exp, math.sin(a))), bz)))
        band = U.tube_loop(f"Foot_BootBand{suf}_{k}", loop, rr, 8, MAT[mname], axis_hint=V((0, 0, 1)))
        U.set_weight(band, foot_b)
    # plinth rivet heads
    for k in range(10):
        a = TAU * k / 10 + 0.15
        exp = 2.0 / 3.0
        px = BCX + 1.045 * math.copysign(abs(math.cos(a)) ** exp, math.cos(a))
        py = s * (BCY + 0.925 * math.copysign(abs(math.sin(a)) ** exp, math.sin(a)))
        bolt = U.uv_sphere(f"Foot_Rivet{suf}_{k}", V((px, py, 0.160)), 0.044, MAT['metal_silver'], segs=10, rings=6, scale=(1.0, 1.0, 0.62))
        U.set_weight(bolt, foot_b)
    # vertical armor ribs framing the bell panels
    for ri, ang in enumerate((-1.32, -0.66, 0.0, 0.66, 1.32)):
        pts = []
        for j in range(9):
            z = U.lerp(0.255, 0.885, j / 8)
            rx = D.piecewise([r[0] for r in bell_st], [r[1] for r in bell_st], z) + 0.012
            ry = D.piecewise([r[0] for r in bell_st], [r[2] for r in bell_st], z) + 0.012
            exp = 2.0 / 2.55
            ca, sa = math.cos(ang), math.sin(ang)
            pts.append(V((BCX + rx * math.copysign(abs(ca) ** exp, ca), s * (BCY + ry * math.copysign(abs(sa) ** exp, sa)), z)))
        rib = U.tube_along(f"Foot_BellRib{suf}_{ri}", pts, lambda t: 0.026 + 0.018 * math.sin(PI * t) ** 0.5, 8,
                           MAT['metal_mid'], ref_side=(0, 1, 0), weight=foot_b)
    # angular front toe plate (toe bone)
    cap_ctrl = [V((0.62, s * BCY, 0.33)), V((0.90, s * BCY, 0.27)), V((1.12, s * BCY, 0.17)), V((1.25, s * BCY, 0.095))]
    cap_pts = U.resample_polyline(U.catmull_rom(cap_ctrl, 8), 11)
    cfr = U.frames_along(cap_pts, (0, 1, 0))

    def cap_sec(t, i):
        rn = U.piecewise([0.0, 0.25, 0.62, 0.88, 1.0], [0.26, 0.275, 0.215, 0.14, 0.055], i / 10)
        rb_ = U.piecewise([0.0, 0.25, 0.62, 0.88, 1.0], [0.36, 0.39, 0.31, 0.21, 0.09], i / 10)
        return U.superellipse_section(16, rn, rb_, 2.9)
    U.loft_along(f"Foot_ToePlate{suf}", cap_pts, cap_sec, MAT['metal_mid'], frames=cfr, weight=toe_b)
    # heel blade/strut at back
    heel_ctrl = [V((0.02, s * BCY, 0.44)), V((-0.32, s * BCY, 0.33)), V((-0.56, s * BCY, 0.12))]
    hpts = U.resample_polyline(U.catmull_rom(heel_ctrl, 8), 9)
    U.tube_along(f"Foot_Heel{suf}", hpts, lambda t: U.piecewise([0.0, 0.3, 1.0], [0.18, 0.145, 0.028], t),
                 12, MAT['metal_dark'], ref_side=(0, 1, 0), weight=foot_b)
    U.cylinder_between(f"Foot_AnkleStrut{suf}", A + V((0, 0, -0.08)), V((0.14, s * BCY, 0.76)), 0.125, MAT['metal_mid'], sides=14)
    U.set_weight(bpy.data.objects[f"Foot_AnkleStrut{suf}"], foot_b)


for s in (1, -1):
    build_leg(s)

# ============================================================================ back spikes / chitin accents (form only)
log("building dorsal spikes")
for s in (1, -1):
    suf = 'L' if s > 0 else 'R'
    # small chitin spikes on the upper rear shell shoulders
    base = torso_point(0.76, s * 2.18, inset=0.02)
    U_dir = V((-0.40, s * 0.55, 0.62)).normalized()
    cone_tooth(f"Dorsal_SpikeA_{suf}", base, U_dir, 0.42, 0.085, MAT['carapace_dark'], sides=9, weight="chest")
    base2 = torso_point(0.87, s * 1.95, inset=0.02)
    U_dir2 = V((-0.32, s * 0.50, 0.72)).normalized()
    cone_tooth(f"Dorsal_SpikeB_{suf}", base2, U_dir2, 0.28, 0.064, MAT['carapace_dark'], sides=8, weight="chest")

# ============================================================================ finalize mesh
log("joining mesh parts")
mesh_objs = [o for o in COL.objects if o.type == 'MESH']
tri_stats = sorted([(sum(len(p.vertices) - 2 for p in o.data.polygons), o.name) for o in mesh_objs], reverse=True)
log("parts:", len(mesh_objs), "top tris:", [(n, t) for t, n in tri_stats[:16]])
grp = defaultdict(int)
for t, n in tri_stats:
    key = n.split('_')[0].split('.')[0]
    grp[key] += t
log("tri groups:", sorted(grp.items(), key=lambda kv: -kv[1])[:18])

for o in bpy.context.selected_objects:
    o.select_set(False)
active = bpy.data.objects["Torso_Shell"]
active.select_set(True)
for o in mesh_objs:
    o.select_set(True)
bpy.context.view_layer.objects.active = active
bpy.ops.object.join()
model = bpy.context.view_layer.objects.active
model.name = "SlaaneshSubjugator_Mesh"
model.data.name = "SlaaneshSubjugator_MeshData"
for o in bpy.context.selected_objects:
    o.select_set(False)
for me in list(bpy.data.meshes):
    if me.users == 0:
        bpy.data.meshes.remove(me)
log("joined verts", len(model.data.vertices), "polys", len(model.data.polygons))
try:
    model.data.set_sharp_from_angle(angle=math.radians(42))
except Exception as e:
    log("sharp angle failed", e)

# UV unwrap for final baking: preserve PaintUV, add fresh UVMap as active layer
log("UV unwrap...")
if model.data.uv_layers.get("PaintUV") is None:
    model.data.uv_layers.new(name="PaintUV")
uvm = model.data.uv_layers.new(name="UVMap")
model.data.uv_layers.active = uvm
model.data.uv_layers.active_index = len(model.data.uv_layers) - 1
bpy.context.view_layer.objects.active = model
model.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
try:
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.0035, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
except Exception as e:
    log("smart project error", e)
bpy.ops.object.mode_set(mode='OBJECT')
model.select_set(False)
# ensure smart_project did not touch PaintUV
if model.data.uv_layers.active:
    model.data.uv_layers.active_index = [l.name for l in model.data.uv_layers].index("UVMap")
log("uv layers", [(l.name, l.active) for l in model.data.uv_layers])

# ============================================================================ armature
log("building armature")
arm_data = bpy.data.armatures.new("SlaaneshSubjugator_Armature")
rig = bpy.data.objects.new("SlaaneshSubjugator_Rig", arm_data)
COL.objects.link(rig)
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
eb = arm_data.edit_bones
bone_defs = [
    ("root", (0, 0, 0), (0.8, 0, 0), None, False),
    ("pelvis", (0.0, 0, 5.45), (0.03, 0, 6.05), "root", True),
    ("spine_01", (0.03, 0, 6.05), (0.04, 0, 6.75), "pelvis", True),
    ("spine_02", (0.04, 0, 6.75), (0.03, 0, 7.35), "spine_01", True),
    ("chest", (0.03, 0, 7.35), (-0.02, 0, 8.02), "spine_02", True),
    ("jaw", (0.70, 0, 5.86), (1.02, 0, 5.42), "chest", True),
]
for s in (1, -1):
    suf = suf_from(s)
    ap = arm_points(s)
    S, E, W, H = ap['S'], ap['E'], ap['W'], ap['H']
    fc = finger_curves(s)
    # eye bone
    Pe = torso_point(0.345, s * 0.58)
    _, Pe_n = torso_surface(0.345, s * 0.58, 0.0)
    bone_defs.append(("eye" + suf, tuple(Pe), tuple(Pe + Pe_n * 0.35), "chest", True))
    bone_defs += [
        ("upper_arm" + suf, tuple(S), tuple(E), "chest", True),
        ("forearm" + suf, tuple(E), tuple(W), "upper_arm" + suf, True),
        ("claw_palm" + suf, tuple(W), tuple(H), "forearm" + suf, True),
        ("claw_outer_01" + suf, tuple(H), tuple(fc["outer"][24]), "claw_palm" + suf, True),
        ("claw_outer_02" + suf, tuple(fc["outer"][24]), tuple(fc["outer"][-1]), "claw_outer_01" + suf, True),
        ("claw_inner_01" + suf, tuple(H), tuple(fc["inner"][24]), "claw_palm" + suf, True),
        ("claw_inner_02" + suf, tuple(fc["inner"][24]), tuple(fc["inner"][-1]), "claw_inner_01" + suf, True),
    ]
    lp = leg_points(s)
    Hp, K, A, F, Tt = lp['Hp'], lp['K'], lp['A'], lp['F'], lp['T']
    bone_defs += [
        ("thigh" + suf, tuple(Hp), tuple(K), "pelvis", True),
        ("shin" + suf, tuple(K), tuple(A), "thigh" + suf, True),
        ("foot" + suf, tuple(A), tuple(F), "shin" + suf, True),
        ("toe" + suf, tuple(F), tuple(Tt), "foot" + suf, True),
    ]
for i, bn in enumerate(TAIL_BONES):
    parent = "chest" if i == 0 else TAIL_BONES[i - 1]
    bone_defs.append((bn, tuple(TAIL_JOINTS[i]), tuple(TAIL_JOINTS[i + 1]), parent, True))
bone_defs += [
    ("tail_club", tuple(sample_t(CLUB_CURVE, 0.0)), tuple(sample_t(CLUB_CURVE, 0.72)), "tail_06", True),
    ("tail_cannon", tuple(B0 - GD * 0.10), tuple(B1), "tail_club", True),
]
created = {}
for name, head, tail, parent, deform in bone_defs:
    b = eb.new(name)
    b.head = V(head)
    b.tail = V(tail)
    b.use_deform = deform
    if parent:
        b.parent = created[parent]
        b.use_connect = False
    try:
        up = V((0, 0, 1)) if abs((b.tail - b.head).normalized().z) < 0.88 else V((0, 1, 0))
        b.align_roll(up)
    except Exception:
        pass
    created[name] = b
bpy.ops.object.mode_set(mode='OBJECT')
rig.select_set(False)
rig.show_in_front = True
arm_data.display_type = 'OCTAHEDRAL'

model.parent = rig
mod = model.modifiers.new("Armature", 'ARMATURE')
mod.object = rig
mod.use_vertex_groups = True
for pb in rig.pose.bones:
    pb.rotation_mode = 'QUATERNION'

# ============================================================================ validation
log("weights validation")
vg_names = [g.name for g in model.vertex_groups]
bone_names = set(b.name for b in arm_data.bones)
missing_groups = sorted(bone_names - set(vg_names) - {"root"})
extra_groups = sorted(set(vg_names) - bone_names)
unweighted = 0
bad_sums = 0
max_infl = 0
for v in model.data.vertices:
    ws = [g.weight for g in v.groups if g.weight > 1e-5]
    if not ws:
        unweighted += 1
    else:
        max_infl = max(max_infl, len(ws))
        if abs(sum(ws) - 1.0) > 0.02:
            bad_sums += 1
tris = sum(len(p.vertices) - 2 for p in model.data.polygons)
log("bones", len(arm_data.bones), "groups", len(vg_names), "unweighted", unweighted, "bad_sums", bad_sums,
    "max_infl", max_infl, "extra_groups", extra_groups, "deform_without_group", missing_groups)
log("TRIS", tris, "VERTS", len(model.data.vertices), "MATS", [m.name for m in model.data.materials])
log("bounds", tuple(round(f(v.co[i] for v in model.data.vertices), 3) for i in range(3) for f in (min, max)))

scene.render.engine = 'BLENDER_EEVEE'
scene.unit_settings.system = 'METRIC'
out_blend = os.path.join(WORKSPACE, "SlaaneshSubjugator.blend")
bpy.ops.wm.save_as_mainfile(filepath=out_blend)
log("saved", out_blend)
