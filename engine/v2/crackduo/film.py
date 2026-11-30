import sys, math, importlib.util
sys.path.insert(0, "/home/claude/v2"); sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/v2/mascot")
import numpy as np, soundfile as sf, cairo
import common as C
from common import W, H, kf, ss, mix, p, eo, eio, clamp, YEL, RED, WHITE, GREY, CYAN, GREEN, d2r
import anim2 as A
import knee_flex as L
import duo
from draw import caption, INK

_spec = importlib.util.spec_from_file_location("kcfilm", "/home/claude/v2/kneecap/film.py")
KC = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(KC)

D = "/home/claude/v2/crackduo"
TL = C.Timeline(D + "/timeline.json"); T = TL.T; TOTAL = TL.total
WHO = {s["id"]: s.get("who") for s in TL.segs}
TCRACK = T["crack"][0] + 0.05
TPOP = T["pop"][0] + 0.05
TX0, TX1 = T["phy1"][0] + 0.5, T["phy1"][1] + 0.15          # transition to the explain layout
TB0, TB1 = T["phy5"][1] + 0.05, T["pat3"][0] + 0.2           # back to the big scene

vo, vsr = sf.read(D + "/vo_raw.wav")
if vo.ndim > 1: vo = vo.mean(1)
ENV = np.abs(vo)


