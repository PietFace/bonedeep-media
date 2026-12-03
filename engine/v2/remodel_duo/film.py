import sys, math, random
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
from draw import ell
duo.POSTER = False
D = "/home/claude/v2/remodel_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0] + 0.6, T0["phy1"][1] + 0.25), (T0["phy4"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
R = random.Random(7)
NODES = []
while len(NODES) < 70:
    x, y = R.uniform(-380, 380), R.uniform(-280, 280)
    if all(math.dist((x, y), q) > 62 for q in NODES): NODES.append((x, y))
EDGES = []
for i, a in enumerate(NODES):
    ds = sorted(((math.dist(a, b), j) for j, b in enumerate(NODES) if j != i))[:3]
    for d, j in ds:
        if d < 140 and (j, i) not in EDGES: EDGES.append((i, j))
PIT = (-60, 20)       # resorption pit centre


def oc_pos(t):        # osteoclast wanders over the pit
    u = p(t, wt("phy2", "osteoclasts"), T["phy3"][0])
    return (PIT[0] - 150 + 260 * u, PIT[1] - 60 + 60 * math.sin(u * 5))


def edge_state(t, mid):
    """0 = old bone, 'gone', or new bone amount"""
    d = math.dist(mid, PIT)
    if d > 190: return ("old", 1.0)
    eat = p(t, wt("phy2", "dissolve") - 0.6 + d / 400, wt("phy2", "dissolve") + 0.2 + d / 400)
    build = p(t, wt("phy3", "build") + d / 300, wt("phy3", "build") + 0.8 + d / 300)
    if build > 0: return ("new", build)
    return ("old", 1 - eat)


def content(ctx, t, cx, cy, sc):
    la = 1 - p(t, T["phy4"][0], T["phy4"][0] + 0.4)
    if la > 0:
        ctx.save(); ctx.translate(cx, cy + 40)
        ctx.push_group()
        for i, j in EDGES:
            a, b = NODES[i], NODES[j]; mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            kind, amt = edge_state(t, mid)
            if amt <= 0.02: continue
            col = BONE if kind == "old" else (0.55, 1.0, 0.7)
            if kind == "old": col = (0.86, 0.80, 0.66)
            for lw, cc in ((26 * amt + 6, (0.25, 0.22, 0.18)), (26 * amt, col)):
                ctx.move_to(*a); ctx.line_to(*b); A.rgba(ctx, cc); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        # osteoclast (purple, multi-nucleated)
        oa = p(t, wt("phy2", "osteoclasts"), wt("phy2", "osteoclasts") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.4))
        if oa > 0:
            x, y = oc_pos(t)
            ell(ctx, x, y, 90 + 6 * math.sin(t * 6), 60); A.rgba(ctx, (0.62, 0.35, 0.85), 0.9 * oa); ctx.fill_preserve(); A.rgba(ctx, INK, oa); ctx.set_line_width(5); ctx.stroke()
            for k in range(4):
                ctx.arc(x - 45 + k * 30, y - 5 + 8 * (k % 2), 10, 0, 2 * math.pi); A.rgba(ctx, (0.3, 0.12, 0.45), oa); ctx.fill()
        # osteoblasts (green, small cells lining new bone)
        ba = p(t, wt("phy3", "osteoblasts"), wt("phy3", "osteoblasts") + 0.3)
        if ba > 0:
            for k in range(6):
                a = k / 6 * 2 * math.pi + t * 0.6
                x, y = PIT[0] + 150 * math.cos(a), PIT[1] + 110 * math.sin(a)
                ctx.arc(x, y, 24, 0, 2 * math.pi); A.rgba(ctx, (0.2, 0.75, 0.45), 0.95 * ba); ctx.fill_preserve(); A.rgba(ctx, INK, ba); ctx.set_line_width(4); ctx.stroke()
                ctx.arc(x, y, 8, 0, 2 * math.pi); A.rgba(ctx, (0.05, 0.35, 0.2), ba); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(la)
        ctx.restore()
        l1 = p(t, wt("phy2", "osteoclasts"), wt("phy2", "osteoclasts") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
        A.txt(ctx, "OSTEOCLAST: breaks down", cx, cy - 280, 50, (0.8, 0.6, 1.0), l1 * la)
        l2 = p(t, wt("phy3", "osteoblasts"), wt("phy3", "osteoblasts") + 0.3)
        A.txt(ctx, "OSTEOBLASTS: build up", cx, cy - 280, 50, (0.45, 1.0, 0.65), l2 * la)
    a4 = p(t, T["phy4"][0] + 0.2, T["phy4"][0] + 0.6)
    if a4 > 0:
        yrs = 10 * p(t, wt("phy4", "every"), wt("phy4", "new.") - 0.2)
        if t < wt("phy4", "every"): yrs = 0
        new = min(1.0, yrs / 10)
        sk = cx + 200
        ctx.push_group(); duo.skeleton(ctx, sk, cy + 370, 0.62); ctx.pop_group_to_source(); ctx.paint_with_alpha(a4)
        if new > 0:   # green "new bone" fills the skeleton from the feet up
            ctx.save(); ctx.rectangle(sk - 200, cy + 380 - 560 * new, 400, 560 * new); ctx.clip()
            ctx.push_group(); duo.skeleton(ctx, sk, cy + 370, 0.62); g = ctx.pop_group()
            ctx.set_source_rgba(0.35, 0.95, 0.55, 0.65 * a4); ctx.mask(g); ctx.restore()
        A.txt(ctx, "~10%", cx - 220, cy - 140, 140, YEL, a4)
        A.txt(ctx, "PER YEAR", cx - 220, cy - 60, 54, WHITE, a4)
        if yrs > 0:
            A.txt(ctx, f"YEAR {int(yrs)}", cx - 220, cy + 120, 80, (0.45, 1.0, 0.65), a4)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    expr = "happy" if t >= T["pat2"][0] else ("worried" if t > T["phy1"][0] else "happy")
    kw = dict(expr=expr, anchor=(0, -330), arm_up=0.15)
    if T["pat2"][0] <= t < T["phy5"][0]: kw["hand"] = (170, -720); kw["hand2"] = (-170, -720)
    if t >= wt("phy5", "keep"): kw["legs"] = run_legs(t, 0.8)
    K.characters(ctx, t, k, kw)
    K.monitor(ctx, t, k, content, (p(t, wt("phy3", "osteoblasts"), wt("phy3", "osteoblasts") + 0.3) * 0.6 * (1 - p(t, K.TB0, K.TB0 + 0.2)), 0, 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["YOU", "GET", "A", "NEW"], 3, y=420, size=110)
        caption(ctx, ["SKELETON", "EVERY", "~10", "YEARS"], 2, y=545, size=96)
    C.stamp(ctx, t, wt("phy1", "not"), "NOT DEAD STONE", T["phy1"][1], y=400, col=YEL)
    C.stamp(ctx, t, wt("phy4", "new.") - 0.2, "ALL NEW", T["phy4"][1] + 0.2, y=400, col=GREEN)
    C.slam_word(ctx, "MERRY CHRISTMAS!", t, wt("pat2", "merry"), RED, 104, 430, hold=T["pat2"][1] - wt("pat2", "merry") + 0.1, rot=0)
    C.slam_word(ctx, "LOAD = STRONGER", t, wt("phy5", "stronger."), GREEN, 110, 430, hold=TOTAL - wt("phy5", "stronger.") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
