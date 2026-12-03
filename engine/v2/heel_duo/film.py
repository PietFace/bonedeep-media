import sys, math
sys.path.insert(0, "/home/claude/v2/mascot")
from auto import *
duo.POSTER = False
D = "/home/claude/v2/heel_duo"
K = Duo(D, (999, 999), (999, 999))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
S = 1.18; FEET = 1800; PATX = 330
C1 = (T["cnt1"][0], T["pat2"][0] - 0.1); N1 = 12
C2 = (T["cnt2"][0], T["pat3"][0] - 0.1); N2 = 25


def phys_x(t):
    return kf(t, [(0.0, 1300), (1.3, 800), (TOTAL - 0.9, 800), (TOTAL - 0.05, 1300)], f=ss)


def reps(t):
    """(rise amount, count, which set)"""
    for (a, b), N, s in ((C1, N1, 1), (C2, N2, 2)):
        if a <= t < b:
            u = (t - a) / (b - a) * N
            if s == 1: u = N * ((t - a) / (b - a)) ** 1.25     # slowing down
            return 0.5 - 0.5 * math.cos(u * 2 * math.pi), int(u) + 1 if u % 1 > 0.5 else int(u), s
    return 0.0, None, None


def one_leg(t):
    return (wt("phy1", "foot,") <= t < T["pat2"][1]) or (T["cnt2"][0] - 0.4 <= t < T["pat3"][1] + 0.3)


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    rise, n, sset = reps(t)
    kw = {"rise": rise}
    if one_leg(t):
        kw["legs"] = {-45: (-20, -110, 20, -170, 0)}
        kw["hand"] = (170, -600)
    if t < wt("pat1", "easy!") + 0.4: expr = "happy"
    elif t < T["phy3"][0]: expr = "hurt" if T["pat2"][0] <= t < T["pat2"][1] + 0.3 else "worried"
    else: expr = "happy"
    ctx.save(); ctx.translate(PATX, FEET); ctx.scale(S, S)
    duo.person.legpts = {}
    duo.person(ctx, 0, -712, expr=expr, mouth=K.mouth(t, "pat"), blink=((t % 3.3) < 0.12), bob=3 * math.sin(t * 5), **kw, **duo.PAT)
    lp = dict(duo.person.legpts); hip, kn, ank = lp[45]
    calf = ctx.user_to_device((kn[0] + ank[0]) / 2, (kn[1] + ank[1]) / 2)
    ctx.restore()
    burn = p(t, C1[1] - 1.2, C1[1]) * (1 - p(t, T["phy2"][0] + 0.5, T["phy2"][0] + 1.0))
    if burn > 0: C.glow_blob(ctx, calf[0], calf[1], 120, RED, burn * (0.6 + 0.4 * math.sin(t * 9)))
    strong = p(t, wt("phy3", "strong"), wt("phy3", "strong") + 0.4) * (1 - p(t, wt("phy3", "so"), wt("phy3", "so") + 0.4))
    if strong > 0: C.glow_blob(ctx, calf[0], calf[1], 120, GREEN, strong)
    fx = phys_x(t); talking = K.speaking(t, "phy")
    walking = t < 1.3 or t > TOTAL - 0.9
    ctx.save(); ctx.translate(fx, FEET); ctx.scale(S, S)
    duo.person(ctx, 0, -712, expr="happy", physio=True, flip=True, arm_up=1.0 if talking else 0.3,
               legs=run_legs(t, 0.6 if walking else 0, f=2.2), mouth=K.mouth(t, "phy") if talking else 0.0,
               blink=(((t + 1.4) % 3.3) < 0.12), bob=4 * math.sin(t * 2 * math.pi * 0.8 + 1), **duo.PHY)
    ctx.restore()
    # rep counter
    show = (C1[0] <= t < T["phy2"][1]) or (C2[0] <= t < T["pat3"][1] + 0.4)
    if show:
        if n is None: n = N1 if t < C2[0] else N2
        n = max(1, n)
        target = 25
        col = GREEN if n >= target else (RED if (t >= C1[1] and t < C2[0]) else YEL)
        cx, cy = W / 2, 440
        ctx.arc(cx, cy, 120, 0, 2 * math.pi); A.rgba(ctx, (0.08, 0.1, 0.15), 0.92); ctx.fill()
        ctx.arc(cx, cy - 2, 112, -math.pi / 2, -math.pi / 2 + 2 * math.pi * min(n, target) / target)
        A.rgba(ctx, col, 1); ctx.set_line_width(14); ctx.stroke()
        A.txt(ctx, str(n), cx, cy + 34, 110, col, 1, shadow=False)
        if not (C1[1] <= t < C2[0] or n >= 25): A.txt(ctx, "/ 25 REPS", cx, cy + 165, 44, INK, 1, shadow=False)
        A.txt(ctx, "fast-forward" if t < C2[0] else "6 weeks later · fast-forward", cx, 275, 30, INK, 0.7, bold=False, shadow=False)
    if t < T["cnt1"][0]:
        caption(ctx, ["HOW", "MANY", "CAN"], -1, y=400, size=110)
        caption(ctx, ["YOU", "DO?"], 1, y=520, size=130)
    C.stamp(ctx, t, wt("phy2", "twenty-five."), "AIM: ~25", T["phy2"][1] + 0.3, y=625, col=YEL)
    C.slam_word(ctx, "PROTECTS YOUR ACHILLES", t, wt("phy3", "protect"), GREEN, 76, 440, hold=wt("phy3", "so") - wt("phy3", "protect"), rot=0)
    C.slam_word(ctx, "SLOW CALF RAISES", t, wt("phy3", "slow"), GREEN, 96, 440, hold=T["phy3"][1] - wt("phy3", "slow") + 0.2, rot=0)
    C.stamp(ctx, t, T["pat3"][0], "PASSED", T["pat3"][1] + 0.4, y=625, col=GREEN)
    C.slam_word(ctx, "COMMENT YOUR SCORE", t, T["phy4"][0], YEL, 84, 440, hold=TOTAL - T["phy4"][0] - 0.1, rot=0)
    for s in K.TL.segs:
        if not s["words"] or not (s["t0"] - 0.05 <= t <= s["t1"] + 0.25): continue
        ws = s["words"]; wi = max([i for i, w_ in enumerate(ws) if w_["t0"] <= t] or [0])
        chunk = ws[(wi // 4) * 4:(wi // 4) * 4 + 4]
        caption(ctx, [w_["w"].upper() for w_ in chunk], wi % 4, y=760, size=80)
    return surf


BLUR = []
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
