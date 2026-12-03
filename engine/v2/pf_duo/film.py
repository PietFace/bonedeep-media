import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/achilles")
from auto import *
import achilles as AC
duo.POSTER = False
D = "/home/claude/v2/pf_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
FAS = [(-150, 182), (-40, 172), (130, 150), (300, 168), (395, 186), (470, 198)]


def fascia(ctx, pf, glow, col, hot, t):
    ctx.save(); ctx.rotate(pf * d2r)
    def path():
        ctx.move_to(*FAS[0]); ctx.curve_to(*FAS[1], *FAS[2], *FAS[3]); ctx.curve_to(*FAS[4], *FAS[4], *FAS[5])
    for lw, al in ((60, 0.12 * glow), (34, 0.25 * glow)):
        path(); A.rgba(ctx, col, al); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    path(); A.rgba(ctx, (0.93, 0.92, 0.86), 0.95); ctx.set_line_width(18); ctx.stroke()
    path(); A.rgba(ctx, col, 0.8 * glow); ctx.set_line_width(10); ctx.stroke()
    if hot > 0:
        C.glow_blob(ctx, -130, 185, 120, RED, hot * (0.6 + 0.4 * math.sin(t * 7)))
    ctx.restore()


def content(ctx, t, cx, cy, sc):
    st = {"pf": 0.0}
    step = 0.5 + 0.5 * math.sin((t - T["phy3"][0]) * 2 * math.pi * 0.7) if wt("phy3", "first") <= t < T["phy4"][0] else 0
    st["pf"] = -15 * step
    g = p(t, wt("phy2", "band,"), wt("phy2", "band,") + 0.4)
    hot = p(t, wt("phy3", "irritated"), wt("phy3", "irritated") + 0.4) * (1 - p(t, wt("phy4", "strengthening"), wt("phy4", "strengthening") + 0.5))
    green = p(t, wt("phy4", "strengthening"), wt("phy4", "strengthening") + 0.5)
    st["mglow"] = green; st["mcol"] = GREEN
    ctx.save(); ctx.translate(cx - 130, cy - 110); ctx.scale(0.82, 0.82)
    AC.leg(ctx, t, st, {})
    col = GREEN if green > 0.5 else (RED if hot > 0.3 else CYAN)
    fascia(ctx, st["pf"], max(g, green), col, hot, t)
    ctx.restore()
    la = g * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    A.txt(ctx, "PLANTAR FASCIA", cx + 60, cy + 250, 56, CYAN, la)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    kw = dict(anchor=(45, -10), arm_up=0.15)
    if t < T["phy1"][0]:   # limping first steps
        ph = math.sin(t * 2 * math.pi * 1.1)
        kw["legs"] = {45: (0, -40 * max(0, ph), 0, -60 * max(0, ph), 0)}
        kw["expr"] = "hurt" if ph < -0.3 else "worried"
    else:
        kw["expr"] = "worried" if t < wt("phy4", "strengthening") else "happy"
        if T["pat2"][0] <= t < T["phy5"][0] + 0.5: kw["expr"] = "worried"
    if t >= wt("phy5", "sooner."): kw["rise"] = 0.5 - 0.5 * math.cos((t - wt("phy5", "sooner.")) * 4)
    K.characters(ctx, t, k, kw)
    if t < T["phy1"][0] and math.sin(t * 2 * math.pi * 1.1) < -0.3:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 110, RED, 0.8)
    hot = p(t, wt("phy3", "irritated"), wt("phy3", "irritated") + 0.4) * (1 - p(t, wt("phy4", "strengthening"), wt("phy4", "strengthening") + 0.5))
    green = p(t, wt("phy4", "strengthening"), wt("phy4", "strengthening") + 0.5)
    K.monitor(ctx, t, k, content, (green * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.5 * hot, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["HEEL", "PAIN", "IN", "THE"], 1, y=420, size=110)
        caption(ctx, ["MORNING?"], 0, y=545, size=130)
    C.stamp(ctx, t, wt("phy3", "first"), "FIRST STEPS = WORST", T["phy3"][1] + 0.2, y=400, col=RED)
    C.slam_word(ctx, "STRENGTHEN", t, wt("phy4", "strengthening"), GREEN, 140, 430, hold=wt("phy4", "patience.") - wt("phy4", "strengthening"), rot=0)
    C.slam_word(ctx, "PATIENCE", t, wt("phy4", "patience."), YEL, 150, 430, hold=T["phy4"][1] - wt("phy4", "patience.") + 0.2, rot=0)
    C.slam_word(ctx, "OFTEN SOONER", t, wt("phy5", "often"), GREEN, 130, 430, hold=TOTAL - wt("phy5", "often") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
