import sys, math, random
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/back")
from duokit import *
import spine as SP
duo.POSTER = False
D = "/home/claude/v2/taller_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0] + 0.5, T0["phy1"][1] + 0.25), (T0["phy5"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL


def shrink(t):
    if t < T["phy3"][0]: return 0.0
    if t < T["phy4"][0]: return p(t, wt("phy3", "squeezed,"), T["phy3"][1])
    return 1 - p(t, wt("phy4", "soak"), T["phy4"][1] + 0.2)


def night(t):
    return p(t, T["phy4"][0], T["phy4"][0] + 0.4) * (1 - p(t, T["phy5"][0], T["phy5"][0] + 0.4))


def content(ctx, t, cx, cy, sc):
    s = shrink(t); n = night(t)
    lie = ss(p(t, T["phy4"][0], T["phy4"][0] + 0.8)) * (1 - ss(p(t, T["phy5"][0], T["phy5"][0] + 0.6)))
    st = {"flex": 0.0, "ds": 1 - 0.3 * s, "disc_glow": p(t, wt("phy2", "discs,"), wt("phy2", "discs,") + 0.3)}
    ctx.save(); ctx.translate(cx + 120, cy + 20); ctx.rotate(-lie * math.pi / 2); ctx.scale(0.5, 0.5)
    SP.spine(ctx, t, st, {})
    _, _, dc = SP.chain(0.0, st["ds"])
    pts = [ctx.user_to_device(d[0], d[1]) for d in dc]
    ctx.restore()
    mode = "out" if T["phy3"][0] <= t < T["phy4"][0] else ("in" if T["phy4"][0] <= t < T["phy5"][0] else None)
    if mode:
        a = p(t, wt("phy3", "squeezed,") if mode == "out" else wt("phy4", "soak"), (wt("phy3", "squeezed,") if mode == "out" else wt("phy4", "soak")) + 0.3)
        dev = ctx.get_matrix(); ctx.save(); ctx.identity_matrix()
        for j, (x, y) in enumerate(pts):
            r = random.Random(j)
            for i in range(8):
                ph = (t * 0.6 + r.random()) % 1.0; u = ph if mode == "out" else 1 - ph
                side = 1 if i % 2 else -1
                dx = side * (40 + 120 * u) * sc; dy = r.uniform(-15, 15) * sc
                al = a * math.sin(math.pi * ph)
                g = cairo.RadialGradient(x + dx, y + dy, 1, x + dx, y + dy, 16 * sc)
                g.add_color_stop_rgba(0, 0.7, 0.9, 1, al); g.add_color_stop_rgba(1, 0.3, 0.7, 1, 0)
                ctx.set_source(g); ctx.arc(x + dx, y + dy, 16 * sc, 0, 2 * math.pi); ctx.fill()
        ctx.restore()
    # sun / moon
    x0, y0 = 160, 360
    if t >= T["phy3"][0] and n < 1:
        C.glow_blob(ctx, x0, y0, 90, YEL, 1 - n); ctx.arc(x0, y0, 34, 0, 2 * math.pi); A.rgba(ctx, YEL, 1 - n); ctx.fill()
    if n > 0:
        ctx.save(); ctx.arc(x0, y0, 36, 0, 2 * math.pi); ctx.arc_negative(x0 + 18, y0 - 10, 30, 2 * math.pi, 0)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); A.rgba(ctx, (0.85, 0.9, 1.0), n); ctx.fill(); ctx.restore()


def ruler(ctx, t, k):
    a = 1 - k
    if a <= 0: return
    x = 560; top = 700; bot = 1700
    ctx.move_to(x, top); ctx.line_to(x, bot); A.rgba(ctx, INK, 0.6 * a); ctx.set_line_width(5); ctx.stroke()
    for i in range(0, 41):
        y = bot - i * 25
        ctx.move_to(x, y); ctx.line_to(x - (26 if i % 4 == 0 else 12), y); A.rgba(ctx, INK, 0.5 * a); ctx.set_line_width(3); ctx.stroke()
    hy = 1700 - (712 + 190) * 1.05 + 10 * p(t, 0.6, 1.4) * (1 - p(t, K.TB1, TOTAL))
    ctx.move_to(170, hy); ctx.line_to(x + 10, hy); ctx.set_dash([12, 8]); A.rgba(ctx, RED, a); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    ruler(ctx, t, k)
    expr = "worried" if t < T["phy1"][0] else ("happy" if t > T["phy5"][0] - 0.2 else "worried")
    if T["phy2"][0] < t < T["phy5"][0]: expr = "happy" if (t - T["phy2"][0]) % 6 > 3 else "worried"
    K.characters(ctx, t, k, dict(expr=expr, arm_up=0.9 if t >= T["pat2"][0] else 0.2, anchor=(0, -300)))
    K.monitor(ctx, t, k, content, (0, 0, night(t)))
    if t < K.TX0 - 0.2:
        caption(ctx, ["TALLER", "IN", "THE"], -1, y=420, size=110)
        caption(ctx, ["MORNING?"], 0, y=550, size=130)
    C.slam_word(ctx, "WATER CUSHIONS", t, wt("phy2", "water"), CYAN, 96, 1180 - 760, hold=T["phy2"][1] - wt("phy2", "water") + 0.2, rot=0)
    C.slam_word(ctx, "+1–2 CM", t, wt("phy5", "one"), YEL, 160, 430, hold=T["pat2"][1] - wt("phy5", "one"), rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
