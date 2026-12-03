import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
duo.POSTER = False
D = "/home/claude/v2/bones_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] - 1.2), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
BONE = (0.97, 0.94, 0.86)


def hand_bones():
    b = []
    for r, y in ((0, 0), (1, -38)):           # 8 carpals
        for i in range(4):
            b.append(("o", -54 + i * 36, y, 17))
    fx = [-120, -50, 0, 50, 100]; ang = [-0.75, -0.18, 0, 0.16, 0.34]
    lens = [(70, 55, 40), (95, 60, 40, 30), (100, 66, 44, 30), (95, 62, 40, 28), (80, 48, 32, 24)]
    for f in range(5):                        # metacarpals + phalanges (thumb: 1 + 2)
        x, y = (fx[f] * 0.55, -60) if f else (-70, -30)
        a = ang[f]
        segs = lens[f] if f else lens[0]
        for j, L in enumerate(segs):
            x1, y1 = x + L * math.sin(a), y - L * math.cos(a)
            b.append(("l", x, y, x1, y1, 22 - 3 * j)); x, y = x1 + 8 * math.sin(a), y1 - 8 * math.cos(a)
    return b      # 8 + 3 + 4*4 = 27


def foot_bones():
    b = [("o", 0, 120, 44), ("o", 0, 60, 30), ("o", -26, 18, 18), ("o", 34, 22, 20),   # calcaneus, talus, navicular, cuboid
         ("o", -46, -18, 13), ("o", -18, -22, 13), ("o", 10, -20, 13)]               # 3 cuneiforms = 7 tarsals
    xs = [-48, -20, 6, 30, 52]
    lens = [(80, 40, 34), (78, 30, 22, 18), (74, 28, 20, 16), (68, 26, 18, 14), (60, 22, 16, 12)]
    for f in range(5):
        x, y = xs[f], -36; a = -0.12 + 0.07 * f
        for j, L in enumerate(lens[f]):
            x1, y1 = x + L * math.sin(a), y - L * math.cos(a)
            b.append(("l", x, y, x1, y1, (26 if f == 0 else 18) - 3 * j)); x, y = x1 + 6 * math.sin(a), y1 - 6 * math.cos(a)
    return b      # 7 + 3 + 4*4 = 26


HB, FB = hand_bones(), foot_bones()
assert len(HB) == 27 and len(FB) == 26


def draw_bones(ctx, bones, n, col=BONE):
    for k, bn in enumerate(bones[:n]):
        if bn[0] == "o":
            _, x, y, r = bn; ctx.arc(x, y, r, 0, 2 * math.pi)
            A.rgba(ctx, col); ctx.fill_preserve(); A.rgba(ctx, INK); ctx.set_line_width(4); ctx.stroke()
        else:
            _, x0, y0, x1, y1, w = bn
            for lw, cc in ((w + 8, INK), (w, col)):
                ctx.move_to(x0, y0); ctx.line_to(x1, y1); A.rgba(ctx, cc); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def content(ctx, t, cx, cy, sc):
    # phase 1: whole skeleton + 206
    a1 = 1 - p(t, T["phy2"][0] - 0.2, T["phy2"][0] + 0.2)
    a4 = p(t, T["phy4"][0], T["phy4"][0] + 0.4)
    if a1 > 0 or a4 > 0:
        a = max(a1, a4)
        ctx.push_group()
        duo.skeleton(ctx, cx + (180 if a4 > 0 else 120), cy + 360, 0.62, hands=a4, feet=a4)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if a1 > 0:
        n = int(206 * eo(p(t, T["phy1"][0], wt("phy1", "six.") + 0.3)))
        A.txt(ctx, str(n), cx - 200, cy - 20, 200, YEL, a1)
        A.txt(ctx, "BONES", cx - 200, cy + 70, 60, WHITE, a1)
    # phase 2: hands
    a2 = p(t, T["phy2"][0], T["phy2"][0] + 0.3) * (1 - p(t, T["phy3"][0] - 0.1, T["phy3"][0] + 0.2))
    if a2 > 0:
        u = p(t, T["phy2"][0] + 0.1, T["phy2"][1] - 0.3); n = int(27 * u)
        for sx_, fl in ((cx - 190, 1), (cx + 190, -1)):
            ctx.save(); ctx.translate(sx_, cy + 230); ctx.scale(1.1 * fl, 1.1); ctx.push_group(); draw_bones(ctx, HB, n); ctx.pop_group_to_source(); ctx.paint_with_alpha(a2); ctx.restore()
        A.txt(ctx, str(2 * n), cx, cy - 250, 140, YEL, a2)
        A.txt(ctx, "IN YOUR HANDS", cx, cy - 175, 46, WHITE, a2)
    # phase 3: feet
    a3 = p(t, T["phy3"][0], T["phy3"][0] + 0.3) * (1 - p(t, T["phy4"][0] - 0.1, T["phy4"][0] + 0.2))
    if a3 > 0:
        u = p(t, T["phy3"][0] + 0.1, T["phy3"][1]); n = int(26 * u)
        for sx_, fl in ((cx - 170, -1), (cx + 170, 1)):
            ctx.save(); ctx.translate(sx_, cy + 170); ctx.scale(1.2 * fl, 1.2); ctx.push_group(); draw_bones(ctx, FB, n); ctx.pop_group_to_source(); ctx.paint_with_alpha(a3); ctx.restore()
        A.txt(ctx, str(2 * n), cx, cy - 250, 140, (0.3, 1.0, 0.6), a3)
        A.txt(ctx, "IN YOUR FEET", cx, cy - 175, 46, WHITE, a3)
    # phase 4: 106 / 206
    if a4 > 0:
        u = eo(p(t, wt("phy4", "half"), wt("phy4", "half") + 0.8))
        x0, y0, R = cx - 220, cy - 30, 150
        ctx.arc(x0, y0, R, 0, 2 * math.pi); A.rgba(ctx, (0.25, 0.28, 0.35), a4); ctx.fill()
        if u > 0:
            ctx.move_to(x0, y0); ctx.arc(x0, y0, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (106 / 206) * u); ctx.close_path()
            A.rgba(ctx, YEL, a4); ctx.fill()
        A.txt(ctx, "106", x0, y0 + 30, 90, INK if u > 0.6 else WHITE, a4, shadow=False)
        A.txt(ctx, "OF 206", x0, y0 + R + 60, 52, WHITE, a4)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    expr = "worried" if t < T["phy1"][0] else "happy"
    if T["pat2"][0] <= t < T["pat2"][1] + 0.3: expr = "hurt"
    K.characters(ctx, t, k, dict(expr=expr, anchor=(0, -330), arm_up=0.9 if T["pat2"][0] <= t < T["phy5"][0] else 0.15))
    K.monitor(ctx, t, k, content, (0, 0, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["HALF", "YOUR", "BONES"], 0, y=420, size=120)
        caption(ctx, ["ARE", "HIDING", "HERE"], 2, y=545, size=110)
    C.stamp(ctx, t, wt("phy4", "half"), "MORE THAN HALF", T["phy4"][1] + 0.2, y=400, col=YEL)
    C.slam_word(ctx, "FOLLOW FOR MORE", t, wt("phy5", "follow"), YEL, 110, 430, hold=TOTAL - wt("phy5", "follow") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
