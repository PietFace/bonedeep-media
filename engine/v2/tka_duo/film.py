import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/tka"); sys.path.insert(0, "/home/claude/short")
from auto import *
import tka as TK
duo.POSTER = False
D = "/home/claude/v2/tka_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy5"][0] + 0.3, T0["phy5"][0] + 0.9))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
TS0, TS1 = wt("phy3", "trims"), wt("phy3", "fits")
TFC = (TS0 + 0.9, TS1 - 0.1)
TT0, TT1 = TS0 + 0.95, TS1 - 0.05


def state(t):
    st = {"theta": 0.0}
    st["worn"] = 1 - p(t, TFC[0], TFC[1])
    st["grind"] = p(t, wt("phy2", "grinds"), wt("phy2", "grinds") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    if T["phy2"][0] <= t < T["phy3"][0]:
        st["theta"] = 20 + 20 * math.sin((t - T["phy2"][0]) * 4)
    if TS0 <= t < TS0 + 0.9:
        n = len(TK.CUTS); u = (t - TS0) / 0.9 * n; i = min(n - 1, int(u)); st["saw"] = (TK.CUTS[i], u - i, "femur")
    st["fcut"] = p(t, TFC[0], TFC[1]) if t >= TFC[0] else 0
    if TT0 <= t < TT0 + 0.7:
        st["saw"] = (((-130, TK.TCUT), (120, TK.TCUT)), (t - TT0) / 0.7, "tibia")
    st["tcut"] = p(t, TT0 + 0.7, TT1 + 0.4) if t >= TT0 + 0.7 else 0
    st["cap"] = p(t, wt("phy3", "metal"), wt("phy3", "metal") + 0.8)
    st["tray"] = p(t, wt("phy3", "both"), wt("phy3", "both") + 0.8)
    st["ins"] = p(t, wt("phy4", "insert"), wt("phy4", "insert") + 0.7)
    tg = wt("phy4", "glides.") - 0.6
    if t >= tg:
        st["theta"] = 55 - 55 * math.cos((t - tg) * 2.2)
        st["glide"] = p(t, tg + 0.4, tg + 0.8); st["ins_glow"] = st["glide"]
    return st


def content(ctx, t, cx, cy, sc):
    ctx.save(); ctx.translate(cx - 20, cy - 60); ctx.scale(0.62, 0.62)
    TK.knee(ctx, t, state(t), {})
    ctx.restore()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    walk = 0.0
    if t >= K.TB1: walk = 0.6
    expr = "worried" if t < wt("phy4", "glides.") else "happy"
    if T["pat2"][0] <= t < T["phy6"][0]: expr = "worried"
    K.characters(ctx, t, k, dict(expr=expr, bandage=True, anchor="knee", legs=run_legs(t, walk, f=1.2),
                                 arm_up=0.9 if t >= T["phy6"][1] - 0.3 else 0.15))
    st = state(t)
    K.monitor(ctx, t, k, content, (st.get("glide", 0) * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.5 * st["grind"], 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["NEW", "KNEE?"], 1, y=420, size=130)
        caption(ctx, ["HERE'S", "WHAT", "THEY", "DO"], 1, y=550, size=96)
    C.stamp(ctx, t, wt("phy2", "grinds"), "BONE ON BONE", T["phy2"][1] + 0.2, y=400, col=RED)
    C.stamp(ctx, t, wt("phy4", "glides."), "GLIDES", T["phy4"][1] + 0.2, y=400, col=GREEN)
    C.slam_word(ctx, "DAY 1: WALKING", t, wt("phy5", "walk"), GREEN, 104, 430, hold=wt("phy5", "months") - wt("phy5", "walk") - 0.1, rot=0)
    C.slam_word(ctx, "MONTHS OF REHAB", t, wt("phy5", "months"), YEL, 100, 430, hold=T["phy5"][1] - wt("phy5", "months") + 0.2, rot=0)
    C.slam_word(ctx, "20+ YEARS", t, wt("phy6", "twenty"), GREEN, 160, 430, hold=TOTAL - wt("phy6", "twenty") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
