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
