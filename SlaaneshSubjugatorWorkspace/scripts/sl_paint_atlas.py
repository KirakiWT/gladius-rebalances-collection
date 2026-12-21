"""Generate textures/paint_atlas.png (RGBA) for painted markings on the Subjugator.
All markings are stored as painted texture data, never as decorative geometry.
Run with system python:  python -X utf8 sl_paint_atlas.py
"""
import os
import math
import numpy as np
from PIL import Image, ImageDraw
from sl_design import *

HERE = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(HERE)
OUT = os.path.join(WORKSPACE, "textures", "paint_atlas.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

PINK_LO = np.array([150, 32, 104], dtype=np.float32)
PINK = np.array([232, 74, 158], dtype=np.float32)
PINK_HI = np.array([255, 140, 206], dtype=np.float32)
PINK_PALE = np.array([255, 186, 226], dtype=np.float32)
PLUM = np.array([58, 18, 66], dtype=np.float32)
PLUM_DARK = np.array([30, 10, 44], dtype=np.float32)


def to_u8(a):
    return np.clip(a + 0.5, 0, 255).astype(np.uint8)


def mask_from_draw(w2, h2, draw_fn, out_w, out_h):
    img = Image.new("L", (w2, h2), 0)
    dr = ImageDraw.Draw(img)
    draw_fn(dr)
    if (w2, h2) != (out_w, out_h):
        img = img.resize((out_w, out_h), Image.LANCZOS)
    return np.asarray(img, dtype=np.float32) / 255.0


def smoothstep_np(a, b, x):
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def smooth_noise(w, h, grid, seed, mode=Image.BICUBIC):
    rs = np.random.RandomState(seed)
    arr = (rs.rand(grid, grid) * 255).astype(np.uint8)
    img = Image.fromarray(arr, 'L').resize((w, h), mode)
    return np.asarray(img, dtype=np.float32) / 255.0


def compose(rgb, alpha, color, m):
    """Alpha-composite a solid color through mask m over (rgb, alpha)."""
    m = np.clip(m, 0.0, 1.0).astype(np.float32)
    c = np.asarray(color, dtype=np.float32)
    if c.ndim == 1:
        c = c[None, None, :]
    oa = m + alpha * (1.0 - m)
    safe = np.maximum(oa, 1e-5)
    orgb = (c * m[..., None] + rgb * (alpha * (1.0 - m))[..., None]) / safe[..., None]
    return orgb, oa


def ribbon_pixels(points, halfwidths):
    n = len(points)
    left, right = [], []
    for i, (p, w) in enumerate(zip(points, halfwidths)):
        if i == 0:
            tx, ty = points[1][0] - p[0], points[1][1] - p[1]
        elif i == n - 1:
            tx, ty = p[0] - points[-2][0], p[1] - points[-2][1]
        else:
            tx, ty = points[i + 1][0] - points[i - 1][0], points[i + 1][1] - points[i - 1][1]
        ln = math.hypot(tx, ty) or 1.0
        nx, ny = -ty / ln, tx / ln
        left.append((p[0] + nx * w, p[1] + ny * w))
        right.append((p[0] - nx * w, p[1] - ny * w))
    return left + right[::-1]


def draw_ribbon(dr, points, halfwidths, fill=255):
    if len(points) < 2:
        return
    dr.polygon(ribbon_pixels(points, halfwidths), fill=fill)
    for p, w in zip(points, halfwidths):
        dr.ellipse([p[0] - w, p[1] - w, p[0] + w, p[1] + w], fill=fill)


# ============================================================================ carapace
def tile_carapace():
    """Upright torso shell tile: u=(theta+pi)/2pi (front centre u=0.5), v=top(0)..bottom rim(1)."""
    W = H = 1024
    S = 2
    W2, H2 = W * S, H * S
    u = (np.arange(W2, dtype=np.float32) + 0.5) / W2
    v = (np.arange(H2, dtype=np.float32) + 0.5) / H2
    U, V = np.meshgrid(u, v)
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)
    alpha = np.zeros((H2, W2), dtype=np.float32)

    # lower rim binding, wavy painted border
    v_edge = 0.918 + 0.008 * np.sin(U * TAU * 9.0 + 0.4) + 0.004 * np.sin(U * TAU * 23.0)
    rim = smoothstep_np(v_edge - 0.009, v_edge + 0.009, V)
    rim_inner = smoothstep_np(v_edge + 0.015, v_edge + 0.045, V)
    top_shadow = (1.0 - smoothstep_np(0.03, 0.11, V)) * 0.25
    rgb, alpha = compose(rgb, alpha, PLUM, top_shadow)
    rgb, alpha = compose(rgb, alpha, PINK_LO, rim * 0.96)
    rgb, alpha = compose(rgb, alpha, PINK, rim * (1.0 - rim_inner * 0.55) * 0.95)
    edge_hi = smoothstep_np(v_edge + 0.012, v_edge + 0.020, V) * (1 - smoothstep_np(v_edge + 0.028, v_edge + 0.038, V))
    rgb, alpha = compose(rgb, alpha, PINK_HI, edge_hi * 0.55)

    def PX(uu, vv):
        return (uu * W2, vv * H2)

    # painted rivets along rim
    n_riv = 25

    def draw_bolts(dr, r_px, fill=255):
        for k in range(n_riv):
            uu = (k + 0.5) / n_riv
            vv = 0.958 + 0.006 * math.sin(uu * TAU * 9.0 + 0.4)
            cx, cy = PX(uu, vv)
            dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)

    m_bolt_dark = mask_from_draw(W2, H2, lambda dr: draw_bolts(dr, 0.0105 * W2), W, H)
    m_bolt = mask_from_draw(W2, H2, lambda dr: draw_bolts(dr, 0.0062 * W2), W, H)

    # front markings: central spear flame + a broad flanking flame wrapping each eye
    spear = [(0.060, 0.003), (0.105, 0.012), (0.185, 0.021), (0.300, 0.027), (0.440, 0.029),
             (0.580, 0.027), (0.700, 0.022), (0.800, 0.017), (0.870, 0.009), (0.922, 0.0025)]
    flank = [(0.042, 0.130, 0.002), (0.062, 0.200, 0.008), (0.090, 0.300, 0.015),
             (0.120, 0.400, 0.019), (0.140, 0.510, 0.019), (0.145, 0.620, 0.016),
             (0.134, 0.730, 0.012), (0.108, 0.820, 0.008), (0.070, 0.890, 0.004), (0.045, 0.930, 0.001)]
    tongue = [(0.050, 0.330, 0.001), (0.072, 0.405, 0.008), (0.068, 0.485, 0.007), (0.050, 0.545, 0.001)]

    def sample_prof_uv(prof, n=46):
        pts = []
        m = len(prof) - 1
        for j in range(n):
            tt = j / (n - 1) * m
            i0 = min(m - 1, int(tt))
            k = tt - i0
            k = k * k * (3.0 - 2.0 * k)
            pts.append(tuple(prof[i0][c] + (prof[i0 + 1][c] - prof[i0][c]) * k for c in range(len(prof[0]))))
        return pts

    def draw_marks(dr, scale_w=1.0, fill=255):
        # central spear (v, half-width)
        pts, hw = [], []
        for vv, ww in sample_prof_uv(spear, 56):
            uu = 0.500 + 0.004 * math.sin(vv * 9.0 + 0.6) + 0.002 * math.sin(vv * 21.0)
            pts.append(PX(uu, vv))
            hw.append(max(0.0011, ww * scale_w) * W2)
        draw_ribbon(dr, pts, hw, fill=fill)
        for sd in (1, -1):
            for prof in (flank, tongue):
                pts, hw = [], []
                for ur, vv, ww in sample_prof_uv(prof, 44):
                    wob = 0.0025 * math.sin(vv * 12.0 + (0.3 if sd > 0 else 1.2))
                    pts.append(PX(0.500 + sd * (ur + wob), vv))
                    hw.append(max(0.0010, ww * scale_w) * W2)
                draw_ribbon(dr, pts, hw, fill=fill)

    m_marks_wide = mask_from_draw(W2, H2, lambda dr: draw_marks(dr, 1.7), W, H)
    m_marks = mask_from_draw(W2, H2, lambda dr: draw_marks(dr, 1.0), W, H)
    m_core = mask_from_draw(W2, H2, lambda dr: draw_marks(dr, 0.45), W, H)

    rgb_s = np.asarray(Image.fromarray(to_u8(rgb), 'RGB').resize((W, H), Image.LANCZOS), dtype=np.float32)
    alpha_s = np.asarray(Image.fromarray(to_u8(alpha * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    rgb, alpha = rgb_s.copy(), alpha_s.copy()
    rgb, alpha = compose(rgb, alpha, PLUM, m_bolt_dark * 0.55)
    rgb, alpha = compose(rgb, alpha, PINK_PALE * 0.92, m_bolt * 0.85)
    rgb, alpha = compose(rgb, alpha, PLUM, m_marks_wide * 0.42)
    rgb, alpha = compose(rgb, alpha, PINK, m_marks * 0.97)
    rgb, alpha = compose(rgb, alpha, PINK_LO, m_marks * (1 - m_core) * 0.30)
    rgb, alpha = compose(rgb, alpha, PINK_HI, m_core * 0.38)
    n = smooth_noise(W, H, 28, 11)
    rgb *= (0.92 + 0.16 * n)[..., None]
    return rgb, alpha


# ============================================================================ tail
def tile_tail():
    W, H = 1024, 768
    S = 2
    W2, H2 = W * S, H * S
    u = (np.arange(W2, dtype=np.float32) + 0.5) / W2
    v = (np.arange(H2, dtype=np.float32) + 0.5) / H2
    a = (v * 2.0 - 1.0) * TAIL_AMAX
    U, A = np.meshgrid(u, a)
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)
    alpha = np.zeros((H2, W2), dtype=np.float32)
    noise = smooth_noise(W2, H2, 40, 23)
    for i in range(6):
        t0, t1 = i / 6.0, (i + 1) / 6.0
        ov0 = TAIL_OVERLAP0 if i > 0 else 0.0
        ov1 = TAIL_OVERLAP1 if i < 5 else 0.0
        ucol = TAIL_RIM_U
        rim = np.clip(t0 + (ov0 + (1.0 + ov1 - ov0) * ucol + TAIL_SLANT1 * ucol * ucol * np.cos(A)
                            + TAIL_SLANT2 * ucol * ucol * np.cos(2.0 * A)) * (t1 - t0), 0.0, 1.0)
        dt = 0.030 + 0.004 * np.sin(A * 3.0 + i * 0.7)
        d = rim - U
        in_seg = smoothstep_np(-0.012, -0.004, U - t0) * (1.0 - smoothstep_np(rim - 0.005, rim + 0.005, U))
        band = in_seg * smoothstep_np(-0.003, 0.003, d) * (1.0 - smoothstep_np(dt - 0.003, dt + 0.003, d))
        side_w = 0.115 + 0.022 * np.sin(U * 70.0 + i)
        side = in_seg * smoothstep_np(TAIL_AMAX - side_w - 0.025, TAIL_AMAX - side_w, np.abs(A))
        # dark painted bevel just before the band
        bevel = in_seg * smoothstep_np(dt - 0.003, dt + 0.003, d) * (1.0 - smoothstep_np(dt + 0.008, dt + 0.018, d))
        # color gradient across band
        grad = np.clip(d / np.maximum(dt, 1e-4), 0.0, 1.0)
        light = 0.75 + 0.25 * grad
        rgb, alpha = compose(rgb, alpha, PINK_LO, bevel * 0.35)
        rgb, alpha = compose(rgb, alpha, PINK * 0.94, band * 0.97)
        # inner brighter stripe
        inner = band * smoothstep_np(dt * 0.35, dt * 0.55, d) * (1.0 - smoothstep_np(dt * 0.80, dt * 0.95, d))
        rgb, alpha = compose(rgb, alpha, PINK_HI, inner * 0.45)
        rgb, alpha = compose(rgb, alpha, PINK * 0.92, side * 0.92)
    # subtle variation
    rgb *= (0.90 + 0.18 * noise)[..., None]

    def dn(arr_rgb, arr_a):
        im = Image.fromarray(to_u8(arr_rgb), 'RGB').resize((W, H), Image.LANCZOS)
        a_im = Image.fromarray(to_u8(arr_a * 255.0), 'L').resize((W, H), Image.LANCZOS)
        return np.asarray(im, dtype=np.float32), np.asarray(a_im, dtype=np.float32) / 255.0
    return dn(rgb, alpha)


# ============================================================================ club
def tile_club():
    W = H = 512
    S = 2
    W2, H2 = W * S, H * S
    u = (np.arange(W2, dtype=np.float32) + 0.5) / W2
    v = (np.arange(H2, dtype=np.float32) + 0.5) / H2
    a = (v * 2.0 - 1.0) * CLUB_AMAX
    U, A = np.meshgrid(u, a)
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)
    alpha = np.zeros((H2, W2), dtype=np.float32)

    # base collar (u ~ 0.11)
    ulip = 0.110 + 0.020 * np.cos(3.0 * A) + 0.010 * np.cos(5.0 * A + 0.6)
    lip = np.exp(-((U - ulip) / 0.028) ** 2) * (U < 0.20)
    # scalloped front rim near u ~ 0.86
    urim = 0.865 + 0.026 * np.cos(3.0 * A) + 0.014 * np.cos(5.0 * A + 0.5)
    wrim = 0.034 + 0.008 * np.cos(2.0 * A)
    rim_d = U - urim
    rim = smoothstep_np(-0.008, 0.006, rim_d + wrim) * (1.0 - smoothstep_np(0.000, 0.010, rim_d)) * (U > 0.72)
    rim_hi = smoothstep_np(-0.012, -0.002, rim_d + wrim * 0.55) * (1.0 - smoothstep_np(-0.004, 0.002, rim_d + wrim * 0.55)) * (U > 0.74)
    # side edge bindings
    side = smoothstep_np(CLUB_AMAX - 0.095, CLUB_AMAX - 0.050, np.abs(A)) * smoothstep_np(0.09, 0.13, U) * (1.0 - smoothstep_np(0.84, 0.90, U))
    # crest stripe along the top centreline (A ~ 0)
    crest = np.exp(-(A / 0.105) ** 2) * smoothstep_np(0.125, 0.155, U) * (1.0 - smoothstep_np(0.79, 0.83, U))

    rgb, alpha = compose(rgb, alpha, PINK_LO, lip * 0.40)
    rgb, alpha = compose(rgb, alpha, PINK, lip * 0.94)
    rgb, alpha = compose(rgb, alpha, PINK_LO, rim * 0.35)
    rgb, alpha = compose(rgb, alpha, PINK, rim * 0.96)
    rgb, alpha = compose(rgb, alpha, PINK_HI, rim_hi * 0.50)
    rgb, alpha = compose(rgb, alpha, PINK, side * 0.92)
    rgb, alpha = compose(rgb, alpha, PINK, crest * 0.96)
    # crest highlight line + edge shadow
    crest_hi = np.exp(-(A / 0.032) ** 2) * smoothstep_np(0.15, 0.18, U) * (1.0 - smoothstep_np(0.76, 0.80, U))
    rgb, alpha = compose(rgb, alpha, PINK_HI, crest_hi * 0.38)

    # painted rivets along the crest and the front rim
    def PX(uu, aa):
        return (uu * W2, (aa / CLUB_AMAX * 0.5 + 0.5) * H2)

    def draw_rivets(dr, r_px, fill=255):
        for uu in np.linspace(0.18, 0.75, 6):
            cx, cy = PX(uu, 0.0)
            dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)
        for aa in np.linspace(-1.45, 1.45, 9):
            uu = 0.865 + 0.026 * math.cos(3.0 * aa) + 0.014 * math.cos(5.0 * aa + 0.5) - 0.105
            cx, cy = PX(uu, aa)
            dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)

    m_riv_d = mask_from_draw(W2, H2, lambda dr: draw_rivets(dr, 0.0105 * W2), W, H)
    m_riv = mask_from_draw(W2, H2, lambda dr: draw_rivets(dr, 0.0060 * W2), W, H)

    rgb_s = np.asarray(Image.fromarray(to_u8(rgb), 'RGB').resize((W, H), Image.LANCZOS), dtype=np.float32)
    alpha_s = np.asarray(Image.fromarray(to_u8(alpha * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    rgb, alpha = rgb_s.copy(), alpha_s.copy()
    rgb, alpha = compose(rgb, alpha, PLUM, m_riv_d * 0.55)
    rgb, alpha = compose(rgb, alpha, PINK_PALE * 0.92, m_riv * 0.85)
    n = smooth_noise(W, H, 22, 37)
    rgb *= (0.92 + 0.16 * n)[..., None]
    return rgb, alpha


# ============================================================================ thigh
def tile_thigh():
    """Thigh shell tile: u across arc (AMIN..AMAX), v top(zmax)..bottom(zmin)."""
    W = H = 512
    S = 2
    W2, H2 = W * S, H * S
    u = (np.arange(W2, dtype=np.float32) + 0.5) / W2
    v = (np.arange(H2, dtype=np.float32) + 0.5) / H2
    U, V = np.meshgrid(u, v)
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)
    alpha = np.zeros((H2, W2), dtype=np.float32)
    # arc edges + top/bottom painted borders
    edge_u = 0.060 + 0.007 * np.sin(V * 22.0)
    side = (1 - smoothstep_np(edge_u - 0.008, edge_u + 0.008, U)) + smoothstep_np(1 - edge_u - 0.008, 1 - edge_u + 0.008, U)
    edge_v = 0.060 + 0.007 * np.sin(U * 19.0)
    ends = (1 - smoothstep_np(edge_v - 0.008, edge_v + 0.008, V)) + smoothstep_np(0.925, 0.945, V)
    border = np.clip(side + ends, 0, 1)
    shade = smoothstep_np(0.62, 0.94, V)
    rgb, alpha = compose(rgb, alpha, PLUM, shade * 0.30)
    rgb, alpha = compose(rgb, alpha, PINK_LO, border * 0.45)
    rgb, alpha = compose(rgb, alpha, PINK, border * 0.93)

    # Slaanesh emblem conformal in (a, z) space
    a0 = 0.28
    z0 = 4.82
    R_M_PER_A = 0.61

    def PA(am, zm):
        return (((am - THIGH_AMIN) / (THIGH_AMAX - THIGH_AMIN)) * W2,
                ((THIGH_ZMAX - zm) / (THIGH_ZMAX - THIGH_ZMIN)) * H2)

    def emblem_path(a_c, r0, r1, curve, n=20):
        pts = []
        for j in range(n):
            t = j / (n - 1)
            r = r0 + (r1 - r0) * t
            ang = a_c + curve * (t ** 1.25)
            am = a0 + (r * math.cos(ang)) / R_M_PER_A
            zm = z0 + r * math.sin(ang)
            pts.append(PA(am, zm))
        return pts

    def pwidth(w_m):
        return w_m * 0.5 * (W2 / (THIGH_AMAX - THIGH_AMIN) / R_M_PER_A + H2 / (THIGH_ZMAX - THIGH_ZMIN))

    def emblem_pt(am, zm):
        return PA(am, zm)

    def stroke(dr, samples, widths_m, fill=255):
        # samples: list of (am, zm), widths_m: list of half-widths in metres
        pts = [emblem_pt(am, zm) for am, zm in samples]
        ws = [pwidth(w) for w in widths_m]
        draw_ribbon(dr, pts, ws, fill=fill)

    def arm_ctrl(a_c, r0, r1, curve, r_of_t):
        pts = []
        n = 24
        for j in range(n):
            tt = j / (n - 1)
            r = r0 + (r1 - r0) * tt
            ang = a_c + curve * (tt ** 1.22)
            pts.append((a0 + (r * math.cos(ang)) / R_M_PER_A, z0 + r * math.sin(ang)))
        return pts

    def draw_emblem(dr, scale=1.0, fill=255):
        # 4 long hooked thorn arms
        for k in range(4):
            a_c = TAU * k / 4 + math.pi / 4
            pts = arm_ctrl(a_c, 0.075, 0.565, 0.92, None)
            ws = []
            for j in range(len(pts)):
                tt = j / (len(pts) - 1)
                w = 0.092 * (math.sin(math.pi * tt) ** 0.55) * (0.78 + 0.30 * tt)
                ws.append(w * scale)
            stroke(dr, pts, ws, fill)
            # barbs branching from the arm
            for t0, sgn, blen in ((0.40, 1, 0.135), (0.62, -1, 0.115), (0.78, 1, 0.085)):
                r0_ = 0.075 + (0.565 - 0.075) * t0
                ang0 = a_c + 0.92 * (t0 ** 1.22)
                bp, bw = [], []
                for j in range(9):
                    tt = j / 8
                    rr = r0_ + blen * tt * 0.90
                    ang = ang0 + sgn * (0.70 * tt) + 0.12 * tt
                    bp.append((a0 + (rr * math.cos(ang)) / R_M_PER_A, z0 + rr * math.sin(ang)))
                    bw.append(max(0.004, 0.048 * (1 - tt) ** 0.8 * (1.0 if sgn > 0 else 0.85)) * scale)
                stroke(dr, bp, bw, fill)
        # 4 shorter counter-curved secondary thorns
        for k in range(4):
            a_c = TAU * k / 4
            pts = arm_ctrl(a_c, 0.080, 0.44, -0.62, None)
            ws = [0.068 * (math.sin(math.pi * j / (len(pts) - 1)) ** 0.60) * (0.80 + 0.24 * j / (len(pts) - 1)) * scale for j in range(len(pts))]
            stroke(dr, pts, ws, fill)
        # centre diamond/eye
        core = []
        for j in range(20):
            ang = TAU * j / 20
            rr = 0.085 * (0.62 + 0.38 * abs(math.cos(2 * ang)))
            core.append(PA(a0 + rr * math.cos(ang) / R_M_PER_A, z0 + rr * math.sin(ang)))
        dr.polygon(core, fill=fill)
        # broken outer crescent arcs
        for astart in (0.22, 2.32, 4.42):
            pts, ws = [], []
            for j in range(20):
                tt = j / 19
                ang = astart + 0.84 * tt
                pts.append(PA(a0 + 0.665 * math.cos(ang) / R_M_PER_A, z0 + 0.665 * math.sin(ang)))
                ws.append((0.012 + 0.032 * math.sin(math.pi * tt) ** 0.5) * scale * 0.5)
            stroke(dr, pts, ws, fill)

    def draw_bolts(dr, r_px, fill=255):
        # two columns of rivets along the side borders and one row at top/bottom
        for vv in np.linspace(0.13, 0.87, 7):
            for uu in (0.032, 0.968):
                cx, cy = uu * W2, vv * H2
                dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)
        for uu in np.linspace(0.14, 0.86, 6):
            for vv in (0.032, 0.948):
                cx, cy = uu * W2, vv * H2
                dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)

    m_wide = mask_from_draw(W2, H2, lambda dr: draw_emblem(dr, 1.72), W, H)
    m_sig = mask_from_draw(W2, H2, lambda dr: draw_emblem(dr, 1.0), W, H)
    m_core = mask_from_draw(W2, H2, lambda dr: draw_emblem(dr, 0.45), W, H)
    m_bolt_d = mask_from_draw(W2, H2, lambda dr: draw_bolts(dr, 0.010 * W2), W, H)
    m_bolt = mask_from_draw(W2, H2, lambda dr: draw_bolts(dr, 0.006 * W2), W, H)

    rgb_s = np.asarray(Image.fromarray(to_u8(rgb), 'RGB').resize((W, H), Image.LANCZOS), dtype=np.float32)
    alpha_s = np.asarray(Image.fromarray(to_u8(alpha * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    rgb, alpha = rgb_s.copy(), alpha_s.copy()
    rgb, alpha = compose(rgb, alpha, PLUM, m_bolt_d * 0.55)
    rgb, alpha = compose(rgb, alpha, PINK_PALE * 0.92, m_bolt * 0.85)
    rgb, alpha = compose(rgb, alpha, PLUM, m_wide * 0.55)
    rgb, alpha = compose(rgb, alpha, PINK, m_sig * 0.98)
    rgb, alpha = compose(rgb, alpha, PINK_HI, m_core * 0.55)
    n = smooth_noise(W, H, 22, 53)
    rgb *= (0.92 + 0.16 * n)[..., None]
    return rgb, alpha


# ============================================================================ shin
def tile_shin(variant=0):
    """Pink shin guard tile: u across arc, v top(zmax)..bottom(zmin). variant 1 gets black flame markings."""
    W = H = 512
    S = 2
    W2, H2 = W * S, H * S
    u = (np.arange(W2, dtype=np.float32) + 0.5) / W2
    v = (np.arange(H2, dtype=np.float32) + 0.5) / H2
    U, V = np.meshgrid(u, v)
    A = (U * 2.0 - 1.0) * SHIN_AMAX
    env_v = 0.52 + 0.48 * (np.sin(np.pi * np.clip(V, 0, 1)) ** 0.42)
    env_v = env_v * (1.0 - 0.15 * smoothstep_np(0.62, 1.0, V))
    env_a = 0.68 + 0.32 * (np.cos(np.clip(A / SHIN_AMAX, -1, 1) * math.pi * 0.5) ** 0.50)

    def gauss(a, c, s):
        return np.exp(-((a - c) / s) ** 2)

    ridges = 1.0 * gauss(A, 0.0, 0.13) + 0.62 * gauss(A, 0.62, 0.15) + 0.62 * gauss(A, -0.62, 0.15)
    valleys = 0.36 * gauss(A, 0.31, 0.10) + 0.36 * gauss(A, -0.31, 0.10) + 0.26 * gauss(A, 0.92, 0.12) + 0.26 * gauss(A, -0.92, 0.12)
    bright = np.clip(env_v * (env_a * 0.88 + 0.58 * ridges - valleys), 0.0, 1.25)
    n1 = smooth_noise(W2, H2, 14, 71)
    n2 = smooth_noise(W2, H2, 56, 72)
    n3 = smooth_noise(W2, H2, 120, 73)
    xs = np.arange(W2, dtype=np.float32) / W2
    streak = 0.5 + 0.5 * np.sin(xs[None, :] * 95.0 + n1 * 6.0 + np.sin(V * 8.0) * 1.5)
    bright += 0.10 * (streak - 0.5) + 0.10 * (n2 - 0.5) + 0.05 * (n3 - 0.5)

    c_deep = np.array([116, 24, 92], dtype=np.float32)
    c_mid = np.array([190, 42, 122], dtype=np.float32)
    c_pink = np.array([236, 72, 158], dtype=np.float32)
    c_hi = np.array([255, 144, 212], dtype=np.float32)
    t = np.clip(bright, 0.0, 1.35) / 1.35
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)
    segs = [(0.0, 0.30, c_deep, c_mid), (0.30, 0.62, c_mid, c_pink), (0.62, 0.88, c_pink, c_hi),
            (0.88, 1.0, c_hi, np.array([255, 194, 230], dtype=np.float32))]
    for a0, a1, c0, c1 in segs:
        m = (t >= a0) & (t <= a1)
        k = np.clip((t - a0) / max(1e-5, a1 - a0), 0, 1)[..., None]
        rgb = np.where(m[..., None], c0[None, None, :] * (1 - k) + c1[None, None, :] * k, rgb)

    # edge darkening
    edge = np.clip((1 - smoothstep_np(SHIN_AMAX - 0.14, SHIN_AMAX, np.abs(A))) * 0.80 + shade_edge(V), 0, 1)
    edge = np.asarray(Image.fromarray(to_u8(edge * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    rimline = (1 - smoothstep_np(0.0, 0.018, V)) * 0.35 + smoothstep_np(0.972, 0.998, V) * 0.45
    rimline = np.asarray(Image.fromarray(to_u8(rimline * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    rgb_s = np.asarray(Image.fromarray(to_u8(rgb), 'RGB').resize((W, H), Image.LANCZOS), dtype=np.float32)
    ed = np.array([94, 22, 80], dtype=np.float32)
    rgb_s = rgb_s * (1 - 0.34 * edge[..., None]) + ed[None, None, :] * (0.34 * edge[..., None])
    alpha = np.ones((H, W), dtype=np.float32)

    # painted panel seam runs
    def PX(uu, vv):
        return (uu * W2, vv * H2)

    def sample_prof(prof, n=40):
        pts = []
        m = len(prof) - 1
        for j in range(n):
            tt = j / (n - 1) * m
            i0 = min(m - 1, int(tt))
            k = tt - i0
            k = k * k * (3 - 2 * k)
            pts.append(tuple(prof[i0][c] + (prof[i0 + 1][c] - prof[i0][c]) * k for c in range(3)))
        return pts

    def draw_flames(dr, scale=1.0, fill=255):
        flames = [
            [(0.275, 0.945, 0.015), (0.255, 0.865, 0.068), (0.300, 0.775, 0.085), (0.342, 0.685, 0.060),
             (0.312, 0.600, 0.048), (0.352, 0.520, 0.036), (0.330, 0.435, 0.016), (0.360, 0.345, 0.003)],
            [(0.470, 0.950, 0.015), (0.488, 0.865, 0.072), (0.530, 0.782, 0.084), (0.500, 0.692, 0.058),
             (0.550, 0.605, 0.048), (0.512, 0.505, 0.036), (0.552, 0.415, 0.020), (0.515, 0.325, 0.003)],
            [(0.675, 0.935, 0.012), (0.700, 0.855, 0.060), (0.662, 0.772, 0.070), (0.700, 0.682, 0.052),
             (0.670, 0.595, 0.042), (0.718, 0.515, 0.030), (0.690, 0.435, 0.012), (0.720, 0.355, 0.003)],
            # side licks / sparks
            [(0.565, 0.890, 0.008), (0.585, 0.820, 0.038), (0.573, 0.745, 0.046), (0.598, 0.670, 0.022), (0.582, 0.600, 0.003)],
            [(0.395, 0.895, 0.008), (0.380, 0.830, 0.032), (0.395, 0.765, 0.038), (0.382, 0.700, 0.018), (0.396, 0.640, 0.003)],
        ]
        for prof in flames:
            pts, hw = [], []
            for uu, vv, ww in sample_prof(prof):
                pts.append(PX(uu, vv))
                hw.append(max(0.0015, ww * scale) * W2)
            draw_ribbon(dr, pts, hw, fill=fill)
        # small floating embers
        for uu, vv, rr in [(0.60, 0.57, 0.012), (0.38, 0.56, 0.011), (0.74, 0.64, 0.009), (0.16, 0.70, 0.010), (0.82, 0.72, 0.010)]:
            cx, cy = PX(uu, vv)
            dr.ellipse([cx - rr * W2 * scale, cy - rr * W2 * scale, cx + rr * W2 * scale, cy + rr * W2 * scale], fill=fill)

    if variant == 1:
        # black flame tongues rising from the lower rim
        base = smoothstep_np(0.875, 0.945, V) * smoothstep_np(0.10, 0.20, U) * (1 - smoothstep_np(0.80, 0.90, U))
        base = np.asarray(Image.fromarray(to_u8(base * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
        m_wide = mask_from_draw(W2, H2, lambda dr: draw_flames(dr, 1.45), W, H)
        m_flame = mask_from_draw(W2, H2, lambda dr: draw_flames(dr, 1.0), W, H)
        rgb_s, alpha = compose(rgb_s, alpha, np.array([62, 18, 56], dtype=np.float32), m_wide * 0.50)
        rgb_s, alpha = compose(rgb_s, alpha, np.array([24, 8, 26], dtype=np.float32), np.clip(m_flame * 1.05 + base * 0.92, 0, 1))
        # ember inner accent near flame edges
        m_core = mask_from_draw(W2, H2, lambda dr: draw_flames(dr, 0.38), W, H)
        rgb_s, alpha = compose(rgb_s, alpha, np.array([132, 24, 74], dtype=np.float32), m_core * 0.35)
    else:
        # quiet variant: subtle dark wine scroll lines, no bold flames
        def draw_seams(dr, scale=1.0, fill=255):
            for prof in [
                [(0.38, 0.46, 0.004), (0.42, 0.56, 0.020), (0.40, 0.66, 0.024), (0.45, 0.77, 0.018), (0.43, 0.88, 0.006)],
                [(0.60, 0.50, 0.004), (0.58, 0.61, 0.018), (0.62, 0.71, 0.022), (0.58, 0.82, 0.016), (0.61, 0.91, 0.005)],
            ]:
                pts, hw = [], []
                for uu, vv, ww in sample_prof(prof):
                    pts.append(PX(uu, vv))
                    hw.append(max(0.0015, ww * scale) * W2)
                draw_ribbon(dr, pts, hw, fill=fill)
        m_se = mask_from_draw(W2, H2, lambda dr: draw_seams(dr, 1.0), W, H)
        rgb_s, alpha = compose(rgb_s, alpha, np.array([86, 22, 74], dtype=np.float32), m_se * 0.42)
    rgb_s, alpha = compose(rgb_s, alpha, np.array([255, 148, 212], dtype=np.float32), rimline * 0.85)
    # rivets on the pink shell borders
    def draw_rivets(dr, r_px, fill=255):
        for vv in np.linspace(0.10, 0.90, 7):
            for uu in (0.030, 0.970):
                cx, cy = uu * W2, vv * H2
                dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)
        for uu in np.linspace(0.12, 0.88, 6):
            for vv in (0.032, 0.945):
                cx, cy = uu * W2, vv * H2
                dr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=fill)
    m_riv = mask_from_draw(W2, H2, lambda dr: draw_rivets(dr, 0.0060 * W2), W, H)
    m_riv_d = mask_from_draw(W2, H2, lambda dr: draw_rivets(dr, 0.0095 * W2), W, H)
    rgb_s, alpha = compose(rgb_s, alpha, np.array([72, 18, 62], dtype=np.float32), m_riv_d * 0.55)
    rgb_s, alpha = compose(rgb_s, alpha, np.array([255, 194, 230], dtype=np.float32), m_riv * 0.82)
    return rgb_s, alpha


def shade_edge(V):
    return (1 - smoothstep_np(0.0, 0.055, V)) * 0.55 + smoothstep_np(0.93, 1.0, V) * 0.65


# ============================================================================ gear sigil
def tile_gear():
    W = H = 512
    S = 2
    W2, H2 = W * S, H * S

    def PC(r_m, ang):
        # R_MAP = 0.66 m maps to half tile
        return (W2 * 0.5 + math.cos(ang) * r_m / 0.66 * W2 * 0.5,
                H2 * 0.5 - math.sin(ang) * r_m / 0.66 * H2 * 0.5)

    def wpx(w_m):
        return w_m / 0.66 * W2 * 0.5

    def draw_sigil(dr, scale=1.0, fill=255):
        # 8 curved petals
        for k in range(8):
            a0 = TAU * k / 8 + math.pi / 8
            pts, ws = [], []
            for j in range(20):
                tt = j / 19
                r = 0.12 + (0.445 - 0.12) * tt
                ang = a0 + 0.46 * (tt ** 1.25)
                pts.append(PC(r, ang))
                wm = 0.060 * math.sin(math.pi * tt) ** 0.55 * (0.72 + 0.38 * tt)
                ws.append(wpx(wm) * scale)
            draw_ribbon(dr, pts, ws, fill=fill)
        # broken outer ring arcs
        for a0, span in [(0.20, 0.72), (2.30, 0.72), (4.42, 0.72), (6.0, 0.42)]:
            pts, ws = [], []
            for j in range(24):
                tt = j / 23
                ang = a0 + span * tt
                pts.append(PC(0.555, ang))
                ws.append(wpx((0.014 + 0.026 * math.sin(math.pi * tt) ** 0.5) * 0.85) * scale)
            draw_ribbon(dr, pts, ws, fill=fill)
        # centre ring + inner 4 short radial ticks
        pts, ws = [], []
        for j in range(28):
            ang = TAU * j / 28
            pts.append(PC(0.095, ang))
            ws.append(wpx(0.020) * scale)
        draw_ribbon(dr, pts, ws, fill=fill)
        for k in range(4):
            ang = TAU * k / 4 + 0.2
            pts = [PC(0.16, ang), PC(0.205, ang + 0.12)]
            draw_ribbon(dr, pts, [wpx(0.017) * scale, wpx(0.010) * scale], fill=fill)

    m_wide = mask_from_draw(W2, H2, lambda dr: draw_sigil(dr, 1.65), W, H)
    m_sig = mask_from_draw(W2, H2, lambda dr: draw_sigil(dr, 1.0), W, H)
    rgb = np.zeros((H, W, 3), dtype=np.float32)
    alpha = np.zeros((H, W), dtype=np.float32)
    rgb, alpha = compose(rgb, alpha, PLUM_DARK, m_wide * 0.45)
    rgb, alpha = compose(rgb, alpha, PINK, m_sig * 0.97)
    m_core = mask_from_draw(W2, H2, lambda dr: draw_sigil(dr, 0.45), W, H)
    rgb, alpha = compose(rgb, alpha, PINK_HI, m_core * 0.55)
    n = smooth_noise(W, H, 20, 91)
    rgb *= (0.92 + 0.16 * n)[..., None]
    return rgb, alpha


# ============================================================================ bracer
def tile_bracer():
    W, H = 512, 256
    S = 2
    W2, H2 = W * S, H * S
    u = (np.arange(W2, dtype=np.float32) + 0.5) / W2
    v = (np.arange(H2, dtype=np.float32) + 0.5) / H2
    U, V = np.meshgrid(u, v)
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)
    alpha = np.zeros((H2, W2), dtype=np.float32)
    # distal rim band (near u=1), wavy edge
    rim_u = 0.895 + 0.018 * np.sin(V * 17.0 + 0.4)
    rim = smoothstep_np(rim_u - 0.010, rim_u + 0.010, U) * (1 - smoothstep_np(0.962, 0.986, U))
    rim_hi = smoothstep_np(rim_u + 0.028, rim_u + 0.042, U) * (1 - smoothstep_np(0.930, 0.956, U))
    # side edge rails along the arc borders
    side = (1 - smoothstep_np(0.036, 0.062, V)) + smoothstep_np(0.938, 0.964, V)
    side = side * smoothstep_np(0.025, 0.060, U) * (1 - smoothstep_np(0.930, 0.968, U))
    rgb, alpha = compose(rgb, alpha, PINK_LO, rim * 0.40)
    rgb, alpha = compose(rgb, alpha, PINK, rim * 0.95)
    rgb, alpha = compose(rgb, alpha, PINK, side * 0.93)
    rgb, alpha = compose(rgb, alpha, PINK_HI, rim_hi * 0.45)
    n = smooth_noise(W, H, 22, 111)
    rgb_s = np.asarray(Image.fromarray(to_u8(rgb), 'RGB').resize((W, H), Image.LANCZOS), dtype=np.float32)
    alpha_s = np.asarray(Image.fromarray(to_u8(alpha * 255.0), 'L').resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    rgb_s *= (0.92 + 0.16 * n)[..., None]
    return rgb_s, alpha_s


def paste_tile(atlas_rgb, atlas_a, name, rgb, alpha):
    x0, y0, x1, y1 = TILE[name]
    w, h = x1 - x0, y1 - y0
    if rgb.shape[1] != w or rgb.shape[0] != h:
        rgb = np.asarray(Image.fromarray(to_u8(rgb), 'RGB').resize((w, h), Image.LANCZOS), dtype=np.float32)
        alpha = np.asarray(Image.fromarray(to_u8(alpha * 255.0), 'L').resize((w, h), Image.LANCZOS), dtype=np.float32) / 255.0
    # atlas rows/cols
    atlas_rgb[y0:y1, x0:x1] = rgb
    atlas_a[y0:y1, x0:x1] = alpha


def main():
    S = ATLAS_SIZE
    atlas_rgb = np.zeros((S, S, 3), dtype=np.float32)
    atlas_a = np.zeros((S, S), dtype=np.float32)

    print("painting carapace ...")
    paste_tile(atlas_rgb, atlas_a, 'carapace', *tile_carapace())
    print("painting tail ...")
    paste_tile(atlas_rgb, atlas_a, 'tail', *tile_tail())
    print("painting club ...")
    paste_tile(atlas_rgb, atlas_a, 'club', *tile_club())
    print("painting thigh ...")
    th = tile_thigh()
    paste_tile(atlas_rgb, atlas_a, 'thigh_L', *th)
    paste_tile(atlas_rgb, atlas_a, 'thigh_R', *th)
    print("painting shin ...")
    paste_tile(atlas_rgb, atlas_a, 'shin_L', *tile_shin(1))
    paste_tile(atlas_rgb, atlas_a, 'shin_R', *tile_shin(0))
    print("painting gear ...")
    ge = tile_gear()
    paste_tile(atlas_rgb, atlas_a, 'gear', *ge)
    print("painting bracer ...")
    paste_tile(atlas_rgb, atlas_a, 'bracer', *tile_bracer())
    # flat pink enamel tile used for small painted trim collars (e.g. eye rims)
    x0, y0, x1, y1 = TILE['cannon']
    n = smooth_noise(x1 - x0, y1 - y0, 18, 131)
    prgb = np.zeros((y1 - y0, x1 - x0, 3), dtype=np.float32)
    prgb[:] = PINK
    prgb *= (0.90 + 0.18 * n)[..., None]
    atlas_rgb[y0:y1, x0:x1] = prgb
    atlas_a[y0:y1, x0:x1] = 1.0

    out = np.dstack([to_u8(atlas_rgb), to_u8(atlas_a * 255.0)])
    Image.fromarray(out, 'RGBA').save(OUT)
    # also save a quick contact sheet preview
    prev = Image.fromarray(to_u8(atlas_rgb), 'RGB').resize((1024, 1024), Image.LANCZOS)
    prev.save(os.path.join(WORKSPACE, "textures", "paint_atlas_preview_rgb.jpg"), quality=90)
    print("saved", OUT, out.shape)


if __name__ == "__main__":
    main()
