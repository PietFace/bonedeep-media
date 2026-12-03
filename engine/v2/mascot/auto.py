"""Shared helpers for the December duo batch."""
import math, cairo
from duokit import *


def bars(ctx, t, data, title, source, a, x0=150, base=880, scale=34, w=200, gap=290):
    """data: [(label, value, col, t_start)] drawn in device coords inside the monitor; a = alpha"""
    if a <= 0: return
    A.txt(ctx, title, W / 2, 360, 50, WHITE, a)
    for i, (lab, v, col, t0) in enumerate(data):
        k = eo(p(t, t0, t0 + 0.8))
        if k <= 0: continue
        x = x0 + i * gap; h = v * scale * k
        g = cairo.LinearGradient(0, base - h, 0, base)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], 0.95 * a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0.35 * a)
        rrect(ctx, x, base - h, w, h + 1, 14); ctx.set_source(g); ctx.fill()
        A.txt(ctx, f"{v * k:.1f}%" if isinstance(v, float) else f"{int(v * k)}", x + w / 2, base - h - 30, 60, col, a * k)
        A.txt(ctx, lab, x + w / 2, base + 50, 32, WHITE, a * k)
    if source: A.txt(ctx, source, W / 2, base + 100, 26, GREY, 0.85 * a, bold=False, shadow=False)


def run_legs(t, amt=1.0, f=2.6):
    if amt <= 0: return None
    ph = math.sin(t * 2 * math.pi * f)
    return {-45: (0, -70 * max(0, ph) * amt, 0, -120 * max(0, ph) * amt, 0),
            45: (0, -70 * max(0, -ph) * amt, 0, -120 * max(0, -ph) * amt, 0)}


def std_mix(D, seed, sections, sfx):
    import duomix
    duomix.mix(D, seed, sections, sfx)


BONE = (0.97, 0.94, 0.86)

def hand_bones():
    b = []
    for r, y in ((0, 0), (1, -38)):           # 8 carpals
        for i in range(4):
            b.append(("o", -54 + i * 36, y, 17))
    fx = [-120, -50, 0, 50, 100]; ang = [-0.75, -0.18, 0, 0.16, 0.34]
    lens = [(70, 55, 40), (95, 60, 40, 30), (100, 66, 44, 30), (95, 62, 40, 28), (80, 48, 32, 24)]
    for f in range(5):                        # metacarpals + phalanges (thumb: 1 + 2)
        x, y = (fx[f] * 0.55, -60) if f else (-70, -30)
        a = ang[f]
        segs = lens[f] if f else lens[0]
        for j, L in enumerate(segs):
            x1, y1 = x + L * math.sin(a), y - L * math.cos(a)
            b.append(("l", x, y, x1, y1, 22 - 3 * j)); x, y = x1 + 8 * math.sin(a), y1 - 8 * math.cos(a)
    return b      # 8 + 3 + 4*4 = 27


def foot_bones():
    b = [("o", 0, 120, 44), ("o", 0, 60, 30), ("o", -26, 18, 18), ("o", 34, 22, 20),   # calcaneus, talus, navicular, cuboid
         ("o", -46, -18, 13), ("o", -18, -22, 13), ("o", 10, -20, 13)]               # 3 cuneiforms = 7 tarsals
    xs = [-48, -20, 6, 30, 52]
    lens = [(80, 40, 34), (78, 30, 22, 18), (74, 28, 20, 16), (68, 26, 18, 14), (60, 22, 16, 12)]
    for f in range(5):
        x, y = xs[f], -36; a = -0.12 + 0.07 * f
        for j, L in enumerate(lens[f]):
            x1, y1 = x + L * math.sin(a), y - L * math.cos(a)
            b.append(("l", x, y, x1, y1, (26 if f == 0 else 18) - 3 * j)); x, y = x1 + 6 * math.sin(a), y1 - 6 * math.cos(a)
    return b      # 7 + 3 + 4*4 = 26




def draw_bones(ctx, bones, n, col=BONE):
    for k, bn in enumerate(bones[:n]):
        if bn[0] == "o":
            _, x, y, r = bn; ctx.arc(x, y, r, 0, 2 * math.pi)
            A.rgba(ctx, col); ctx.fill_preserve(); A.rgba(ctx, INK); ctx.set_line_width(4); ctx.stroke()
        else:
            _, x0, y0, x1, y1, w = bn
            for lw, cc in ((w + 8, INK), (w, col)):
                ctx.move_to(x0, y0); ctx.line_to(x1, y1); A.rgba(ctx, cc); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


