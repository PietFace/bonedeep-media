import sys, math, importlib.util
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/v2/myth_squat")
from auto import *
_s = importlib.util.spec_from_file_location("msq", "/home/claude/v2/myth_squat/film.py"); MSQ = importlib.util.module_from_spec(_s); _s.loader.exec_module(MSQ)
duo.POSTER = False
D = "/home/claude/v2/sq_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def theta(t):
    if t < T["phy3"][0]: return 65 - 55 * math.cos((t - T["phy2"][0]) * 1.6)
    if t < T["phy4"][0]: return kf(t, [(T["phy3"][0], 65 - 55 * math.cos((T["phy3"][0] - T["phy2"][0]) * 1.6)), (T["phy3"][0] + 1.2, 125)])
    return kf(t, [(T["phy4"][0], 125), (T["phy4"][0] + 1.0, 60)])


def state(t):
    st = {"theta": theta(t)}
    st["area"] = p(t, wt("phy2", "bigger"), wt("phy2", "bigger") + 0.4) * (1 - p(t, T["phy3"][1], T["phy3"][1] + 0.4))
    st["calf"] = p(t, wt("phy3", "thigh"), wt("phy3", "thigh") + 0.5) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.4))
    return st


def content(ctx, t, cx, cy, sc):
    ka = 1 - p(t, T["phy4"][0], T["phy4"][0] + 0.4)
    if ka > 0:
        ctx.save(); ctx.translate(cx + 40, cy - 10); ctx.scale(0.42, 0.42)
        ctx.push_group(); MSQ.draw_knee(ctx, t, state(t), {}); ctx.pop_group_to_source(); ctx.paint_with_alpha(ka)
        ctx.restore()
    a = p(t, T["phy4"][0] + 0.2, T["phy4"][0] + 0.6)
    if a > 0:
        rrect(ctx, 220, 380, 640, 560, 26); A.rgba(ctx, (0.94, 0.96, 1.0), 0.95 * a); ctx.fill()
        A.txt(ctx, "REVIEW OF STUDIES", W / 2, 470, 44, (0.1, 0.12, 0.18), a, shadow=False)
        for i in range(5):
            rrect(ctx, 280, 520 + i * 50, 520 - (i % 2) * 140, 18, 9); A.rgba(ctx, (0.65, 0.7, 0.8), 0.8 * a); ctx.fill()
        A.txt(ctx, "Hartmann et al., 2013", W / 2, 900, 34, (0.3, 0.34, 0.42), a, bold=False, shadow=False)
        C.stamp(ctx, t, wt("phy4", "no"), "NO EVIDENCE OF HARM", TOTAL, y=820, col=GREEN)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    sq = 0.0
    if t < T["phy1"][0]: sq = 0.5 - 0.5 * math.cos(t * 2 * math.pi / 1.8)
    if t >= wt("phy5", "build"): sq = 0.5 - 0.5 * math.cos((t - wt("phy5", "build")) * 2 * math.pi / 1.6)
    expr = "worried" if t < wt("phy4", "no") else "happy"
    K.characters(ctx, t, k, dict(expr=expr, squat=0.9 * sq, anchor="knee", arm_up=0.15))
    st = state(t)
    K.monitor(ctx, t, k, content, (max(st["calf"], st["area"]) * 0.7 * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["DEEP", "SQUATS"], 1, y=420, size=120)
        caption(ctx, ["WRECK", "YOUR", "KNEES?"], 0, y=545, size=104)
    C.stamp(ctx, t, wt("phy2", "spreads"), "PRESSURE SPREADS", T["phy2"][1] + 0.2, y=400, col=GREEN)
    C.stamp(ctx, t, wt("phy3", "calf,"), "LESS LOAD", T["phy3"][1] + 0.2, y=400, col=GREEN)
    C.stamp(ctx, t, T["pat2"][0], "MYTH", T["phy5"][0] + 0.6, y=400, col=GREEN)
    C.slam_word(ctx, "BUILD UP GRADUALLY", t, wt("phy5", "build"), YEL, 92, 520, hold=TOTAL - wt("phy5", "build") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
