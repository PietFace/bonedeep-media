import sys, math
sys.path.insert(0, "/home/claude/v2/mascot")
from auto import *
duo.POSTER = False
D = "/home/claude/v2/bal_duo"
K = Duo(D, (999, 999), (999, 999))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
S = 1.18; FEET = 1800; PATX = 330
C1 = (T["cnt1"][0], T["pat2"][0])          # fail after 7
C2 = (T["cnt2"][0], T["pat4"][0] - 0.1)     # success 10
FAIL = T["pat2"][0]


def phys_x(t):
    return kf(t, [(0.0, 1300), (1.3, 800), (TOTAL - 0.9, 800), (TOTAL - 0.05, 1300)], f=ss)


def walking(t):
    return t < 1.3 or t > TOTAL - 0.9


def one_leg(t):
    return (wt("phy1", "leg,") <= t < FAIL) or (wt("phy3", "brush") - 0.2 <= t < T["pat4"][1] + 0.2)


def count(t):
    if C1[0] <= t < FAIL + 1.2: return min(7, int(1 + 7 * (t - C1[0]) / (C1[1] - C1[0]))), False
    if C2[0] <= t < T["pat4"][1] + 0.5: return min(10, int(1 + 10 * (t - C2[0]) / (C2[1] - C2[0]))), True
    return None, None


def wobble(t):
    if wt("phy1", "leg,") <= t < FAIL:
        g = p(t, C1[0], FAIL)
        return (0.02 + 0.12 * g ** 2) * math.sin(t * (5 + 6 * g))
    if FAIL <= t < FAIL + 0.6:
        return 0.14 * math.exp(-(t - FAIL) * 6) * math.sin(t * 30)
    if one_leg(t): return 0.015 * math.sin(t * 4)
    return 0.0


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    kw = {}
    if one_leg(t):
        lift = min(1, (t - wt("phy1", "leg,")) * 3) if t < FAIL else min(1, (t - (wt("phy3", "brush") - 0.2)) * 3)
        kw["legs"] = {-45: (-20 * lift, -110 * lift, 20 * lift, -170 * lift, 0)}
        kw["hand"] = (170, -600); kw["hand2"] = (-170, -600)
    if t < wt("pat1", "easy!") + 0.4: expr = "happy"
    elif t < FAIL: expr = "worried"
    elif t < FAIL + 0.8: expr = "hurt"
    elif t < T["phy3"][0]: expr = "worried"
    else: expr = "happy"
    ctx.save(); ctx.translate(PATX, FEET); ctx.rotate(wobble(t)); ctx.scale(S, S)
    duo.person(ctx, 0, -712, expr=expr, mouth=K.mouth(t, "pat"), blink=((t % 3.3) < 0.12), bob=3 * math.sin(t * 5), **kw, **duo.PAT)
    ctx.restore()
    if FAIL <= t < FAIL + 0.6:
        C.glow_blob(ctx, PATX, FEET - 30, 150, RED, 1 - p(t, FAIL, FAIL + 0.6))
    fx = phys_x(t); talking = K.speaking(t, "phy")
    ctx.save(); ctx.translate(fx, FEET); ctx.scale(S, S)
    duo.person(ctx, 0, -712, expr="happy", physio=True, flip=True, arm_up=1.0 if talking else 0.3,
               legs=run_legs(t, 0.6 if walking(t) else 0, f=2.2), mouth=K.mouth(t, "phy") if talking else 0.0,
               blink=(((t + 1.4) % 3.3) < 0.12), bob=4 * math.sin(t * 2 * math.pi * 0.8 + 1), **duo.PHY)
    ctx.restore()
    # stopwatch
    n, ok = count(t)
    if n is not None:
        a = 1.0
        col = (GREEN if n >= 10 else YEL) if ok else (RED if t >= FAIL else YEL)
        cx, cy = W / 2, 440
        ctx.arc(cx, cy, 120, 0, 2 * math.pi); A.rgba(ctx, (0.08, 0.1, 0.15), 0.92); ctx.fill()
        ctx.arc(cx, cy - 2, 112, -math.pi / 2, -math.pi / 2 + 2 * math.pi * min(n, 10) / 10)
        A.rgba(ctx, col, 1); ctx.set_line_width(14); ctx.stroke()
        A.txt(ctx, str(n), cx, cy + 34, 110, col, a, shadow=False)
        if not ((not ok and t >= FAIL) or (ok and n >= 10)): A.txt(ctx, "/ 10 SEC", cx, cy + 165, 44, INK, a, shadow=False)
        if not ok and t >= FAIL: C.stamp(ctx, t, FAIL, "FAILED", FAIL + 1.2, y=625, col=RED)
        if ok and n >= 10: C.stamp(ctx, t, C2[1], "PASSED", T["pat4"][1] + 0.5, y=625, col=GREEN)
    if t < T["cnt1"][0]:
        caption(ctx, ["CAN", "YOU", "STAND"], -1, y=400, size=110)
        caption(ctx, ["10", "SECONDS?"], 0, y=520, size=130)
    C.slam_word(ctx, "~2x RISK OF DEATH", t, wt("phy2", "double"), RED, 96, 440, hold=T["phy2"][1] - wt("phy2", "double") + 0.3, rot=0)
    if wt("phy2", "large") <= t < T["pat3"][0]:
        A.txt(ctx, "Araujo et al., 2022 (BJSM) · ages 51–75", W / 2, 340, 36, INK, 0.9, bold=False, shadow=False)
    C.slam_word(ctx, "TRAINABLE", t, wt("phy3", "trainable."), GREEN, 140, 440, hold=wt("phy3", "brush") - wt("phy3", "trainable.") - 0.05, rot=0)
    C.slam_word(ctx, "BRUSH TEETH ON 1 LEG", t, wt("phy3", "brush"), YEL, 84, 440, hold=T["phy3"][1] - wt("phy3", "brush") + 0.2, rot=0)
    C.slam_word(ctx, "TRY IT!", t, T["phy4"][0], YEL, 170, 440, hold=TOTAL - T["phy4"][0] - 0.1, rot=0)
    for s in K.TL.segs:
        if not s["words"] or not (s["t0"] - 0.05 <= t <= s["t1"] + 0.25): continue
        ws = s["words"]; wi = max([i for i, w_ in enumerate(ws) if w_["t0"] <= t] or [0])
        chunk = ws[(wi // 4) * 4:(wi // 4) * 4 + 4]
        caption(ctx, [w_["w"].upper() for w_ in chunk], wi % 4, y=760, size=80)
    return surf


BLUR = []
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
