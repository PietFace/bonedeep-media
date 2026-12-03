import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/achilles")
from auto import *
import achilles as AC
duo.POSTER = False
D = "/home/claude/v2/rup_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
TPOP = 0.25
TS, TB = wt("phy3", "surgery"), wt("phy3", "boot")


def state(t):
    st = {"pf": 0.0}
    st["rupture"] = eo(p(t, wt("phy2", "tore."), wt("phy2", "tore.") + 0.3)) if t < wt("phy2", "tore.") + 0.3 else 1.0
    if t < T["phy2"][0]: st["rupture"] = 1.0
    if TS <= t < TB:            # surgery: ends pulled together
        st["rupture"] = 1 - 0.85 * p(t, TS + 0.3, TB - 0.4)
    if t >= TB:                 # boot: foot pointed down, ends touch
        st["pf"] = 28 * p(t, TB, TB + 0.6); st["rupture"] = 1 - 0.85 * p(t, TB + 0.3, wt("phy3", "touch,"))
    if t >= T["phy4"][0]:
        st["rupture"] = 0.0; st["tglow"] = 0.8; st["tcol"] = GREEN; st["pf"] = 28 * (1 - p(t, T["phy4"][0], T["phy4"][0] + 1))
    return st


def content(ctx, t, cx, cy, sc):
    st = state(t)
    ma = 1 - p(t, wt("phy4", "surgery"), wt("phy4", "surgery") + 0.3)
    if ma > 0:
        an = {}
        ctx.save(); ctx.translate(cx + 190, cy + 250); ctx.scale(0.5, 0.5)
        ctx.push_group(); J, M, I = AC.leg(ctx, t, st, an); ctx.pop_group_to_source(); ctx.paint_with_alpha(ma)
        ctx.restore()
        if TS <= t < TB:   # stitches
            q = an["tendon"]; k = p(t, TS + 0.3, TB - 0.4)
            for i in range(4):
                y = q[1] - 30 + i * 18
                ctx.move_to(q[0] - 20, y); ctx.line_to(q[0] + 20, y + 8); A.rgba(ctx, (0.3, 0.6, 1.0), k); ctx.set_line_width(4); ctx.stroke()
            A.txt(ctx, "SURGERY", cx - 230, cy - 120, 80, (0.5, 0.75, 1.0), p(t, TS, TS + 0.3))
        if t >= TB:
            A.txt(ctx, "BOOT", cx - 230, cy - 120, 90, YEL, p(t, TB, TB + 0.3) * ma)
            A.txt(ctx, "foot pointed down", cx - 230, cy - 50, 38, WHITE, p(t, TB, TB + 0.3) * ma)
    a4 = p(t, wt("phy4", "surgery"), wt("phy4", "surgery") + 0.3)
    if a4 > 0:
        A.txt(ctx, "SURGERY", cx - 220, cy - 250, 60, (0.5, 0.75, 1.0), a4)
        A.txt(ctx, "BOOT", cx + 220, cy - 250, 60, YEL, a4)
        A.txt(ctx, "+ early rehab for both", cx, cy - 195, 34, WHITE, a4, bold=False)
        rows = [("Re-tears", "slightly fewer", "slightly more", wt("phy4", "surgery") + 0.3),
                ("Complications", "more", "fewer", wt("phy4", "complications."))]
        for i, (lab, s1, s2, t0) in enumerate(rows):
            k = p(t, t0 - 0.2, t0 + 0.2); y = cy - 90 + i * 200
            A.txt(ctx, lab, cx, y, 52, GREY, a4 * k)
            A.txt(ctx, s1, cx - 220, y + 80, 56, GREEN if i == 0 else RED, a4 * k)
            A.txt(ctx, s2, cx + 220, y + 80, 56, RED if i == 0 else GREEN, a4 * k)
        A.txt(ctx, "Ochen et al., 2019 (BMJ, meta-analysis)", cx, cy + 300, 30, GREY, a4, bold=False, shadow=False)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    shake = 14 * math.exp(-(t - TPOP) * 9) * math.sin(t * 95) if TPOP < t < TPOP + 0.5 else 0
    ctx.save(); ctx.translate(shake, 0)
    duo.room(ctx)
    kw = dict(anchor=(45, -60), arm_up=0.15)
    if t < T["phy1"][0]:
        kw["legs"] = {45: (10, -60, 20, -110, 0)}; kw["expr"] = "hurt" if t > TPOP else "happy"
    else:
        kw["expr"] = "worried" if t < T["phy4"][0] else "happy"
        if T["pat2"][0] <= t < T["phy5"][0] + 0.5: kw["expr"] = "worried"
    K.characters(ctx, t, k, kw)
    st = state(t)
    K.monitor(ctx, t, k, content, (0.6 * st.get("tglow", 0) * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0.5 * (st["rupture"] if T["phy2"][0] < t < TS else 0), 0))
    ctx.restore()
    if TPOP <= t < TPOP + 1.2:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 160, RED, 1 - p(t, TPOP, TPOP + 1.2))
    if t < K.TX0 - 0.2:
        caption(ctx, ["TORN", "ACHILLES:"], 1, y=420, size=110)
        caption(ctx, ["SURGERY", "OR", "NOT?"], 0, y=545, size=104)
    C.stamp(ctx, t, wt("phy2", "tore."), "RUPTURED", T["phy2"][1] + 0.2, y=400, col=RED)
    C.stamp(ctx, t, wt("phy4", "both"), "BOTH WORK", wt("phy4", "surgery") - 0.1, y=400, col=GREEN)
    C.slam_word(ctx, "6–12 MONTHS", t, wt("phy5", "six"), YEL, 140, 430, hold=TOTAL - wt("phy5", "six") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
