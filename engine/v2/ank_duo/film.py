import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/ankle")
from auto import *
import ankle as AK
duo.POSTER = False
D = "/home/claude/v2/ank_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
TROLL = wt("pat1", "rolled") - 0.2
TTEAR = wt("phy2", "tears.")
TGREEN = wt("phy4", "move")


def state(t):
    st = {}
    st["inv"] = kf(t, [(T["phy2"][0], 0), (wt("phy2", "rolls"), 0), (wt("phy2", "rolls") + 0.5, 38), (TTEAR + 0.4, 38), (TTEAR + 1.0, 5)], f=ss)
    if t >= TGREEN: st["inv"] = 8 * math.sin((t - TGREEN) * 5)
    st["atfl_glow"] = p(t, wt("phy2", "ligament"), wt("phy2", "ligament") + 0.3)
    st["atfl_col"] = YEL if t < TTEAR else RED
    if t >= TTEAR: st["torn"] = eo(p(t, TTEAR, TTEAR + 0.2)) * (1 - p(t, TGREEN, TGREEN + 1.0))
    st["swell"] = p(t, wt("phy3", "swells"), wt("phy3", "swells") + 0.8) * (1 - 0.8 * p(t, TGREEN, TGREEN + 1.2))
    g = p(t, TGREEN, TGREEN + 0.5)
    if g > 0: st["lig_glow"] = 0.8 * g; st["gcol"] = GREEN; st["atfl_col"] = GREEN; st["atfl_glow"] = g
    st["green"] = g
    return st


def content(ctx, t, cx, cy, sc):
    ctx.save(); ctx.translate(cx + 40, cy - 90); ctx.scale(0.9, 0.9)
    AK.ankle(ctx, t, state(t), {})
    ctx.restore()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    roll = kf(t, [(TROLL, 0), (TROLL + 0.15, 1), (TROLL + 0.5, 0.3), (T["phy1"][0], 0.2)]) if t < T["phy1"][1] else 0
    legs = {45: (10 * roll, 0, -34 * roll, -10 * roll, 0)} if roll > 0 else None
    st = state(t)
    if t >= TGREEN + 0.3 and t < K.TB0:   # balance training on one leg (small in layout B)
        legs = {-45: (-20, -110, 20, -170, 0)}
    if t >= T["phy5"][1] - 0.2:
        legs = run_legs(t, 0.5, f=1.4)
    hurt = TROLL <= t < TROLL + 1.2
    expr = "hurt" if hurt else ("worried" if t < TGREEN else "happy")
    if T["pat2"][0] <= t < T["phy5"][1]: expr = "worried"
    K.characters(ctx, t, k, dict(expr=expr, legs=legs, squat=0.2 * roll, anchor=(45, -20), arm_up=0.15))
    if hurt:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 140, RED, 1 - p(t, TROLL, TROLL + 1.2))
    K.monitor(ctx, t, k, content, (st["green"] * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.5 * st["swell"] * (1 - st["green"]), 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["ROLLED", "YOUR", "ANKLE?"], 2, y=420, size=110)
        caption(ctx, ["DON'T", "JUST", "REST", "IT"], 0, y=540, size=100)
    C.stamp(ctx, t, TTEAR, "TORN LIGAMENT", T["phy2"][1] + 0.2, y=400, col=RED)
    C.stamp(ctx, t, wt("phy3", "swells"), "SWELLING", T["phy3"][1] + 0.2, y=400, col=RED)
    C.slam_word(ctx, "MOVE EARLY", t, TGREEN, GREEN, 140, 430, hold=wt("phy4", "train") - TGREEN, rot=0)
    C.slam_word(ctx, "TRAIN BALANCE", t, wt("phy4", "train"), GREEN, 120, 430, hold=T["phy4"][1] - wt("phy4", "train") + 0.2, rot=0)
    C.slam_word(ctx, "CAN'T WALK? GET IT CHECKED", t, wt("phy5", "checked"), RED, 66, 430, hold=TOTAL - wt("phy5", "checked") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
