import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/back")
from duokit import *
import spine as SP
duo.POSTER = False
D = "/home/claude/v2/back_duo"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.25), (T0["phy5"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
TLOCK = wt("pat1", "locked")


def bend(t):
    if t < K.TX1:
        return kf(t, [(0.0, 0.0), (wt("pat1", "down,") + 0.2, 1.0), (TLOCK, 1.0), (TLOCK + 0.4, 0.7)], f=ss)
    if t > K.TB1 - 0.2:
        u = (t - K.TB1) / (TOTAL - K.TB1)
        return kf(u, [(0, 0), (0.35, 0.8), (0.7, 0.0), (1, 0.0)], f=ss)
    return 0.0


def content(ctx, t, cx, cy, sc):
    st = {"flex": 0.25}
    st["align"] = p(t, wt("phy2", "right"), wt("phy2", "right") + 0.4) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    st["all_glow"] = p(t, wt("phy2", "vertebrae"), wt("phy2", "vertebrae") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    sp = p(t, wt("phy3", "strained,"), wt("phy3", "strained,") + 0.3) * (1 - p(t, T["phy4"][0] + 1.0, T["phy4"][0] + 1.6))
    st["spasm"] = sp; st["lig"] = sp * p(t, wt("phy3", "muscle"), wt("phy3", "muscle") + 0.3)
    st["green"] = p(t, T["phy4"][0] + 1.0, T["phy4"][0] + 1.6) * (1 - p(t, T["phy5"][0], T["phy5"][0] + 0.3))
    if st["green"] > 0: st["all_glow"] = st["green"] * 0.6
    st["nerve"] = p(t, T["phy5"][0], T["phy5"][0] + 0.4)
    ctx.save(); ctx.translate(cx + 170, cy + 40); ctx.rotate(-0.12); ctx.scale(0.58, 0.58)
    SP.spine(ctx, t, st, {})
    ctx.restore()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    shake = 12 * math.exp(-(t - TLOCK) * 9) * math.sin(t * 95) if TLOCK < t < TLOCK + 0.5 else 0
    ctx.save(); ctx.translate(shake, 0)
    duo.room(ctx)
    b = bend(t)
    if t < K.TX1: expr = "hurt" if TLOCK <= t < TLOCK + 1.0 else ("worried" if t > TLOCK else "happy")
    elif t < T["phy4"][0] + 1.0: expr = "worried"
    elif t < T["phy5"][0]: expr = "happy"
    elif t < K.TB0: expr = "worried"
    else: expr = "happy"
    K.characters(ctx, t, k, dict(expr=expr, squat=0.35 * b, bend=0.55 * b, box=True if t < K.TX1 else None, anchor=(0, -330),
                                 arm_up=0.9 if t >= T["phy6"][0] else 0.2))
    grn = p(t, T["phy4"][0] + 1.0, T["phy4"][0] + 1.6) * (1 - p(t, T["phy5"][0], T["phy5"][0] + 0.3))
    red = p(t, T["phy5"][0], T["phy5"][0] + 0.3) * (1 - p(t, K.TB0, K.TB0 + 0.2)) + 0.5 * p(t, wt("phy3", "strained,"), wt("phy3", "strained,") + 0.3) * (1 - p(t, T["phy4"][0] + 1.0, T["phy4"][0] + 1.6))
    K.monitor(ctx, t, k, content, (grn, min(1, red), 0))
    ctx.restore()
    if TLOCK <= t < TLOCK + 0.9:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 200, RED, 1 - p(t, TLOCK, TLOCK + 0.9))
    if t < K.TX0 - 0.2:
        caption(ctx, ["BACK", "LOCKED", "UP?"], 1, y=420, size=110)
        caption(ctx, ["DID", "SOMETHING", "SLIP?"], 2, y=540, size=100)
    C.stamp(ctx, t, wt("phy2", "nothing"), "NOTHING SLIPPED", T["phy2"][1] + 0.2, y=400, col=GREEN)
    C.slam_word(ctx, "MUSCLE SPASM", t, wt("phy3", "tense"), RED, 100, 430, hold=T["phy3"][1] - wt("phy3", "tense") + 0.2, rot=0)
    C.slam_word(ctx, "PAIN ≠ DAMAGE", t, wt("phy4", "not"), GREEN, 100, 430, hold=T["phy4"][1] - wt("phy4", "not") + 0.2, rot=0)
    C.stamp(ctx, t, wt("phy5", "get"), "GET HELP NOW", T["phy5"][1] + 0.2, y=400, col=RED)
    C.slam_word(ctx, "KEEP MOVING", t, T["phy6"][0], GREEN, 140, 430, hold=TOTAL - T["phy6"][0] - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
