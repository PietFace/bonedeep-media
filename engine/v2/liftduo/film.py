import sys, math
sys.path.insert(0, "/home/claude/v2"); sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/v2/back")
import numpy as np, soundfile as sf, cairo
import common as C
from common import W, H, kf, ss, mix, p, eo, eio, clamp, YEL, RED, WHITE, GREY, CYAN, GREEN, d2r
import anim2 as A
import spine as SP
import duo
duo.POSTER = False
from draw import caption, INK
from anim import rrect

D = "/home/claude/v2/liftduo"
TL = C.Timeline(D + "/timeline.json"); T = TL.T; TOTAL = TL.total
TX0, TX1 = T["phy1"][0], T["phy1"][1] + 0.25           # into the explain layout
TB0, TB1 = T["phy4"][1] + 0.05, T["pat2"][0] + 0.25     # back to the big scene

vo, vsr = sf.read(D + "/vo_raw.wav")
if vo.ndim > 1: vo = vo.mean(1)
ENV = np.abs(vo)


def mouth(t, who):
    for s in TL.segs:
        if s.get("who") == who and s["t0"] <= t <= s["t1"]:
            i = int(t * vsr); return min(1.0, ENV[i:i + vsr // 30].mean() * 9)
    return None


def speaking(t, who):
    return any(s.get("who") == who and s["t0"] - 0.05 <= t <= s["t1"] + 0.1 for s in TL.segs)


def blink(t, ph):
    return ((t + ph) % 3.3) < 0.12


LA = {"pat": (330, 1700, 1.05), "phy": (830, 1700, 1.05)}
LB = {"pat": (215, 1890, 0.58), "phy": (865, 1890, 0.64)}


def layout_k(t):
    return eio(p(t, TX0, TX1)) * (1 - eio(p(t, TB0, TB1)))


def pos(who, k):
    a, b = LA[who], LB[who]
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def lift(t):
    """bend amount of the patient (0 = upright holding box, 1 = bent down at the floor)"""
    if t < TX1:   # starts bent at the box, lifts it up, freezes halfway with the question
        return kf(t, [(0.0, 1.0), (0.6, 1.0), (1.4, 0.15), (2.2, 0.15), (TX1, 0.0)], f=ss)
    if t > TB1 - 0.3:   # happy lifts at the end, ending bent again = first frame (loop)
        u = (t - TB1) / (TOTAL - TB1)
        return kf(u, [(0.0, 0.0), (0.3, 1.0), (0.55, 0.0), (0.92, 0.0), (1.0, 1.0)], f=ss)
    return 0.0


def pat_expr(t):
    if t < TX1: return "worried"
    if t >= TB0: return "happy"
    if T["phy3"][0] + 1.5 <= t < T["phy4"][0]: return "happy"
    return "worried"


PANEL = (60, 270, 960, 800)
PK = (330, 1400)


def flex_at(t):
    if T["phy2"][0] <= t < T["phy3"][0] + 0.5:
        return kf(t, [(T["phy2"][0], 0.0), (TL.wt("phy2", "vertebra"), 1.0), (T["phy3"][0] + 0.5, 1.0)], f=ss)
    return 0.45 - 0.45 * math.cos((t - TX1) * 1.4)


def monitor(ctx, t, k):
    if k <= 0: return
    x, y, w, h = PANEL
    cx, cy = x + w / 2, y + h / 2
    ctx.save()
    sc = 0.2 + 0.8 * eo(k)
    ctx.translate(PK[0] + (cx - PK[0]) * eo(k), PK[1] + (cy - PK[1]) * eo(k)); ctx.scale(sc, sc); ctx.translate(-cx, -cy)
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 46); A.rgba(ctx, (0.12, 0.14, 0.18)); ctx.fill()
    rrect(ctx, x, y, w, h, 36); ctx.save(); ctx.clip()
    red = p(t, T["phy4"][0], T["phy4"][0] + 0.3) * (1 - p(t, TB0 - 0.2, TB0))
    grn = p(t, TL.wt("phy3", "no"), TL.wt("phy3", "no") + 0.3) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3))
    g = cairo.LinearGradient(0, y, 0, y + h)
    top = mix(mix((0.06, 0.09, 0.16), (0.04, 0.16, 0.12), grn), (0.18, 0.05, 0.06), red)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, 0.02, 0.03, 0.06)
    ctx.set_source(g); ctx.paint()
    st = {"flex": flex_at(t)}
    if T["phy2"][0] <= t < T["phy3"][0]:
        kk = (t - TL.wt("phy2", "every")) / 0.3
        st["hl"] = 4 - int(kk) if 0 <= kk < 5 else -1
        st["all_glow"] = 0.6 * p(t, TL.wt("phy2", "built"), TL.wt("phy2", "built") + 0.3) * (1 - p(t, TL.wt("phy2", "every"), TL.wt("phy2", "every") + 0.2))
    if grn > 0:
        st["green"] = grn; st["disc_glow"] = grn; st["all_glow"] = grn * 0.6
    if red > 0:
        st["spasm"] = 0.0
    anchors = {}
    ctx.save(); ctx.translate(cx + 170, cy + 40); ctx.rotate(-0.12); ctx.scale(0.58, 0.58)
    fr = SP.spine(ctx, t, st, anchors)
    tags = [ctx.user_to_device(f[0], f[1]) for f in fr]
    ctx.restore()
    dg = p(t, TL.wt("phy2", "tilts"), TL.wt("phy2", "tilts") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3))
    if dg > 0:
        ctx.save(); ctx.identity_matrix()
        for (dx, dy) in tags:
            A.txt(ctx, f"+{7 * st['flex']:.0f}°", dx + 130 * sc, dy + 12 * sc, 44 * sc, YEL, dg * eo(k))
        ctx.restore()
    if red > 0:
        C.glow_blob(ctx, cx, cy, 380, RED, red * 0.45 * (0.7 + 0.3 * math.sin(t * 6)))
    ctx.restore()
    rrect(ctx, x, y, w, h, 36); A.rgba(ctx, mix(CYAN, GREEN, grn), 0.8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def render(t):
    global PK
    k = layout_k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    px, pf, psc = pos("pat", k)
    b = lift(t)
    ctx.save(); ctx.translate(px, pf); ctx.scale(psc, psc)
    duo.person(ctx, 0, -712, expr=pat_expr(t), squat=0.35 * b, bend=0.55 * b, box=True,
               mouth=mouth(t, "pat"), blink=blink(t, 0), bob=4 * math.sin(t * 2 * math.pi * 0.9), **duo.PAT)
    PK = ctx.user_to_device(0, -320)
    ctx.restore()
    fx, ff, fsc = pos("phy", k)
    talking = speaking(t, "phy")
    point = 1.0 if (talking and TX0 - 0.3 < t < TB0) else (0.9 if t > T["phy5"][0] else 0.3)
    ctx.save(); ctx.translate(fx, ff); ctx.scale(fsc, fsc)
    duo.person(ctx, 0, -712, expr="happy", physio=True, flip=True, arm_up=point,
               mouth=mouth(t, "phy") if talking else 0.0, blink=blink(t, 1.4),
               bob=4 * math.sin(t * 2 * math.pi * 0.8 + 1), **duo.PHY)
    ctx.restore()
    monitor(ctx, t, k)
    # ---- text ----
    if t < TX0:   # the claim, big, from frame 1
        a = 1 - p(t, TX0 - 0.3, TX0)
        if a > 0.5: caption(ctx, ["\u201cNEVER", "LIFT", "WITH"], -1, y=420, size=100)
        if a > 0.5: caption(ctx, ["A", "BENT", "BACK!\u201d"], 1, y=540, size=110)
    C.stamp(ctx, t, TL.wt("phy3", "no"), "NO LINK", T["phy3"][1] + 0.2, y=420, col=GREEN)
    C.item_list(ctx, t, [("TOO HEAVY", TL.wt("phy4", "heavy,")), ("TOO OFTEN", TL.wt("phy4", "often,")),
                         ("NOT USED TO IT", TL.wt("phy4", "used"))], TB0, size=72, y0=420)
    C.stamp(ctx, t, T["pat2"][0], "MOSTLY MYTH", T["phy5"][0] + 0.3, y=420, col=RED)
    C.slam_word(ctx, "TRAIN YOUR BACK", t, TL.wt("phy5", "train"), GREEN, 104, 430, hold=TOTAL - TL.wt("phy5", "train") - 0.2, rot=0)
    cy = 1180 if 0.5 < k else 1520
    for s in TL.segs:
        if not s["words"] or not (s["t0"] - 0.05 <= t <= s["t1"] + 0.25): continue
        ws = s["words"]
        wi = max([i for i, w_ in enumerate(ws) if w_["t0"] <= t] or [0])
        chunk = ws[(wi // 4) * 4:(wi // 4) * 4 + 4]
        caption(ctx, [w_["w"].upper() for w_ in chunk], wi % 4, y=cy, size=92)
    return surf


BLUR = [(TX0, TX1), (TB0, TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
