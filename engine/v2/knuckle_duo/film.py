import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
duo.POSTER = False
D = "/home/claude/v2/knuckle_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
HB = hand_bones()
TCRACK = wt("phy3", "crack.")
TPATCRACK = 0.9


def bone(ctx, x0, x1, y, r, head_right):
    """phalanx drawn horizontally from x0 to x1 with rounded joint ends"""
    ctx.move_to(x0, y - r * 0.7); ctx.line_to(x1, y - r * 0.7); ctx.arc(x1, y, r * 0.7, -math.pi / 2, math.pi / 2)
    ctx.line_to(x0, y + r * 0.7); ctx.arc_negative(x0, y, r * 0.7, math.pi / 2, -math.pi / 2) if False else ctx.arc(x0, y, r * 0.7, math.pi / 2, 3 * math.pi / 2)
    ctx.close_path()
    g = cairo.LinearGradient(0, y - r, 0, y + r); g.add_color_stop_rgb(0, 0.98, 0.95, 0.86); g.add_color_stop_rgb(1, 0.82, 0.76, 0.62)
    ctx.set_source(g); ctx.fill_preserve(); A.rgba(ctx, (0.35, 0.3, 0.25)); ctx.set_line_width(4); ctx.stroke()


def content(ctx, t, cx, cy, sc):
    fa = 1 - p(t, T["phy4"][0], T["phy4"][0] + 0.4)
    if fa > 0:
        ctx.push_group()
        gap = 18 + 40 * eio(p(t, wt("phy2", "pull"), wt("phy2", "apart,") + 0.3))
        if t > TCRACK + 0.2: gap = kf(t, [(TCRACK + 0.2, 58), (TCRACK + 1.2, 30)])
        y = cy + 40
        # capsule + fluid
        ctx.save(); ctx.translate(cx, y)
        rrect(ctx, -190, -110, 380, 220, 100); A.rgba(ctx, (0.35, 0.65, 0.95), 0.35 * p(t, wt("phy2", "fluid."), wt("phy2", "fluid.") + 0.4) + 0.08); ctx.fill_preserve()
        A.rgba(ctx, (0.75, 0.85, 1.0), 0.7); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
        bone(ctx, cx - 400, cx - gap / 2 - 60, y, 120, True)
        bone(ctx, cx + gap / 2 + 60, cx + 400, y, 110, False)
        # pressure gauge text
        pd = p(t, wt("phy2", "pressure"), wt("phy2", "drops.") + 0.3) * (1 - p(t, TCRACK, TCRACK + 0.3))
        if pd > 0:
            A.txt(ctx, "PRESSURE ↓", cx, cy - 170, 60, YEL, pd)
        # bubble
        b = p(t, wt("phy3", "bubble"), wt("phy3", "bubble") + 0.15)
        if b > 0:
            r = 30 + 30 * b - 10 * p(t, TCRACK + 0.4, TCRACK + 2.0)
            g = cairo.RadialGradient(cx - 10, y - 10, 2, cx, y, r)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.95); g.add_color_stop_rgba(0.7, 0.75, 0.9, 1, 0.6); g.add_color_stop_rgba(1, 0.6, 0.8, 1, 0.2)
            ctx.set_source(g); ctx.arc(cx, y, r, 0, 2 * math.pi); ctx.fill()
        fl = p(t, TCRACK - 0.05, TCRACK) * (1 - p(t, TCRACK, TCRACK + 0.5))
        if fl > 0: C.glow_blob(ctx, cx, y, 260, YEL, fl)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(fa)
    a4 = p(t, T["phy4"][0] + 0.2, T["phy4"][0] + 0.6)
    if a4 > 0:
        A.txt(ctx, "60 YEARS", cx, cy - 250, 80, YEL, a4 * (1 - p(t, wt("phy4", "no") - 0.2, wt("phy4", "no"))))
        for x, fl, lab, t0 in ((cx - 210, 1, "CRACKED", wt("phy4", "one")), (cx + 210, -1, "NEVER", wt("phy4", "hand,"))):
            k = p(t, t0, t0 + 0.4)
            ctx.save(); ctx.translate(x, cy + 140); ctx.scale(1.05 * fl, 1.05); ctx.push_group(); draw_bones(ctx, HB, 27); ctx.pop_group_to_source(); ctx.paint_with_alpha(a4 * k); ctx.restore()
            A.txt(ctx, lab, x, cy + 230, 44, WHITE, a4 * k)
            ok = p(t, wt("phy4", "no"), wt("phy4", "no") + 0.3)
            if ok > 0: A.txt(ctx, "✓", x, cy - 120, 120, GREEN, a4 * ok)
        A.txt(ctx, "Unger, 1998", cx, cy + 300, 30, GREY, a4, bold=False, shadow=False)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    kw = dict(anchor=(0, -520), arm_up=0.15)
    crack_pose = t < T["phy1"][0] or t >= wt("phy5", "no")
    if crack_pose:   # hands together in front of the chest
        pull = 0.5 - 0.5 * math.cos(t * 2 * math.pi / 1.2) if t >= wt("phy5", "no") else kf(t, [(0, 0), (TPATCRACK - 0.2, 1), (TPATCRACK, 0)])
        kw["hand"] = (40 + 30 * pull, -520); kw["hand2"] = (-40 - 30 * pull, -520)
    expr = "happy" if t < wt("pat1", "grandma") else "worried"
    if t >= wt("phy4", "no"): expr = "happy"
    kw["expr"] = expr
    K.characters(ctx, t, k, kw)
    if TPATCRACK <= t < TPATCRACK + 0.4: C.glow_blob(ctx, K.PK[0], K.PK[1], 110, YEL, 1 - p(t, TPATCRACK, TPATCRACK + 0.4))
    K.monitor(ctx, t, k, content, (p(t, wt("phy4", "no"), wt("phy4", "no") + 0.3) * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["CRACKING", "KNUCKLES"], 1, y=420, size=110)
        caption(ctx, ["=", "ARTHRITIS?"], 1, y=545, size=120)
    C.stamp(ctx, t, TCRACK, "CRACK!", T["phy3"][1] + 0.2, y=400, col=YEL)
    C.stamp(ctx, t, wt("phy4", "no"), "NO ARTHRITIS", T["phy4"][1] + 0.2, y=400, col=GREEN)
    C.stamp(ctx, t, T["pat2"][0], "MYTH", TOTAL, y=400, col=GREEN)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