def mouth(t, who):
    for s in TL.segs:
        if s.get("who") == who and s["t0"] <= t <= s["t1"]:
            i = int(t * vsr); v = ENV[i:i + vsr // 30].mean() * 9
            return min(1.0, v)
    return None


def speaking(t, who):
    return any(s.get("who") == who and s["t0"] - 0.05 <= t <= s["t1"] + 0.1 for s in TL.segs)


def blink(t, ph):
    return ((t + ph) % 3.3) < 0.12


# ---------- layouts ----------
LA = {"pat": (330, 1700, 1.05), "phy": (830, 1700, 1.05)}
LB = {"pat": (215, 1890, 0.58), "phy": (865, 1890, 0.64)}


def layout_k(t):
    return eio(p(t, TX0, TX1)) * (1 - eio(p(t, TB0, TB1)))


def pos(who, k):
    a, b = LA[who], LB[who]
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def squat_amt(t):
    # intro squat: down to the crack, slowly up while asking
    if t < TX0:
        return kf(t, [(0.25, 0.0), (TCRACK, 1.0), (TCRACK + 0.25, 0.85), (T["pat2"][1] + 0.3, 0.0)], f=ss)
    if t > TB1 - 0.2:   # happy squats at the end, loop back to standing
        ph = (t - TB1) / (TOTAL - 0.3 - TB1)
        return 0.0 if ph >= 1 else 0.9 * math.sin(math.pi * min(1, ph * 2)) ** 2
    return 0.0


def pat_expr(t):
    if TCRACK <= t < TCRACK + 0.7: return "hurt"
    if t < TX1: return "worried"
    if T["phy4"][0] + 0.8 <= t < T["phy5"][0] or t >= TB0: return "happy"
    return "worried"


# ---------- knee monitor ----------
PANEL = (60, 270, 960, 800)


def knee_theta(t):
    return 50 - 42 * math.cos((t - TX1) * 1.6)


def monitor(ctx, t, k):
    if k <= 0: return
    x, y, w, h = PANEL
    kx, ky = duo.person.knee if hasattr(duo.person, "knee") else (330, 1500)
    ctx.save()
    sc = 0.2 + 0.8 * eo(k)
    cx, cy = x + w / 2, y + h / 2
    ctx.translate(PK[0] + (cx - PK[0]) * eo(k), PK[1] + (cy - PK[1]) * eo(k)); ctx.scale(sc, sc); ctx.translate(-cx, -cy)
    from anim import rrect
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 46); A.rgba(ctx, (0.12, 0.14, 0.18)); ctx.fill()
    rrect(ctx, x, y, w, h, 36); ctx.save(); ctx.clip()
    red = p(t, T["phy5"][0], T["phy5"][0] + 0.3) * (1 - p(t, TB0 - 0.2, TB0))
    grn = p(t, TL.wt("phy4", "harmless."), TL.wt("phy4", "harmless.") + 0.3) * (1 - p(t, T["phy5"][0], T["phy5"][0] + 0.3))
    g = cairo.LinearGradient(0, y, 0, y + h)
    top = mix(mix((0.06, 0.09, 0.16), (0.04, 0.16, 0.12), grn), (0.18, 0.05, 0.06), red)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, 0.02, 0.03, 0.06)
    ctx.set_source(g); ctx.paint()
    th = knee_theta(t)
    ctx.save(); ctx.translate(cx + 20, cy - 60); ctx.scale(0.55, 0.55)
    L.knee_lateral(ctx, th, glow=0.0)
    ang = (90 + th) * d2r
    jp = (L.R * math.cos(ang), L.R * math.sin(ang))
    fl = p(t, TL.wt("phy2", "fluid."), TL.wt("phy2", "fluid.") + 0.4) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.4))
    if fl > 0:   # synovial fluid glow in the joint
        C.glow_blob(ctx, jp[0], jp[1] - 20, 260, CYAN, 0.55 * fl)
    # gas bubbles forming, then popping
    bub = p(t, TL.wt("phy2", "bubble"), TL.wt("phy2", "bubble") + 0.3)
    if bub > 0 and t < TPOP + 0.6:
        grow = 1 if t >= TPOP else 0.4 + 0.6 * p(t, TL.wt("phy2", "bubble"), TPOP)
        if t < TPOP:
            for i, (ox, oy, r) in enumerate(((-40, -40, 48), (45, -10, 34), (5, 30, 26))):
                rr = r * grow * (1 + 0.08 * math.sin(t * 9 + i))
                ctx.arc(jp[0] + ox, jp[1] + oy - 10, rr, 0, 2 * math.pi)
                A.rgba(ctx, (0.85, 0.95, 1.0), 0.85 * bub); ctx.set_line_width(5); ctx.stroke_preserve()
                A.rgba(ctx, (0.85, 0.95, 1.0), 0.25 * bub); ctx.fill()
        else:
            q = p(t, TPOP, TPOP + 0.45)
            for rr, al in ((60 + 260 * q, 1 - q), (30 + 160 * q, (1 - q) * 0.7)):
                ctx.arc(jp[0], jp[1] - 10, rr, 0, 2 * math.pi); A.rgba(ctx, WHITE, al); ctx.set_line_width(10); ctx.stroke()
    # tendon sliding over bone
    td = p(t, TL.wt("phy3", "tendon"), TL.wt("phy3", "tendon") + 0.3) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3))
    if td > 0:
        c_, (tx, ty), prox, distal, tub, pt = KC.patella_geo(th)
        for lw, al in ((70, 0.2), (30, 0.5)):
            ctx.move_to(128, -380); ctx.line_to(*prox); ctx.move_to(*distal); ctx.line_to(*tub)
            A.rgba(ctx, YEL, al * td); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if grn > 0:
        L.femur_artic(ctx); A.rgba(ctx, GREEN, 0.9 * grn); ctx.set_line_width(16); ctx.stroke()
    if red > 0:
        C.glow_blob(ctx, jp[0], jp[1], 300, RED, red * (0.6 + 0.4 * math.sin(t * 7)))
    ctx.restore()
    ctx.restore()
    rrect(ctx, x, y, w, h, 36); A.rgba(ctx, mix(CYAN, GREEN, grn), 0.8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


PK = (330, 1500)


def render(t):
    global PK
    k = layout_k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    shake = 0
    for te, amp in ((TCRACK, 14), (TPOP, 8)):
        if te < t < te + 0.5: shake += amp * math.exp(-(t - te) * 9) * math.sin(t * 95)
    ctx.save(); ctx.translate(shake, shake * 0.4)
    duo.room(ctx)
    # patient
    px, pf, psc = pos("pat", k)
    ctx.save(); ctx.translate(px, pf); ctx.scale(psc, psc)
    duo.person(ctx, 0, -712, expr=pat_expr(t), bandage=True, squat=squat_amt(t),
               arm_up=0.15 + 0.08 * math.sin(t * 3) + (0.7 if t >= T["pat3"][0] and pat_expr(t) == "happy" and t < T["pat3"][1] else 0),
               mouth=mouth(t, "pat"), blink=blink(t, 0), bob=5 * math.sin(t * 2 * math.pi * 0.9), **duo.PAT)
    kn = duo.person.knee
    PK = ctx.user_to_device(*kn)
    ctx.restore()
    if TCRACK <= t < TCRACK + 0.8:   # red pulse on the knee
        a = 1 - p(t, TCRACK, TCRACK + 0.8)
        C.glow_blob(ctx, PK[0], PK[1], 160, RED, a)
        ctx.arc(PK[0], PK[1], 40 + 200 * p(t, TCRACK, TCRACK + 0.5), 0, 2 * math.pi); A.rgba(ctx, RED, a); ctx.set_line_width(8); ctx.stroke()
    # physio
    fx, ff, fsc = pos("phy", k)
    talking = speaking(t, "phy")
    point = 1.0 if (talking and (TX0 - 0.6 < t < TB0)) else (0.9 if T["phy6"][0] - 0.1 < t else 0.3)
    ctx.save(); ctx.translate(fx, ff); ctx.scale(fsc, fsc)
    duo.person(ctx, 0, -712, expr="happy", physio=True, flip=True, arm_up=point,
               mouth=mouth(t, "phy") if talking else 0.0, blink=blink(t, 1.4),
               bob=4 * math.sin(t * 2 * math.pi * 0.8 + 1), **duo.PHY)
    ctx.restore()
    monitor(ctx, t, k)
    ctx.restore()
    # ---- text ----
    C.slam_word(ctx, "CRACK!", t, TCRACK, RED, 200, 430, hold=0.75)
    C.slam_word(ctx, "POP!", t, TPOP, WHITE, 190, 640, hold=0.5)
    C.stamp(ctx, t, TL.wt("phy4", "harmless."), "HARMLESS", T["phy4"][1] + 0.2, y=380, col=GREEN)
    C.stamp(ctx, t, TL.wt("phy5", "get"), "GET IT CHECKED", T["phy5"][1] + 0.3, y=380, col=RED)
    C.slam_word(ctx, "KEEP SQUATTING", t, T["phy6"][0], GREEN, 110, 430, hold=TOTAL - T["phy6"][0] - 0.25, rot=0)
    # captions
    cy = 1180 if 0.5 < k else 1520
    for s in TL.segs:
        if not s["words"] or not (s["t0"] - 0.05 <= t <= s["t1"] + 0.25): continue
        ws = s["words"]
        wi = max(0, max([i for i, w in enumerate(ws) if w["t0"] <= t] or [0]))
        chunk = []; start = 0
        for i in range(0, len(ws), 4):
            if i <= wi < i + 4: chunk = ws[i:i + 4]; start = i
        caption(ctx, [w["w"].upper() for w in chunk], wi - start, y=cy, size=92)
    if TB0 - 0.3 < t < TB0:
        pass
    return surf


BLUR = [(TX0, TX1), (TB0, TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
