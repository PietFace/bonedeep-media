import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
import shoulder as SH
duo.POSTER = False
D = "/home/claude/v2/sh_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def alpha(t):
    if t < T["phy3"][0]: return 25.0
    if t < T["phy4"][0]:
        u = (t - T["phy3"][0]) % 3.2 / 3.2
        return 25 + 145 * (0.5 - 0.5 * math.cos(u * 2 * math.pi))
    u = (t - T["phy4"][0]) % 2.6 / 2.6
    return 25 + 140 * (0.5 - 0.5 * math.cos(u * 2 * math.pi))


def state(t):
    al = alpha(t); pinch = SH.pinch_amount(al)
    st = dict(alpha=al, deltoid=0.35, tglow=0.0, irr=0.0, infl=0.0, arc=0.0, green=0.0)
    st["tglow"] = p(t, wt("phy2", "tendon"), wt("phy2", "tendon") + 0.3) * 0.8
    if T["phy3"][0] <= t < T["phy4"][0]:
        st["arc"] = p(t, T["phy3"][0], T["phy3"][0] + 0.4)
        k = p(t, wt("phy3", "irritated"), wt("phy3", "irritated") + 0.4)
        st["tglow"] = 0.6 + 0.5 * pinch; st["irr"] = max(pinch * 0.7, k); st["infl"] = k
    if t >= wt("phy4", "strengthen"):
        st["green"] = p(t, wt("phy4", "strengthen"), wt("phy4", "strengthen") + 0.5); st["deltoid"] = 0.55
    return st


def content(ctx, t, cx, cy, sc):
    st = state(t)
    ctx.save(); ctx.translate(cx + 40, cy + 80); ctx.scale(0.42, 0.42)
    beta, Hh, a = SH.shoulder(ctx, st["alpha"], deltoid_a=st["deltoid"], tendon_glow=0 if st["green"] else st["tglow"],
                              irritated=st["irr"] * (1 - st["green"]), inflamed=st["infl"] * (1 - st["green"]))
    if st["green"] > 0:
        SH.supraspinatus(ctx, beta, Hh, a, irritated=0, glow=0)
        tp = SH.S((-20, -150), beta)
        C.glow_blob(ctx, tp[0], tp[1], 160, GREEN, st["green"] * (0.6 + 0.4 * math.sin(t * 5)))
    if st["arc"] > 0: SH.painful_arc(ctx, Hh, st["alpha"], st["arc"], R=560)
    ctx.restore()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    # patient lifts arm at the start (pain halfway), and again at the end (fine)
    arm = 0.15; expr = "worried"
    if t < T["phy1"][0]:
        arm = kf(t, [(0, 0.1), (0.9, 0.55), (1.4, 0.55), (2.2, 0.25)])
        expr = "hurt" if 0.6 < t < 2.0 else "worried"
    if t >= T["phy5"][0] + 0.5:
        arm = 0.5 - 0.5 * math.cos((t - T["phy5"][0] - 0.5) * 2.4) + 0.1; expr = "happy"
    if wt("phy4", "settles.") <= t < T["pat2"][0]: expr = "happy"
    K.characters(ctx, t, k, dict(expr=expr, arm_up=min(1.1, arm), anchor=(105, -540)))
    if 0.6 < t < 2.0:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 140, RED, 0.8 * (0.6 + 0.4 * math.sin(t * 9)))
    st = state(t)
    K.monitor(ctx, t, k, content, (st["green"] * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.5 * st["infl"] * (1 - st["green"]), 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["SHOULDER", "HURTS"], 0, y=420, size=110)
        caption(ctx, ["LIFTING", "YOUR", "ARM?"], 2, y=540, size=100)
    C.stamp(ctx, t, wt("phy3", "tightest."), "PAINFUL ARC", T["phy3"][1] + 0.2, y=400, col=RED)
    C.slam_word(ctx, "STRENGTHEN IT", t, wt("phy4", "strengthen"), GREEN, 120, 430, hold=T["phy4"][1] - wt("phy4", "strengthen") + 0.2, rot=0)
    C.slam_word(ctx, "EXERCISE FIRST", t, wt("phy5", "exercise"), GREEN, 120, 430, hold=TOTAL - wt("phy5", "exercise") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
