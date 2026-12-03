import sys, math, random
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
import knee_flex as L
duo.POSTER = False
D = "/home/claude/v2/run_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
PARTS = [(random.Random(i).uniform(-1, 1), random.Random(i + 50).uniform(0, 1), random.Random(i + 99).uniform(0, 6.28)) for i in range(26)]
F = 1.5


def stance(t):
    return max(0.0, math.sin(t * 2 * math.pi * F))


def content(ctx, t, cx, cy, sc):
    kn = 1 - p(t, T["phy4"][0], T["phy4"][0] + 0.4)
    if kn > 0:
        th = 15 + 35 * (0.5 + 0.5 * math.sin(t * 2 * math.pi * F + 1.2))
        ctx.save(); ctx.translate(cx - 10, cy + 40); ctx.scale(0.46, 0.46)
        ctx.push_group()
        L.knee_lateral(ctx, th)
        ang = (90 + th) * d2r
        cp = (L.R * math.cos(ang), L.R * math.sin(ang))
        ld = p(t, wt("phy2", "loads"), wt("phy2", "loads") + 0.4) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.4))
        if ld > 0: C.glow_blob(ctx, cp[0], cp[1], 200, YEL, ld * (0.4 + 0.6 * stance(t)))
        cg = p(t, wt("phy3", "cartilage"), wt("phy3", "cartilage") + 0.4)
        if cg > 0:
            for lw, al in ((40, 0.12), (22, 0.25), (8, 0.8)):
                L.femur_artic(ctx); A.rgba(ctx, CYAN, al * cg); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            sq = stance(t)
            for u, r0, ph0 in PARTS:
                a = ang + u * 0.55
                rr = L.R + 10 + (20 + 120 * sq) * r0 + 8 * math.sin(t * 3 + ph0)
                x, y = rr * math.cos(a), rr * math.sin(a)
                g = cairo.RadialGradient(x, y, 1, x, y, 16)
                g.add_color_stop_rgba(0, 0.8, 0.95, 1, 0.9 * cg); g.add_color_stop_rgba(1, 0.3, 0.8, 1, 0)
                ctx.set_source(g); ctx.arc(x, y, 16, 0, 2 * math.pi); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(kn)
        ctx.restore()
        if ld > 0: A.txt(ctx, "SEVERAL x BODY WEIGHT", cx, 360, 54, YEL, ld)
    ba = p(t, T["phy4"][0] + 0.2, T["phy4"][0] + 0.6)
    bars(ctx, t, [("NON-RUNNERS", 10.2, (0.80, 0.84, 0.92), wt("phy4", "less")),
                  ("RUNNERS", 3.5, GREEN, wt("phy4", "recreational")),
                  ("ELITE", 13.3, RED, wt("phy4", "than"))],
         "knee & hip arthritis", "Alentorn-Geli et al., 2017 (meta-analysis)", ba)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    running = 1.0 if t < T["phy1"][0] else (1.0 if t > T["phy5"][0] + 0.6 else 0.0)
    expr = "happy" if t < wt("pat1", "wrecking") else "worried"
    if t >= T["pat2"][0]: expr = "happy"
    K.characters(ctx, t, k, dict(expr=expr, legs=run_legs(t, running), anchor="knee", arm_up=0.15))
    K.monitor(ctx, t, k, content, (p(t, wt("phy3", "cartilage"), wt("phy3", "cartilage") + 0.4) * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["RUNNING", "RUINS"], 0, y=420, size=120)
        caption(ctx, ["YOUR", "KNEES?"], 1, y=540, size=120)
    C.stamp(ctx, t, T["pat2"][0], "MYTH", T["phy5"][0] + 0.5, y=400, col=GREEN)
    C.slam_word(ctx, "BUILD UP SLOWLY", t, wt("phy5", "build"), YEL, 100, 520, hold=TOTAL - wt("phy5", "build") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
