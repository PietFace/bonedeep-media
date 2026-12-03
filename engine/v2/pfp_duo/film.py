import sys, math, importlib.util
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/v2/myth_squat")
from auto import *
_s = importlib.util.spec_from_file_location("msq", "/home/claude/v2/myth_squat/film.py"); MSQ = importlib.util.module_from_spec(_s); _s.loader.exec_module(MSQ)
duo.POSTER = False
D = "/home/claude/v2/pfp_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def theta(t):
    return 45 - 30 * math.cos((t - T["phy1"][0]) * 2 * math.pi / 1.6)


def content(ctx, t, cx, cy, sc):
    st = {"theta": theta(t)}
    st["press"] = p(t, wt("phy3", "irritated."), wt("phy3", "irritated.") + 0.3) * (1 - p(t, wt("phy4", "strengthen"), wt("phy4", "strengthen") + 0.4))
    an = {}
    ctx.save(); ctx.translate(cx + 40, cy - 10); ctx.scale(0.42, 0.42)
    MSQ.draw_knee(ctx, t, st, an)
    ctx.restore()
    pa = an.get("patella")
    comp = p(t, wt("phy2", "presses"), wt("phy2", "presses") + 0.3) * (1 - p(t, T["phy3"][0] + 0.3, T["phy3"][0] + 0.7))
    if pa and comp > 0:
        squeeze = 0.5 + 0.5 * math.sin((t - T["phy1"][0]) * 2 * math.pi / 1.6 - math.pi / 2)
        C.glow_blob(ctx, pa[0], pa[1], 80 + 50 * squeeze, YEL, comp)
        A.txt(ctx, "PRESSURE", pa[0] + 170, pa[1] - 40, 44, YEL, comp)
    g = p(t, wt("phy4", "strengthen"), wt("phy4", "strengthen") + 0.4)
    if g > 0 and pa:
        C.glow_blob(ctx, pa[0] - 10, pa[1] - 200, 160, GREEN, g * (0.6 + 0.4 * math.sin(t * 5)))


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    kw = dict(anchor="knee", arm_up=0.15)
    if t < T["phy1"][0]:      # stepping down a stair on the right leg
        q = 0.5 - 0.5 * math.cos(t * 2 * math.pi / 1.4)
        kw["legs"] = {-45: (-10, -60 * q - 40, 0, -60 * q - 60, 0)}; kw["squat"] = 0.35 * q
    if t >= wt("phy5", "common"):
        q = 0.5 - 0.5 * math.cos((t - wt("phy5", "common")) * 2 * math.pi / 1.4)
        kw["squat"] = 0.4 * q
    hurt = 0.5 < t < 2.4
    expr = "hurt" if hurt else ("worried" if t < wt("phy4", "strengthen") else "happy")
    if T["pat2"][0] <= t < T["phy5"][0] + 0.5: expr = "worried"
    kw["expr"] = expr
    K.characters(ctx, t, k, kw)
    if hurt: C.glow_blob(ctx, K.PK[0], K.PK[1], 130, RED, 0.8 * (0.6 + 0.4 * math.sin(t * 9)))
    pr = p(t, wt("phy3", "irritated."), wt("phy3", "irritated.") + 0.3) * (1 - p(t, wt("phy4", "strengthen"), wt("phy4", "strengthen") + 0.4))
    g = p(t, wt("phy4", "strengthen"), wt("phy4", "strengthen") + 0.4)
    K.monitor(ctx, t, k, content, (g * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.5 * pr, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["KNEE", "HURTS", "ON"], -1, y=420, size=110)
        caption(ctx, ["STAIRS?"], 0, y=545, size=140)
    C.stamp(ctx, t, wt("phy3", "fast,"), "TOO MUCH, TOO SOON", T["phy3"][1] + 0.2, y=400, col=RED)
    C.slam_word(ctx, "STRENGTHEN", t, wt("phy4", "strengthen"), GREEN, 140, 430, hold=wt("phy4", "build") - wt("phy4", "strengthen"), rot=0)
    C.slam_word(ctx, "BUILD UP SLOWLY", t, wt("phy4", "build"), GREEN, 104, 430, hold=T["phy4"][1] - wt("phy4", "build") + 0.2, rot=0)
    C.slam_word(ctx, "VERY COMMON", t, wt("phy5", "common"), YEL, 130, 430, hold=TOTAL - wt("phy5", "common") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
