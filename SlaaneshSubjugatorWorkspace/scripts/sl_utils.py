"""Procedural mesh helpers for the Slaanesh Subjugator build (Blender 5.x)."""
import bpy
import bmesh
import math
from mathutils import Vector, Matrix

TAU = 2.0 * math.pi
CURRENT_COLLECTION = None


def set_collection(coll):
    global CURRENT_COLLECTION
    CURRENT_COLLECTION = coll


def smoothstep(a, b, x):
    if a == b:
        return 0.0 if x < a else 1.0
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3.0 - 2.0 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def piecewise(xs, ys, x):
    """Smooth 1D Hermite interpolation through (xs, ys)."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(n):
        if i == 0:
            m[i] = d[0]
        elif i == n - 1:
            m[i] = d[-1]
        else:
            if d[i - 1] * d[i] <= 0:
                m[i] = 0.0
            else:
                w1 = 2 * (xs[i + 1] - xs[i]) + (xs[i] - xs[i - 1])
                w2 = (xs[i + 1] - xs[i]) + 2 * (xs[i] - xs[i - 1])
                m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    for i in range(n - 1):
        if xs[i] <= x <= xs[i + 1]:
            h = xs[i + 1] - xs[i]
            t = (x - xs[i]) / h
            t2 = t * t
            t3 = t2 * t
            h00 = 2 * t3 - 3 * t2 + 1
            h10 = t3 - 2 * t2 + t
            h01 = -2 * t3 + 3 * t2
            h11 = t3 - t2
            return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]
    return ys[-1]


def catmull_rom(pts, per_seg=8):
    """Open Catmull-Rom polyline through pts (Vectors or tuples)."""
    P = [Vector(p) for p in pts]
    if len(P) < 2:
        return P
    ext = [P[0] + (P[0] - P[1])] + P + [P[-1] + (P[-1] - P[-2])]
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        for j in range(per_seg):
            t = j / per_seg
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-1].copy())
    return out


def arc_params(pts):
    cum = [0.0]
    for i in range(1, len(pts)):
        cum.append(cum[-1] + (pts[i] - pts[i - 1]).length)
    total = cum[-1] if cum[-1] > 1e-9 else 1.0
    return [c / total for c in cum]


def resample_polyline(pts, n):
    """Resample polyline uniformly by arc length into n points."""
    P = [Vector(p) for p in pts]
    if len(P) == 1:
        return [P[0].copy() for _ in range(n)]
    cum = [0.0]
    for i in range(1, len(P)):
        cum.append(cum[-1] + (P[i] - P[i - 1]).length)
    total = cum[-1]
    out = []
    for k in range(n):
        target = total * k / (n - 1)
        j = 0
        while j < len(cum) - 2 and cum[j + 1] < target:
            j += 1
        seg = cum[j + 1] - cum[j]
        t = 0.0 if seg < 1e-12 else (target - cum[j]) / seg
        out.append(P[j].lerp(P[j + 1], t))
    return out


def frames_along(points, ref_side=(0, 1, 0)):
    """Return list of (T, B, N) frames. N = T x B, B ~ ref_side orthogonalized."""
    pts = [Vector(p) for p in points]
    ref = Vector(ref_side).normalized()
    frames = []
    for i in range(len(pts)):
        if i == 0:
            T = pts[1] - pts[0]
        elif i == len(pts) - 1:
            T = pts[-1] - pts[-2]
        else:
            T = pts[i + 1] - pts[i - 1]
        if T.length < 1e-9:
            T = Vector((1, 0, 0))
        T.normalize()
        B = ref - T * T.dot(ref)
        if B.length < 1e-5:
            alt = Vector((0, 0, 1)) if abs(ref.z) < 0.9 else Vector((1, 0, 0))
            B = alt - T * T.dot(alt)
        B.normalize()
        N = T.cross(B)
        N.normalize()
        frames.append((T, B, N))
    return frames


def superellipse_section(segs, rn, rb, power=2.0):
    """Closed cross-section in (n, b) coordinates. power=2 -> ellipse, >2 -> boxy."""
    exp = 2.0 / power
    out = []
    for k in range(segs):
        a = TAU * k / segs
        ca, sa = math.cos(a), math.sin(a)
        n = math.copysign(abs(ca) ** exp, ca) * rn
        b = math.copysign(abs(sa) ** exp, sa) * rb
        out.append((n, b))
    return out


def blade_section(segs, rn, rb):
    """Asymmetric blade / talon cross-section. +n is the convex outer edge, -n the sharp inner edge."""
    # unit profile, star-shaped around its centroid; interpolate around circle with radius modulation
    base = []
    for k in range(segs):
        a = TAU * k / segs
        ca, sa = math.cos(a), math.sin(a)
        # thicker & rounded on +n side, thin & pointed on -n side
        if ca >= 0:
            n = ca ** 0.85
            b = math.copysign(abs(sa) ** 0.85, sa) * (0.62 - 0.20 * ca)
        else:
            n = -((-ca) ** 1.25) * 0.92
            b = math.copysign(abs(sa) ** 1.2, sa) * (0.22 + 0.40 * (1.0 + ca))
        base.append((n * rn, b * rb))
    return base


def new_mesh_obj(name, verts, faces, material=None, collection=None, recalc=True):
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata([tuple(v) for v in verts], [], [list(f) for f in faces])
    mesh.update()
    if recalc:
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(mesh)
        bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    (collection or CURRENT_COLLECTION or bpy.context.scene.collection).objects.link(obj)
    if material is not None:
        mesh.materials.append(material)
    return obj


def loft_rings(name, rings, material=None, collection=None, cap_start=True, cap_end=True, closed_tube=False):
    """Build a mesh from a list of rings (each ring is list of world-space points)."""
    n = len(rings[0])
    verts = []
    for ring in rings:
        assert len(ring) == n
        verts.extend(ring)
    faces = []
    nr = len(rings)
    seg_count = nr if closed_tube else nr - 1
    for i in range(seg_count):
        i2 = (i + 1) % nr
        for j in range(n):
            j2 = (j + 1) % n
            faces.append([i * n + j, i * n + j2, i2 * n + j2, i2 * n + j])
    if not closed_tube:
        if cap_start:
            faces.append([j for j in reversed(range(n))])
        if cap_end:
            faces.append([(nr - 1) * n + j for j in range(n)])
    return new_mesh_obj(name, verts, faces, material, collection)


def loft_along(name, pts, section_fn, material, ref_side=(0, 1, 0), frames=None, collection=None, cap_start=True, cap_end=True, weight=None):
    """Loft along path pts. section_fn(t, i) -> list of (n, b) coordinates."""
    pts = [Vector(p) for p in pts]
    fr = frames or frames_along(pts, ref_side)
    rings = []
    npts = len(pts)
    for i, (P, (T, B, N)) in enumerate(zip(pts, fr)):
        t = i / max(1, npts - 1)
        sec = section_fn(t, i)
        rings.append([P + N * a + B * b for a, b in sec])
    obj = loft_rings(name, rings, material, collection, cap_start, cap_end)
    if weight is not None:
        set_weight(obj, weight)
    return obj


def tube_along(name, pts, radius, sides, material, ref_side=(0, 1, 0), frames=None, collection=None, weight=None):
    def sec(t, i):
        r = radius(t) if callable(radius) else radius
        return [(math.cos(TAU * k / sides) * r, math.sin(TAU * k / sides) * r) for k in range(sides)]
    obj = loft_along(name, pts, sec, material, ref_side=ref_side, frames=frames, collection=collection)
    if weight is not None:
        set_weight(obj, weight)
    return obj


def tube_loop(name, loop_pts, radius, sides, material, axis_hint, collection=None):
    """Closed torus-like tube following a closed loop of centers, with loop plane ~perp to axis_hint."""
    loop = [Vector(p) for p in loop_pts]
    n = len(loop)
    axis = Vector(axis_hint).normalized()
    rings = []
    for i in range(n):
        P = loop[i]
        T = (loop[(i + 1) % n] - loop[(i - 1) % n])
        if T.length < 1e-9:
            T = Vector((1, 0, 0))
        T.normalize()
        B = axis - T * T.dot(axis)
        if B.length < 1e-5:
            B = Vector((0, 0, 1)) if abs(axis.z) < 0.9 else Vector((1, 0, 0))
            B = B - T * T.dot(B)
        B.normalize()
        N = T.cross(B).normalized()
        rad = radius(i / n) if callable(radius) else radius
        rings.append([P + N * math.cos(TAU * k / sides) * rad + B * math.sin(TAU * k / sides) * rad for k in range(sides)])
    return loft_rings(name, rings, material, collection, closed_tube=True)


def uv_sphere(name, center, radius, material, collection=None, segs=24, rings=16, scale=(1, 1, 1), rotation=None):
    """UV sphere / ellipsoid. rotation is optional Matrix (3x3)."""
    c = Vector(center)
    verts = []
    faces = []
    top = Vector((0, 0, 1))
    for r in range(rings + 1):
        theta = math.pi * r / rings  # 0 at top
        z = math.cos(theta)
        rr = math.sin(theta)
        for s in range(segs):
            phi = TAU * s / segs
            v = Vector((math.cos(phi) * rr * scale[0], math.sin(phi) * rr * scale[1], z * scale[2])) * radius
            if rotation is not None:
                v = rotation @ v
            verts.append(c + v)
    for r in range(rings):
        for s in range(segs):
            s2 = (s + 1) % segs
            a = r * segs + s
            b = r * segs + s2
            c2 = (r + 1) * segs + s2
            d = (r + 1) * segs + s
            if r == 0:
                faces.append([a, c2, d])
            elif r == rings - 1:
                faces.append([a, b, d])
            else:
                faces.append([a, b, c2, d])
    return new_mesh_obj(name, verts, faces, material, collection)


def cylinder_between(name, p1, p2, radius, material, sides=16, collection=None, caps=True, r2=None):
    p1 = Vector(p1)
    p2 = Vector(p2)
    axis = p2 - p1
    L = axis.length
    if L < 1e-9:
        return None
    T = axis / L
    ref = Vector((0, 0, 1)) if abs(T.z) < 0.9 else Vector((1, 0, 0))
    B = (ref - T * T.dot(ref)).normalized()
    N = T.cross(B).normalized()
    r2 = radius if r2 is None else r2
    rings = []
    for P, r in ((p1, radius), (p2, r2)):
        rings.append([P + N * math.cos(TAU * k / sides) * r + B * math.sin(TAU * k / sides) * r for k in range(sides)])
    return loft_rings(name, rings, material, collection, cap_start=caps, cap_end=caps)


def torus(name, center, axis, R, r, material, sides=24, rsegs=10, collection=None, scale=(1, 1)):
    """Torus at center around axis. scale=(su,sv) allows elliptical ring radii R*su, R*sv."""
    c = Vector(center)
    A = Vector(axis).normalized()
    ref = Vector((0, 0, 1)) if abs(A.z) < 0.9 else Vector((1, 0, 0))
    U = (ref - A * A.dot(ref)).normalized()
    V = A.cross(U).normalized()
    rings = []
    for i in range(sides):
        a = TAU * i / sides
        radial = U * math.cos(a) * scale[0] + V * math.sin(a) * scale[1]
        rdir = radial.normalized()
        P = c + radial * R
        rings.append([P + rdir * math.cos(TAU * k / rsegs) * r + A * math.sin(TAU * k / rsegs) * r for k in range(rsegs)])
    return loft_rings(name, rings, material, collection, closed_tube=True)


def extrude_polygon(name, pts2d, center, u, v, thickness, material, collection=None, center2d=None):
    """Extrude a star-shaped 2D polygon (local coords along u,v) along u x v by thickness."""
    c = Vector(center)
    u = Vector(u).normalized()
    v = Vector(v).normalized()
    nrm = u.cross(v).normalized()
    pts = [Vector((p[0], p[1], 0)) for p in pts2d]
    if center2d is None:
        cx = sum(p.x for p in pts) / len(pts)
        cy = sum(p.y for p in pts) / len(pts)
    else:
        cx, cy = center2d
    m = len(pts)
    verts = []
    # front (+nrm), back (-nrm)
    for sign in (1, -1):
        for p in pts:
            verts.append(c + u * (p.x - cx) + v * (p.y - cy) + nrm * (sign * thickness * 0.5))
        verts.append(c + u * (0) + v * (0) + nrm * (sign * thickness * 0.5))  # center index m
    faces = []
    for i in range(m):
        i2 = (i + 1) % m
        faces.append([m, i, i2])  # front fan
        faces.append([2 * m + 3 + i, 2 * m + 3 + i2, 2 * m + 3])  # back fan (indices offset by m+1)
        faces.append([i, m + 1 + i, m + 1 + i2, i2])  # side
    # fix back indices: back shell starts at m+1, its center is m+1+m = 2m+1
    faces = []
    for i in range(m):
        i2 = (i + 1) % m
        b0 = m + 1 + i
        b1 = m + 1 + i2
        bc = 2 * m + 1
        faces.append([m, i, i2])
        faces.append([b1, b0, bc])
        faces.append([i, b0, b1, i2])
    return new_mesh_obj(name, verts, faces, material, collection)


def bevel(obj, width=0.02, segments=2, angle=0.55):
    mod = obj.modifiers.new("Bevel", 'BEVEL')
    mod.width = width
    mod.segments = segments
    mod.limit_method = 'ANGLE'
    mod.angle_limit = angle
    bpy.context.view_layer.objects.active = obj
    for o in bpy.context.selected_objects:
        o.select_set(False)
    obj.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)
    return obj


def set_weight(obj, bones):
    """Assign weights. bones: str -> rigid 1.0; or callable(world_co)->dict{bone:weight}; or dict."""
    if isinstance(bones, str):
        vg = obj.vertex_groups.get(bones) or obj.vertex_groups.new(name=bones)
        vg.add(list(range(len(obj.data.vertices))), 1.0, 'REPLACE')
    elif isinstance(bones, dict):
        for b, w in bones.items():
            vg = obj.vertex_groups.get(b) or obj.vertex_groups.new(name=b)
            if callable(w):
                for v in obj.data.vertices:
                    val = w(v.co)
                    if val > 1e-5:
                        vg.add([v.index], val, 'REPLACE')
            else:
                vg.add(list(range(len(obj.data.vertices))), w, 'REPLACE')
    elif callable(bones):
        # create groups lazily
        groups = {}
        for v in obj.data.vertices:
            wd = bones(v.co)
            # normalize
            s = sum(wd.values())
            if s <= 1e-9:
                continue
            for b, w in wd.items():
                if w <= 1e-6:
                    continue
                vg = groups.get(b)
                if vg is None:
                    vg = obj.vertex_groups.get(b) or obj.vertex_groups.new(name=b)
                    groups[b] = vg
                vg.add([v.index], w / s, 'REPLACE')
    else:
        raise ValueError("bad weight spec")
    return obj


def weight_blend_along(bone_a, bone_b, t_start, t_end, axis_fn):
    """Returns callable for smooth two-bone blend from bone_a (before t_start) to bone_b (after t_end).
    axis_fn(co)->t scalar."""
    def fn(co):
        t = axis_fn(co)
        w = smoothstep(t_start, t_end, t)
        return {bone_a: 1.0 - w, bone_b: w}
    return fn
