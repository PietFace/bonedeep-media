import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/achilles")
from auto import *
import achilles as AC
duo.POSTER = False
D = "/home/claude/v2/ach_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def state(t):
    st = {"pf": 0.0}
    k = p(t, T["phy2"][0], T["phy2"][0] + 0.5) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.5))
    w = 0.5 + 0.5 * math.sin((t - T["phy2"][0]) * 2 * math.pi * 1.4)
    st["pf"] = (-12 + 38 * w) * k; st["con"] = w * k; st["load"] = k
    st["tglow"] = p(t, wt("phy4", "strongest"), wt("phy4", "strongest") + 0.3) * (1 - p(t, wt("phy4", "ramp"), wt("phy4", "ramp") + 0.3))
    st["tcol"] = GREEN
    hot = p(t, wt("phy4", "irritated."), wt("phy4", "irritated.") + 0.4)
    st["hot"] = hot; st["thick"] = 0.6 * hot
    return st


def content(ctx, t, cx, cy, sc):
    ctx.save(); ctx.translate(cx + 190, cy + 250); ctx.scale(0.5, 0.5)
    AC.leg(ctx, t, state(t), {})
    ctx.restore()
    a = p(t, wt("phy2", "twelve"), wt("phy2", "twelve") + 0.3) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3))
    if a > 0:
        n = 1 + 11 * eo(p(t, wt("phy2", "up"), wt("phy2", "twelve") + 0.4))
        A.txt(ctx, f"x{int(n)}", cx - 230, cy - 120, 190, YEL, a)
        A.txt(ctx, "BODY WEIGHT", cx - 230, cy - 10, 44, WHITE, a)
    b = p(t, wt("phy3", "eight"), wt("phy3", "eight") + 0.3) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3))
    if b > 0:
        n = 840 * eo(p(t, wt("phy3", "eight"), wt("phy3", "hundred") + 0.4))
        A.txt(ctx, f"{int(n)} KG", cx - 230, cy + 130, 110, RED, b)
        A.txt(ctx, "(70 KG PERSON)", cx - 230, cy + 210, 34, GREY, b)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    expr = "happy" if t < T["phy4"][0] else "worried"
    rise = 0.0; running = 0.0
    if t < T["phy1"][0]: running = 1.0
    if t >= wt("phy5", "calf"):
        expr = "happy"; rise = 0.5 - 0.5 * math.cos((t - wt("phy5", "calf")) * 2 * math.pi * 0.8)
    K.characters(ctx, t, k, dict(expr=expr, rise=rise, legs=run_legs(t, running), anchor="knee", arm_up=0.15))
    st = state(t)
    K.monitor(ctx, t, k, content, (st["tglow"], 0.5 * st["hot"], 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["YOUR", "ACHILLES"], 1, y=420, size=120)
        caption(ctx, ["CARRIES", "THIS", "MUCH?"], 2, y=545, size=100)
    C.stamp(ctx, t, wt("phy4", "strongest"), "STRONGEST TENDON", wt("phy4", "ramp"), y=400, col=GREEN)
    C.stamp(ctx, t, wt("phy4", "irritated."), "TOO FAST = PAIN", T["phy4"][1] + 0.2, y=400, col=RED)
    C.slam_word(ctx, "CALF RAISES", t, wt("phy5", "calf"), GREEN, 140, 430, hold=TOTAL - wt("phy5", "calf") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
