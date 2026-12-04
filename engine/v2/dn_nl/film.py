import sys, math, random
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
duo.POSTER = False
D = "/home/claude/v2/dn_nl"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.2), (T0["phy7"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
ACT = (0.95, 0.45, 0.45); MYO = (0.45, 0.65, 1.0); ZC = (0.9, 0.9, 0.95)
ATPC = (1.0, 0.85, 0.2); PAINC = (0.75, 0.4, 1.0)
TN = wt("phy6", "naald")          # needle in
TTW = wt("phy6", "schokt")        # twitch
TREL = T["phy7"][0]               # release


def sarcomere(ctx, cx, cy, L0, h, c, phase, locked=0.0, glow=0.0, alpha=1.0):
    """one sarcomere. c = contraction 0..1 (1 = fully shortened). heads cycle with phase."""
    L = L0 * (1 - 0.32 * c)
    zl, zr = cx - L / 2, cx + L / 2
    al = L0 * 0.40; ml = L0 * 0.56
    ys_a = [cy - h * 0.5, cy, cy + h * 0.5]
    ys_m = [cy - h * 0.25, cy + h * 0.25]
    ctx.save(); ctx.push_group()
    for y in ys_a:   # actin from both Z lines
        for x0, x1 in ((zl, zl + al), (zr, zr - al)):
            ctx.move_to(x0, y); ctx.line_to(x1, y); A.rgba(ctx, ACT); ctx.set_line_width(7); ctx.stroke()
    for y in ys_m:   # myosin with heads
        ctx.move_to(cx - ml / 2, y); ctx.line_to(cx + ml / 2, y); A.rgba(ctx, MYO); ctx.set_line_width(15); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        for side in (-1, 1):
            for i in range(5):
                hx = cx + side * (ml * 0.12 + i * ml * 0.075)
                for dy in (-1, 1):
                    st = 0.5 + 0.5 * math.sin(phase * 2 * math.pi + i * 1.3 + (dy > 0)) if locked < 0.5 else 0.15
                    ang = (0.9 - 0.7 * st) * side
                    tx = hx + side * 14 * math.sin(abs(ang)) ; ty = y + dy * (h * 0.25 - 6)
                    ctx.move_to(hx, y + dy * 6); ctx.line_to(tx + side * 10 * (1 - st), ty)
                    col = RED if locked > 0.5 else MYO
                    A.rgba(ctx, col); ctx.set_line_width(5); ctx.stroke()
                    ctx.arc(tx + side * 10 * (1 - st), ty, 5, 0, 2 * math.pi); ctx.fill()
    for x in (zl, zr):  # Z discs
        ctx.move_to(x, cy - h * 0.62); ctx.line_to(x, cy + h * 0.62); A.rgba(ctx, ZC); ctx.set_line_width(9); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()
    if glow > 0: C.glow_blob(ctx, cx, cy, L * 0.7, RED, glow)
    return zl, zr


def fiber_row(ctx, t, cx, cy, L0, h, knot, phase, locked, alpha):
    """7 sarcomeres in series; the middle 3 shortened by 'knot', the outer ones stretched."""
    n = 7; cs = []
    for i in range(n):
        d = abs(i - 3)
        cs.append(knot * (1.0 if d <= 1 else -0.6))
    Ls = [L0 * (1 - 0.32 * c) for c in cs]
    x = cx - sum(Ls) / 2
    for i, c in enumerate(cs):
        sarcomere(ctx, x + Ls[i] / 2, cy, L0, h, c, phase, locked if abs(i - 3) <= 1 else 0, alpha=alpha)
        x += Ls[i]


def dots(ctx, t, n, seed, col, cx, cy, w, h, a, r=9, drift=(0, 0)):
    if a <= 0: return
    R = random.Random(seed)
    for i in range(n):
        x0, y0, ph = R.uniform(-w / 2, w / 2), R.uniform(-h / 2, h / 2), R.uniform(0, 6.28)
        x = cx + ((x0 + drift[0] * t + w / 2) % w) - w / 2 + 8 * math.sin(t * 2 + ph)
        y = cy + y0 + drift[1] * t + 8 * math.cos(t * 1.7 + ph)
        g = cairo.RadialGradient(x, y, 1, x, y, r * 1.8)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
        ctx.set_source(g); ctx.arc(x, y, r * 1.8, 0, 2 * math.pi); ctx.fill()


def content(ctx, t, cx, cy, sc):
    # --- phase 1+2: one big sarcomere, cycling, then ATP release
    a1 = 1 - p(t, T["phy4"][0] - 0.2, T["phy4"][0] + 0.3)
    if a1 > 0:
        cyc = 0.5 - 0.5 * math.cos((t - T["phy2"][0]) * 2 * math.pi / 2.2)
        sarcomere(ctx, cx, cy + 30, 760, 260, cyc, t * 1.6, alpha=a1)
        lab = p(t, wt("phy2", "myosine"), wt("phy2", "myosine") + 0.3)
        A.txt(ctx, "SARCOMEER", cx, cy - 260, 64, WHITE, a1 * p(t, wt("phy2", "sarcomeren."), wt("phy2", "sarcomeren.") + 0.3))
        A.txt(ctx, "MYOSINE", cx, cy + 230, 46, MYO, a1 * lab)
        A.txt(ctx, "ACTINE", cx - 260, cy + 230, 46, ACT, a1 * p(t, wt("phy2", "actine,"), wt("phy2", "actine,") + 0.3))
        A.txt(ctx, "Z-LIJN", cx + 300, cy + 230, 40, ZC, a1 * p(t, wt("phy2", "actine,"), wt("phy2", "actine,") + 0.3))
        atp = p(t, wt("phy3", "energie"), wt("phy3", "energie") + 0.5)
        dots(ctx, t, 16, 3, ATPC, cx, cy + 30, 700, 260, a1 * atp, r=10)
        if atp > 0: A.txt(ctx, "ATP = LOSLATEN", cx, cy - 190, 50, ATPC, a1 * p(t, wt("phy3", "ATP."), wt("phy3", "ATP.") + 0.3))
    # --- phase 3-7: fiber row with trigger point
    a2 = p(t, T["phy4"][0] - 0.1, T["phy4"][0] + 0.4)
    if a2 > 0:
        knot = p(t, wt("phy4", "aangespannen."), wt("phy4", "aangespannen.") + 0.8) * (1 - eio(p(t, TREL, TREL + 1.5)))
        if t < wt("phy4", "aangespannen."): knot = 0.15 * p(t, wt("phy4", "groepje"), wt("phy4", "aangespannen."))
        locked = 1.0 if (wt("phy5", "laat") <= t < TREL + 0.5) else 0.0
        tw = math.exp(-(t - TTW) * 6) * math.sin((t - TTW) * 60) if TTW <= t < TTW + 0.8 else 0
        ry = cy + 90 + 18 * tw
        # capillary above
        sq = knot
        ctx.save()
        top = cy - 160
        ctx.move_to(cx - 420, top - 40); ctx.line_to(cx - 120, top - 40); ctx.curve_to(cx - 60, top - 40 + 34 * sq, cx + 60, top - 40 + 34 * sq, cx + 120, top - 40); ctx.line_to(cx + 420, top - 40)
        ctx.move_to(cx - 420, top + 40); ctx.line_to(cx - 120, top + 40); ctx.curve_to(cx - 60, top + 40 - 34 * sq, cx + 60, top + 40 - 34 * sq, cx + 120, top + 40); ctx.line_to(cx + 420, top + 40)
        A.rgba(ctx, (0.85, 0.25, 0.3), a2); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
        flow = (1 - 0.85 * sq)
        dots(ctx, t, int(4 + 14 * flow), 9, (1.0, 0.3, 0.3), cx, top, 820, 50, a2 * 0.9, r=9, drift=(160 * flow, 0))
        A.txt(ctx, "BLOEDVAATJE", cx - 300, top - 70, 34, (1.0, 0.5, 0.5), a2)
        fiber_row(ctx, t, cx, ry, 240, 150, knot, t * 1.2, locked, a2)
        # ATP in the fibre: fewer when knot is tight
        dots(ctx, t, int(14 * (1 - 0.85 * knot)), 21, ATPC, cx, ry, 800, 170, a2 * 0.9, r=8)
        cyl0 = p(t, wt("phy5", "vicieuze"), wt("phy5", "vicieuze") + 0.3) * (1 - p(t, wt("phy5", "stapelen"), wt("phy5", "stapelen") + 0.3))
        if wt("phy4", "triggerpoint") <= t < T["phy5"][1] and cyl0 < 0.5:
            A.txt(ctx, "TRIGGERPOINT", cx, cy + 300, 56, RED, a2 * p(t, wt("phy4", "aangespannen."), wt("phy4", "aangespannen.") + 0.3))
        # pain substances + nerve ending
        pain = p(t, wt("phy5", "stoffen"), wt("phy5", "stoffen") + 0.8) * (1 - p(t, wt("phy7", "pijnstoffen."), wt("phy7", "pijnstoffen.") + 1.0))
        dots(ctx, t, 18, 33, PAINC, cx, ry + 40, 360, 220, a2 * pain, r=11)
        if pain > 0:
            ctx.move_to(cx + 440, cy + 330); ctx.curve_to(cx + 300, cy + 300, cx + 250, cy + 220, cx + 150, cy + 200)
            A.rgba(ctx, YEL, a2 * pain * (0.5 + 0.5 * math.sin(t * 10))); ctx.set_line_width(9); ctx.stroke()
            A.txt(ctx, "PIJN", cx + 380, cy + 280, 50, YEL, a2 * pain)
        # cycle label
        cyl = p(t, wt("phy5", "vicieuze"), wt("phy5", "vicieuze") + 0.3) * (1 - p(t, wt("phy5", "stapelen"), wt("phy5", "stapelen") + 0.3))
        if cyl > 0:
            A.txt(ctx, "KNOOP → MINDER BLOED → MINDER ATP → KNOOP", cx, cy + 300, 36, WHITE, a2 * cyl)
        # needle
        nd = p(t, TN - 0.2, TN + 0.5) * (1 - p(t, TREL + 1.0, TREL + 1.6))
        if nd > 0:
            tip = (cx + 10, ry - 20 + 140 * (1 - eo(p(t, TN - 0.2, TN + 0.5))) * 0 - 0)
            ln = 700
            y0 = ry - 40 - (1 - eo(p(t, TN - 0.2, TN + 0.5))) * 520
            ctx.move_to(cx + 10 + 0.35 * ln, y0 - ln); ctx.line_to(cx + 10, y0)
            A.rgba(ctx, (0.85, 0.88, 0.92), nd); ctx.set_line_width(7); ctx.stroke()
            ctx.move_to(cx + 10 + 0.35 * ln, y0 - ln); ctx.line_to(cx + 10 + 0.35 * (ln - 120), y0 - ln + 120)
            A.rgba(ctx, (0.3, 0.75, 0.95), nd); ctx.set_line_width(22); ctx.stroke()
        if TTW <= t < TTW + 0.6:
            C.glow_blob(ctx, cx, ry, 300, YEL, 1 - p(t, TTW, TTW + 0.6))
            A.txt(ctx, "TWITCH!", cx, cy - 250, 90, YEL, 1 - p(t, TTW + 0.3, TTW + 0.6))


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    shake = 10 * math.exp(-(t - TTW) * 7) * math.sin(t * 80) if TTW <= t < TTW + 0.6 else 0
    ctx.save(); ctx.translate(shake, 0)
    duo.room(ctx)
    kw = dict(anchor=(-105, -540), arm_up=0.15)
    if t < T["phy1"][0]:
        kw["expr"] = "hurt"; kw["hand"] = (-90, -560)     # hand on the sore shoulder
    else:
        kw["expr"] = "worried" if t < TREL else "happy"
    if t >= T["pat2"][0]:
        kw["arm_up"] = 0.5 + 0.4 * math.sin(t * 3)
    K.characters(ctx, t, k, kw)
    if t < T["phy1"][0]:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 130, RED, 0.8 * (0.6 + 0.4 * math.sin(t * 8)))
    green = p(t, TREL + 0.3, TREL + 1.0) * (1 - p(t, K.TB0, K.TB0 + 0.2))
    red = 0.4 * p(t, wt("phy5", "laat"), wt("phy5", "laat") + 0.4) * (1 - p(t, TREL, TREL + 0.6))
    K.monitor(ctx, t, k, content, (green, red, 0))
    ctx.restore()
    if t < K.TX0 - 0.2:
        caption(ctx, ["DRY", "NEEDLING:"], 0, y=410, size=120)
        caption(ctx, ["WAT", "GEBEURT", "ER", "IN"], 1, y=535, size=92)
        caption(ctx, ["JE", "SPIER?"], 1, y=640, size=110)
    C.stamp(ctx, t, wt("phy5", "laat"), "VAST", wt("phy5", "vicieuze"), y=400, col=RED)
    C.stamp(ctx, t, TREL + 0.4, "LOS", T["phy7"][1] + 0.2, y=400, col=GREEN)
    C.slam_word(ctx, "THEORIE", t, wt("phy8", "theorie,"), YEL, 150, 430, hold=wt("phy8", "maar") - wt("phy8", "theorie,") - 0.1, rot=0)
    C.slam_word(ctx, "MINDER PIJN", t, wt("phy8", "pijn"), GREEN, 140, 430, hold=TOTAL - wt("phy8", "pijn") - 0.2, rot=0)
    if t >= wt("phy8", "theorie,"):
        A.txt(ctx, "Simons, 2004 · Shah et al., 2008", W / 2, 330, 30, INK, 0.8, bold=False, shadow=False)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
