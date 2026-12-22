"""Drawing library for the January batch: anatomical cartoons, origin-centred."""
import sys, math, random
for q in ("/home/claude/v2", "/home/claude/short", "/home/claude/v2/mascot"): sys.path.insert(0, q)
from auto import *
from draw import ell
SK = (0.96, 0.78, 0.63); SKD = (0.86, 0.64, 0.50); MUS = (0.86, 0.27, 0.27); MUSD = (0.62, 0.12, 0.15)
NERV = (1.0, 0.84, 0.25); BL = (0.35, 0.55, 0.95); TEND = (0.96, 0.94, 0.88); PINK = (0.95, 0.66, 0.68); ORG = (1.0, 0.6, 0.2)
TXT = A.txt


def smooth(c, pts, closed=False):
    n = len(pts)
    g = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    c.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1])
    if closed: c.close_path()


def fo(c, col, lw=7, a=1.0, ink=INK):
    A.rgba(c, col, a); c.fill_preserve(); A.rgba(c, ink, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def tube(c, pts, w, col, a=1.0, o=12, ink=INK):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if o:
        smooth(c, pts); A.rgba(c, ink, a); c.set_line_width(w + o); c.stroke()
    smooth(c, pts); A.rgba(c, col, a); c.set_line_width(w); c.stroke()


def union(c, parts, col, o=12, a=1.0, ink=INK):
    """parts: (pts, width); one outline around the union"""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for e, cc in ((o, ink), (0, col)):
        for pts, w in parts:
            if len(pts) == 1: c.arc(pts[0][0], pts[0][1], (w + e) / 2, 0, 6.2832); A.rgba(c, cc, a); c.fill()
            else: smooth(c, pts); A.rgba(c, cc, a); c.set_line_width(w + e); c.stroke()


def along(pts, u):
    ls = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; d = max(0, min(1, u)) * sum(ls)
    for (a, b), l in zip(zip(pts, pts[1:]), ls):
        if d <= l: k = d / max(l, 1e-6); return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        d -= l
    return pts[-1]


def pulses(c, pts, t, n=3, sp=0.8, col=NERV, r=34, a=1.0, u0=0.0, u1=1.0):
    for i in range(n):
        u = u0 + (u1 - u0) * ((t * sp + i / n) % 1.0); x, y = along(pts, u)
        C.glow_blob(c, x, y, r, col, 1.6 * a); c.arc(x, y, r * 0.26, 0, 6.2832); A.rgba(c, WHITE, a); c.fill()


def fade(c, a, fn):
    if a <= 0.003: return
    if a >= 0.997: c.save(); fn(); c.restore(); return
    c.push_group(); c.save(); fn(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)


def at(c, x, y, s, fn, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); fn(); c.restore()


def tick(c, x, y, s, col, a=1.0):
    c.move_to(x - s, y); c.line_to(x - s * 0.3, y + s * 0.7); c.line_to(x + s, y - s * 0.8); A.rgba(c, col, a); c.set_line_width(s * 0.42)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def cross(c, x, y, s, col, a=1.0):
    c.move_to(x - s, y - s); c.line_to(x + s, y + s); c.move_to(x + s, y - s); c.line_to(x - s, y + s)
    A.rgba(c, col, a); c.set_line_width(s * 0.42); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def arrow(c, x0, y0, x1, y1, col, w=12, a=1.0):
    g = math.atan2(y1 - y0, x1 - x0); h = w * 2.6
    c.move_to(x0, y0); c.line_to(x1 - math.cos(g) * h * .7, y1 - math.sin(g) * h * .7); A.rgba(c, col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(x1, y1); c.line_to(x1 - h * math.cos(g - .5), y1 - h * math.sin(g - .5)); c.line_to(x1 - h * math.cos(g + .5), y1 - h * math.sin(g + .5)); c.close_path(); c.fill()


def heart(c, b):
    s = 1 - 0.07 * b; c.scale(s, s)
    tube(c, [(-92, -40), (-98, -140), (-96, -235)], 42, BL)
    tube(c, [(0, -40), (-8, -150), (40, -225), (120, -205), (150, -110)], 52, (0.93, 0.25, 0.25))
    for x in (20, 62, 104): tube(c, [(x, -225), (x + 4, -275)], 18, (0.93, 0.25, 0.25), o=10)
    c.move_to(-135, -70); c.curve_to(-200, 40, -120, 175, 95, 232); c.curve_to(215, 150, 225, -20, 138, -88); c.curve_to(70, -135, -70, -135, -135, -70); c.close_path()
    g = cairo.RadialGradient(-10, -10, 20, 20, 40, 260); g.add_color_stop_rgb(0, 0.95, 0.36, 0.36); g.add_color_stop_rgb(1, 0.62, 0.08, 0.12)
    c.set_source(g); c.fill_preserve(); A.rgba(c, INK); c.set_line_width(10); c.stroke()
    tube(c, [(20, -60), (62, -130), (140, -150)], 46, BL)
    for q in ([(40, -60), (55, 40), (95, 130), (92, 200)], [(58, 45), (120, 70), (150, 120)], [(-105, -40), (-110, 50), (-40, 130)], [(-108, 30), (-50, 40), (-10, 90)]):
        smooth(c, q); A.rgba(c, (1, 0.75, 0.45), 0.9); c.set_line_width(7); c.stroke()


def beat(t, bpm=75):
    u = (t * bpm / 60) % 1.0
    return math.exp(-((u - .12) / .07) ** 2) + 0.5 * math.exp(-((u - .34) / .07) ** 2)


def bathtub(c, fill, a=1.0):
    c.move_to(-34, -14); c.curve_to(-32, 20, -22, 22, 0, 22); c.curve_to(22, 22, 32, 20, 34, -14); c.close_path()
    A.rgba(c, (0.25, 0.3, 0.4), a); c.fill_preserve()
    c.save(); c.clip(); c.rectangle(-40, 22 - 32 * fill, 80, 40); A.rgba(c, (0.9, 0.2, 0.22), a); c.fill(); c.restore()
    c.move_to(-34, -14); c.curve_to(-32, 20, -22, 22, 0, 22); c.curve_to(22, 22, 32, 20, 34, -14); c.close_path(); A.rgba(c, WHITE, a); c.set_line_width(4); c.stroke()


def brain(c, lit=None, base=PINK, t=0):
    """side view facing left; lit = list of (x,y,r,col,alpha) activity blobs clipped to the brain"""
    tube(c, [(60, 110), (70, 180), (60, 260)], 54, (0.90, 0.72, 0.66))
    ell(c, 150, 125, 105, 68); fo(c, (0.85, 0.52, 0.56), 9)
    for i in range(4):
        smooth(c, [(65, 95 + i * 20), (150, 105 + i * 22), (240, 95 + i * 20)]); A.rgba(c, (0.55, 0.25, 0.3), .8); c.set_line_width(4); c.stroke()
    P = [(-270, 60), (-300, -40), (-250, -150), (-140, -215), (0, -235), (140, -210), (245, -130), (275, -20), (235, 65), (140, 85), (40, 80), (-40, 130), (-150, 135), (-190, 85)]
    smooth(c, P, True); A.rgba(c, base); c.fill_preserve(); c.save(); c.clip()
    for x, y, r, col, al in (lit or []):
        g = cairo.RadialGradient(x, y, r * .15, x, y, r); g.add_color_stop_rgba(0, *col, .95 * al); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x, y, r, 0, 6.2832); c.fill()
    G = [[(-255, 20), (-210, -30), (-235, -80), (-180, -120)], [(-170, 60), (-150, 0), (-180, -60), (-120, -100), (-130, -170)], [(-90, 40), (-100, -30), (-50, -80), (-70, -150), (-30, -215)],
         [(-20, 30), (10, -40), (-10, -100), (40, -150), (30, -215)], [(60, 40), (70, -20), (50, -80), (110, -120), (100, -195)], [(130, 50), (150, 0), (125, -60), (180, -100), (175, -160)],
         [(215, 40), (200, -10), (240, -60)], [(-200, 85), (-110, 55), (-20, 70), (70, 45)], [(-130, 100), (-70, 85), (-20, 95)]]
    for q in G: smooth(c, q); A.rgba(c, (0.62, 0.30, 0.36), .85); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore(); smooth(c, P, True); A.rgba(c, INK); c.set_line_width(11); c.stroke()


KN = [(-62, -118), (-22, -136), (20, -130), (58, -108)]          # knuckles index..pinky (palm view, right-side pinky)
TP = [(-86, -262), (-28, -292), (28, -276), (84, -218)]


def hand(c, curl=(0, 0, 0, 0), thumb=None, pinky=None, o=12, arm=420, col=SK, creases=True):
    """palm view pointing up, wrist at (0,60), forearm downwards"""
    parts = [([(0, 60), (0, 60 + arm)], 118), ([(0, 30), (0, 130)], 112), ([(-34, 10), (-36, -90)], 78), ([(0, 10), (0, -100)], 84), ([(34, 10), (36, -84)], 78)]
    union(c, parts, col, o)
    th = thumb or [(-50, 0), (-108, -60), (-140, -128)]
    P2 = []
    for i, (k, q) in enumerate(zip(KN, TP)):
        if i == 3 and pinky: P2.append((pinky, 38)); continue
        u = curl[i]; m = (k[0] + (q[0] - k[0]) * .5, k[1] + (q[1] - k[1]) * (.5 - .1 * u)); e = (k[0] + (q[0] - k[0]) * (1 - .55 * u), k[1] + (q[1] - k[1]) * (1 - .92 * u))
        P2.append(([k, m, e], [46, 48, 46, 38][i]))
    union(c, P2, col, o)
    union(c, [(th, 50)], col, o)
    for x in (-34, 0, 34): c.arc(x, -30, 60, 0, 6.2832); A.rgba(c, col); c.fill()     # hide inner outlines on the palm
    union(c, [([(-40, 6), (-62, -30)], 46)], col, 0)
    if creases:
        for q in ([(-62, -40), (-20, -62), (40, -66)], [(-40, -80), (0, -92), (56, -78)], [(-48, -50), (-30, -10), (-26, 36)]):
            smooth(c, q); A.rgba(c, SKD, .8); c.set_line_width(4); c.stroke()
    return P2, th


def leg(c, hip, knee, ank, toe, w=(120, 92, 60), col=SK):
    mid = ((knee[0] * .6 + ank[0] * .4), (knee[1] * .6 + ank[1] * .4))
    union(c, [([hip, knee], w[0]), ([knee, mid], w[1]), ([knee, ank], w[2] + 6), ([ank, toe], w[2] - 6)], col)


def femur(c):
    union(c, [([(0, -170), (4, 0), (0, 185)], 46), ([(0, -165), (-52, -218)], 40), ([(-66, -232)], 78), ([(16, -200)], 58), ([(-26, 212)], 66), ([(28, 212)], 66)], (0.96, 0.92, 0.82))
    smooth(c, [(-12, -140), (-8, 0), (-12, 160)]); A.rgba(c, WHITE, .7); c.set_line_width(8); c.stroke()


def sidehead(c, mouth=0, eye=1, hair=(0.55, 0.33, 0.16)):
    """profile facing left, neck base about (40,150)"""
    P = [(-118, -20), (-150, 22), (-118, 40), (-112, 78), (-70, 112), (20, 100), (92, 60), (122, -30), (90, -120), (0, -160), (-85, -125)]
    smooth(c, P, True); fo(c, SK, 10)
    smooth(c, [(-92, -92), (-40, -88), (20, -60), (40, 10), (80, 40), (125, -20), (118, -120), (20, -178), (-70, -155)], True); fo(c, hair, 9)
    ell(c, 28, 5, 20, 28); fo(c, SK, 6)
    ell(c, -84, -28, 13, 18 if eye else 3); A.rgba(c, INK); c.fill()
    c.move_to(-112, 62); c.line_to(-84, 66); A.rgba(c, INK); c.set_line_width(6); c.stroke()


def person_dot(c, x, y, s, col, a=1.0):
    c.arc(x, y - 20 * s, 11 * s, 0, 6.2832); A.rgba(c, col, a); c.fill(); rrect(c, x - 14 * s, y - 5 * s, 28 * s, 36 * s, 12 * s); c.fill()


def racecar(c, t):
    for x in (-95, 90):
        c.arc(x, 18, 30, 0, 6.2832); A.rgba(c, (0.1, 0.1, 0.12)); c.fill_preserve(); A.rgba(c, GREY); c.set_line_width(5); c.stroke()
        for k in range(3):
            g = t * 25 + k * 2.09; c.move_to(x, 18); c.line_to(x + 20 * math.cos(g), 18 + 20 * math.sin(g)); c.stroke()
    smooth(c, [(-150, 10), (-120, -22), (-60, -30), (-30, -58), (10, -40), (90, -18), (170, 8), (150, 26), (-140, 28)], True); fo(c, (0.2, 0.55, 0.95), 6)
    c.arc(-18, -48, 17, 0, 6.2832); fo(c, YEL, 5)
    rrect(c, -170, -62, 46, 12, 4); fo(c, (0.2, 0.55, 0.95), 4); c.rectangle(-150, -52, 8, 34); A.rgba(c, INK); c.fill()
