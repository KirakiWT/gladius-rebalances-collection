"""Pure-python shared design data for the Slaanesh Subjugator build and its paint atlas."""
import math

TAU = 2.0 * math.pi


def smoothstep(a, b, x):
    if a == b:
        return 0.0 if x < a else 1.0
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3.0 - 2.0 * t)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def piecewise(xs, ys, x):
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
        elif d[i - 1] * d[i] <= 0:
            m[i] = 0.0
        else:
            w1 = 2 * (xs[i + 1] - xs[i]) + (xs[i] - xs[i - 1])
            w2 = (xs[i + 1] - xs[i]) + 2 * (xs[i] - xs[i - 1])
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    for i in range(n - 1):
        if xs[i] <= x <= xs[i + 1]:
            h = xs[i + 1] - xs[i]
            t = (x - xs[i]) / h
            t2, t3 = t * t, t * t * t
            return ((2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h * m[i]
                    + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * h * m[i + 1])
    return ys[-1]


# ---------------------------------------------------------------- torso carapace (hunched dome, open bottom rim)
# local frame: along body axis A (up + forward), EX forward-down, EY left
TORSO_R0 = (-0.25, 0.0, 5.92)
TORSO_AXIS = (0.40, 0.0, 0.9165)
TORSO_EX = (0.9165, 0.0, -0.40)
TORSO_LEN = 2.35
# s (0 rim .. 1 crown), shift along EX, rx (depth), ry (width)
TORSO_RINGS = [
    (0.00, 0.00, 0.91, 1.34), (0.08, -0.01, 1.00, 1.45), (0.22, -0.015, 1.07, 1.53),
    (0.38, -0.010, 1.10, 1.56), (0.54, 0.00, 1.05, 1.50), (0.68, 0.015, 0.94, 1.35),
    (0.80, 0.020, 0.76, 1.14), (0.90, 0.020, 0.53, 0.83), (0.97, 0.010, 0.26, 0.45),
    (1.00, 0.0, 0.04, 0.06),
]
TORSO_POWER = 2.15
TORSO_THICK = 0.090


def torso_params(s):
    ss = [r[0] for r in TORSO_RINGS]
    s = clamp(s)
    return (piecewise(ss, [r[1] for r in TORSO_RINGS], s),
            piecewise(ss, [r[2] for r in TORSO_RINGS], s),
            piecewise(ss, [r[3] for r in TORSO_RINGS], s))


# ---------------------------------------------------------------- tail (diagonal back then curling up/forward over the back)
TAIL_Q = [
    (-0.55, 0.0, 7.20), (-0.95, 0.0, 7.60), (-1.40, 0.0, 8.05), (-1.85, 0.0, 8.55),
    (-2.20, 0.0, 9.10), (-2.40, 0.0, 9.72), (-2.35, 0.0, 10.34),
]
TAIL_AMAX = 2.12
TAIL_SEG_U = [0.0, 0.055, 0.12, 0.21, 0.32, 0.45, 0.58, 0.70, 0.80, 0.88, 0.93, 0.965, 1.0]
TAIL_SEG_SCALE = [0.76, 0.90, 0.98, 1.00, 1.02, 1.04, 1.06, 1.085, 1.105, 1.12, 1.115, 1.035, 0.88]
TAIL_SLANT1 = 0.060
TAIL_SLANT2 = 0.022
TAIL_RIM_U = 0.925
TAIL_OVERLAP0 = -0.010
TAIL_OVERLAP1 = 0.007


def tail_radius(t):
    return piecewise([0.0, 0.2, 0.5, 0.8, 1.0], [0.74, 0.69, 0.63, 0.57, 0.50], clamp(t))


def tail_slant(u, a):
    return TAIL_SLANT1 * u * u * math.cos(a) + TAIL_SLANT2 * u * u * math.cos(2.0 * a)


def tail_gt(i, u, a):
    t0, t1 = i / 6.0, (i + 1) / 6.0
    ov0 = TAIL_OVERLAP0 if i > 0 else 0.0
    ov1 = TAIL_OVERLAP1 if i < 5 else 0.0
    return clamp(t0 + ((ov0 + (1.0 + ov1 - ov0) * u) + tail_slant(u, a)) * (t1 - t0))


def tail_rim_gt(i, a):
    return tail_gt(i, TAIL_RIM_U, a)


# ---------------------------------------------------------------- tail club hood (scorpion hood curling forward overhead)
CLUB_CTRL = [
    (-2.35, 0.0, 10.34), (-2.28, 0.0, 10.64), (-2.04, 0.0, 10.86), (-1.66, 0.0, 10.96),
    (-1.26, 0.0, 10.92), (-0.92, 0.0, 10.76), (-0.72, 0.0, 10.50), (-0.68, 0.0, 10.24),
]
CLUB_T = [0.0, 0.10, 0.24, 0.40, 0.56, 0.72, 0.86, 0.95, 1.0]
CLUB_R = [0.40, 0.56, 0.70, 0.79, 0.82, 0.78, 0.66, 0.46, 0.07]
CLUB_AMAX = 2.02
CLUB_THICK = 0.080


def club_radius(u):
    return piecewise(CLUB_T, CLUB_R, clamp(u))


# ---------------------------------------------------------------- legs
THIGH_ST = [
    (3.82, 0.15, 1.50, 0.04, 0.04), (3.94, 0.14, 1.52, 0.26, 0.21),
    (4.24, 0.08, 1.54, 0.52, 0.39), (4.64, 0.00, 1.52, 0.66, 0.49),
    (5.04, -0.05, 1.45, 0.68, 0.51), (5.40, -0.07, 1.35, 0.62, 0.48),
    (5.68, -0.09, 1.27, 0.52, 0.40), (5.82, -0.10, 1.22, 0.41, 0.33),
]
THIGH_ZMIN, THIGH_ZMAX = 3.82, 5.82
THIGH_AMIN, THIGH_AMAX = -1.70, 2.20
THIGH_THICK = 0.060

SHIN_ST = [
    (1.19, 0.04, 1.46, 0.62, 0.53), (1.25, 0.05, 1.46, 0.67, 0.56),
    (1.48, 0.09, 1.47, 0.69, 0.57), (1.85, 0.14, 1.48, 0.66, 0.54),
    (2.25, 0.17, 1.47, 0.58, 0.47), (2.65, 0.16, 1.46, 0.49, 0.40),
    (3.02, 0.14, 1.45, 0.39, 0.32), (3.30, 0.12, 1.44, 0.25, 0.21),
    (3.42, 0.12, 1.45, 0.05, 0.05),
]
SHIN_ZMIN, SHIN_ZMAX = 1.20, 3.42
SHIN_AMAX = 2.08
SHIN_THICK = 0.060


# ---------------------------------------------------------------- paint atlas tiles (pixels, top-left origin)
ATLAS_SIZE = 2048
TILE = {
    'carapace': (0, 0, 1024, 1024),
    'tail': (1024, 0, 2048, 768),
    'club': (1024, 768, 1536, 1280),
    'thigh_L': (0, 1024, 512, 1536),
    'thigh_R': (512, 1024, 1024, 1536),
    'shin_L': (0, 1536, 512, 2048),
    'shin_R': (512, 1536, 1024, 2048),
    'gear': (1024, 1280, 1536, 1792),
    'bracer': (1536, 1536, 2048, 1792),
    'cannon': (1536, 1792, 2048, 2048),
    'shoulder_rosace': (1536, 1280, 2048, 1536),
}


def tile_uv(name, u, v, size=ATLAS_SIZE):
    """Map tile-local (u from left, v from top) to Blender UV (origin bottom-left)."""
    x0, y0, x1, y1 = TILE[name]
    px = x0 + clamp(u) * (x1 - x0)
    py = y0 + clamp(v) * (y1 - y0)
    return (px / size, 1.0 - py / size)
