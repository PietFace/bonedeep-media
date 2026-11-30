import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/acl")
from duokit import *
import acl as AC
duo.POSTER = False
D = "/home/claude/v2/acl_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy5"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def state(t):
    st = {"torn": 1.0, "theta": 0.0}
    st["acl_glow"] = 1.0 - p(t, T["phy2"][0], T["phy2"][0] + 0.4)
    st["acl"] = 1 - p(t, wt("phy2", "strip"), wt("phy2", "strip") + 0.5)
    st["ham_glow"] = p(t, wt("phy2", "hamstring."), wt("phy2", "hamstring.") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    st["harvest"] = p(t, wt("phy2", "tendon,"), T["phy2"][1]) if t < T["phy3"][0] else 0
    a, b = wt("phy3", "drill"), wt("phy3", "thigh")
    st["ttun"] = p(t, a, b)
    if a <= t < b + 0.2: st["tdrill"] = p(t, a, b)
    st["ftun"] = p(t, b, T["phy3"][1])
    if b <= t < T["phy3"][1] + 0.2: st["fdrill"] = p(t, b, T["phy3"][1])
    st["graft"] = p(t, wt("phy4", "pull"), wt("phy4", "fix"))
    st["screws"] = p(t, wt("phy4", "screws."), wt("phy4", "screws.") + 0.4)
    st["graft_glow"] = p(t, wt("phy4", "new"), wt("phy4", "new") + 0.3)
    st["weak"] = p(t, wt("phy5", "weaker,"), wt("phy5", "weaker,") + 0.4) * (1 - p(t, wt("phy5", "stronger."), wt("phy5", "stronger.") + 0.6))
    st["gstrong"] = p(t, wt("phy5", "stronger."), wt("phy5", "stronger.") + 0.6)
    if t >= wt("phy5", "stronger."): st["theta"] = 30 - 30 * math.cos((t - wt("phy5", "stronger.")) * 2.2)
    return st


def content(ctx, t, cx, cy, sc):
    ctx.save(); ctx.translate(cx + 30, cy - 120); ctx.scale(0.5, 0.5)
    AC.knee(ctx, t, state(t), {})
    ctx.restore()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    hurt = wt("pat1", "tore") <= t < wt("pat1", "tore") + 0.9
    expr = "hurt" if hurt else ("worried" if t < K.TB1 or t < T["phy6"][0] else "happy")
    if T["pat2"][0] <= t < T["phy6"][0]: expr = "worried"
    K.characters(ctx, t, k, dict(expr=expr, bandage=True, squat=0.25 if hurt else 0.08, anchor="knee",
                                 arm_up=0.9 if t >= T["phy6"][1] else 0.15))
    st = state(t)
    K.monitor(ctx, t, k, content, (st["gstrong"] * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.6 * st["weak"], 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["TORN", "ACL?"], 1, y=420, size=120)
        caption(ctx, ["WHAT", "SURGEONS", "ACTUALLY", "DO"], 2, y=540, size=96)
    if wt("pat1", "tore") <= t < wt("pat1", "tore") + 0.9:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 150, RED, 1 - p(t, wt("pat1", "tore"), wt("pat1", "tore") + 0.9))
    C.stamp(ctx, t, wt("phy2", "hamstring."), "YOUR OWN TENDON", T["phy3"][0], y=400, col=YEL)
    C.stamp(ctx, t, wt("phy4", "new"), "NEW ACL", T["phy4"][1] + 0.2, y=400, col=GREEN)
    C.slam_word(ctx, "9+ MONTHS", t, wt("phy5", "nine"), YEL, 150, 430, hold=T["pat2"][1] - wt("phy5", "nine") - 0.1, rot=0)
    C.slam_word(ctx, "WORTH IT", t, T["phy6"][0], GREEN, 160, 430, hold=TOTAL - T["phy6"][0] - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
