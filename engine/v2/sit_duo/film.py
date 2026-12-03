import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/back")
from auto import *
import spine as SP
duo.POSTER = False
D = "/home/claude/v2/sit_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def flex(t):
    if t < wt("phy3", "straight,"): return 0.25 + 0.25 * math.sin(t * 1.5)
    if t < wt("phy3", "slouched:"): return kf(t, [(wt("phy3", "straight,"), 0.25), (wt("phy3", "straight,") + 0.4, -0.05)])
    if t < T["phy4"][0]: return kf(t, [(wt("phy3", "slouched:"), -0.05), (wt("phy3", "slouched:") + 0.5, 0.6)])
    return 0.6 if t < wt("phy4", "perfect") else kf(t, [(wt("phy4", "perfect"), 0.6), (wt("phy4", "perfect") + 0.5, 0.0)])


def content(ctx, t, cx, cy, sc):
    st = {"flex": flex(t)}
    g = p(t, wt("phy3", "strong,"), wt("phy3", "strong,") + 0.4) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3))
    st["green"] = g; st["all_glow"] = 0.6 * g
    hrs = p(t, wt("phy4", "hours."), wt("phy4", "hours.") + 0.4)
    ctx.save(); ctx.translate(cx + 280, cy + 40); ctx.rotate(-0.12); ctx.scale(0.55, 0.55)
    SP.spine(ctx, t, st, {})
    ctx.restore()
    a = p(t, T["phy2"][0], T["phy2"][0] + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    if a > 0:
        A.txt(ctx, "SLOUCHING", cx - 190, cy - 120, 70, WHITE, a)
        A.txt(ctx, "→ BACK PAIN?", cx - 190, cy - 40, 60, WHITE, a)
        nl = p(t, wt("phy2", "no"), wt("phy2", "no") + 0.3)
        A.txt(ctx, "NO CLEAR LINK", cx - 190, cy + 70, 62, GREEN, a * nl)
        A.txt(ctx, "Swain et al., 2020 (review)", cx - 190, cy + 130, 30, GREY, a * nl, bold=False, shadow=False)
    if wt("phy3", "straight,") <= t < T["phy4"][0]:
        lab = "STRAIGHT ✓" if t < wt("phy3", "slouched:") else "SLOUCHED ✓"
        A.txt(ctx, lab, cx - 190, cy - 60, 70, GREEN, 1)
    if hrs > 0:   # clock
        x, y, r = cx - 190, cy - 40, 120
        ctx.arc(x, y, r, 0, 2 * math.pi); A.rgba(ctx, (0.95, 0.95, 0.97), hrs); ctx.fill_preserve(); A.rgba(ctx, RED, hrs); ctx.set_line_width(10); ctx.stroke()
        a1 = (t - wt("phy4", "hours.")) * 8
        for ang, L, w in ((a1, 90, 8), (a1 / 12, 60, 12)):
            ctx.move_to(x, y); ctx.line_to(x + L * math.sin(ang), y - L * math.cos(ang)); A.rgba(ctx, INK, hrs); ctx.set_line_width(w); ctx.stroke()
        A.txt(ctx, "HOURS STILL", x, y + r + 70, 52, RED, hrs)


def chair(ctx, x, foot, s):
    ctx.save(); ctx.translate(x, foot); ctx.scale(s, s)
    for lx in (-110, 110):
        ctx.rectangle(lx - 10, -300, 20, 300); A.rgba(ctx, (0.45, 0.32, 0.22)); ctx.fill()
    rrect(ctx, -150, -320, 300, 34, 10); A.rgba(ctx, (0.58, 0.42, 0.28)); ctx.fill_preserve(); A.rgba(ctx, INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    px, pf, psc = K.pos("pat", k)
    moving = t >= wt("phy5", "keep")
    if not moving: chair(ctx, px, pf, psc)
    kw = dict(anchor=(0, -400), arm_up=0.15)
    if not moving:
        kw["squat"] = 0.75; kw["bend"] = 0.12 if t < T["phy1"][0] else 0.0
        if t < T["phy1"][0]: kw["bend"] = 0.0
    else:
        kw["legs"] = run_legs(t, 0.6, f=1.6)
    kw["expr"] = "worried" if t < wt("phy2", "no") else "happy"
    if T["pat2"][0] <= t < T["phy5"][0]: kw["expr"] = "worried"
    K.characters(ctx, t, k, kw)
    K.monitor(ctx, t, k, content, (p(t, wt("phy3", "strong,"), wt("phy3", "strong,") + 0.4) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3)), 0.4 * p(t, wt("phy4", "hours."), wt("phy4", "hours.") + 0.4) * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["BAD", "POSTURE"], 1, y=420, size=120)
        caption(ctx, ["RUINS", "YOUR", "BACK?"], 2, y=545, size=110)
    C.stamp(ctx, t, T["pat2"][0], "MYTH", wt("phy5", "keep"), y=400, col=GREEN)
    C.slam_word(ctx, "KEEP MOVING", t, wt("phy5", "keep"), GREEN, 140, 430, hold=TOTAL - wt("phy5", "keep") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
