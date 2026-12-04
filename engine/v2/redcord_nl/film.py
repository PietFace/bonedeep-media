import sys, math
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/v2/back")
from auto import *
from draw import ell
import spine as SP
duo.POSTER = False
D = "/home/claude/v2/redcord_nl"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.2), (T0["phy6"][1] + 0.05, T0["pat2"][0] + 0.25))
K.PHYSTYLE = duo.AM
T, wt, TOTAL = K.T, K.wt, K.TOTAL
CORD = (0.85, 0.12, 0.15)


def deep_muscles(ctx, fr, on, late, t):
    """small segmental muscles between neighbouring vertebrae (multifidus-like)"""
    col = tuple(GREY[i] * late + (0.95, 0.3, 0.3)[i] * (1 - late) for i in range(3)) if late > 0 else (0.95, 0.3, 0.3)
    for i in range(len(fr) - 1):
        a = SP.to_world(fr[i], (-215, -20)); b = SP.to_world(fr[i + 1], (-200, 50))
        for lw, cc in ((34, INK), (24, col)):
            ctx.move_to(*a); ctx.line_to(*b); A.rgba(ctx, cc, on); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    return SP.to_world(fr[2], (-210, 15))


def spine_scene(ctx, t, cx, cy, a):
    big = p(t, wt("phy2", "grote"), wt("phy2", "grote") + 0.3)
    small = p(t, wt("phy2", "kleine,"), wt("phy2", "kleine,") + 0.3)
    late = p(t, wt("phy3", "later"), wt("phy3", "later") + 0.6)
    over = p(t, wt("phy3", "grote"), wt("phy3", "grote") + 0.5)
    st = {"flex": 0.1 * math.sin(t * 1.2), "spasm": over}
    an = {}
    ctx.save(); ctx.push_group()
    ctx.translate(cx + 250, cy + 60); ctx.rotate(-0.12); ctx.scale(0.5, 0.5)
    fr = SP.spine(ctx, t, st, an)
    dm = deep_muscles(ctx, fr, small, late, t)
    dmd = ctx.user_to_device(*dm)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    mus = an.get("muscle", (cx, cy))
    if big > 0 and over <= 0:
        C.glow_blob(ctx, mus[0], mus[1], 160, YEL, a * big * (1 - small) * 0.8)
    if small > 0 and late <= 0:
        C.glow_blob(ctx, dmd[0], dmd[1], 110, GREEN, a * small * (0.6 + 0.4 * math.sin(t * 6)))
    A.txt(ctx, "GROTE SPIEREN", cx - 250 - 20, cy - 200, 48, YEL if over <= 0 else RED, a * big)
    A.txt(ctx, "kracht", cx - 250 - 20, cy - 148, 40, WHITE, a * big * (1 - over))
    A.txt(ctx, "werken te hard!", cx - 250 - 20, cy - 148, 40, RED, a * over)
    A.txt(ctx, "KLEINE DIEPE", cx - 250 - 20, cy + 120, 48, GREEN if late <= 0 else GREY, a * small)
    A.txt(ctx, "SPIERTJES", cx - 250 - 20, cy + 172, 48, GREEN if late <= 0 else GREY, a * small)
    A.txt(ctx, "stevig op hun plek", cx - 250 - 20, cy + 222, 36, WHITE, a * small * (1 - late))
    A.txt(ctx, "te laat / te zwak", cx - 250 - 20, cy + 222, 36, GREY, a * late)


def sling_scene(ctx, t, cx, cy, a):
    """patient lying on his back, feet in a sling, doing a pelvic lift; ropes wobble"""
    lift = 0.5 - 0.5 * math.cos((t - T["phy4"][0]) * 2 * math.pi / 2.6)
    wob = math.sin(t * 7) * 0.035 + math.sin(t * 4.3) * 0.02
    heavy = p(t, wt("phy5", "zwaarder."), wt("phy5", "zwaarder.") + 0.5)
    band = p(t, wt("phy5", "elastiek"), wt("phy5", "elastiek") + 0.4) * (1 - p(t, wt("phy5", "makkelijk?"), wt("phy5", "makkelijk?") + 0.4))
    ctx.save(); ctx.push_group()
    top = cy - 330; floor = cy + 270
    ctx.rectangle(cx - 450, top - 20, 900, 22); A.rgba(ctx, (0.6, 0.62, 0.66)); ctx.fill()        # ceiling rail
    rrect(ctx, cx - 430, floor, 800, 26, 12); A.rgba(ctx, (0.3, 0.45, 0.6)); ctx.fill()            # mat
    Sx, Sy = cx - 200, floor - 50
    ang = -math.pi / 2 - (0.16 + 0.12 * heavy) * lift + wob
    ctx.save(); ctx.translate(Sx, Sy); ctx.rotate(ang); ctx.scale(0.7, 0.7); ctx.translate(0, 542)
    duo.person(ctx, 0, -712, expr="worried" if (heavy > 0.5 and lift > 0.6) else "happy", blink=False, **duo.PAT)
    feet = ctx.user_to_device(0, -20); hip = ctx.user_to_device(0, -380)
    ctx.restore()
    anc = (feet[0] - 10, top)
    for dx in (-22, 22):   # two ropes to the sling
        ctx.move_to(anc[0] + dx, anc[1]); ctx.curve_to(anc[0] + dx, anc[1] + 120, feet[0] + dx + 20 * wob * 10, feet[1] - 120, feet[0] + dx, feet[1] - 30)
        A.rgba(ctx, CORD); ctx.set_line_width(9); ctx.stroke()
    rrect(ctx, feet[0] - 45, feet[1] - 35, 90, 40, 14); A.rgba(ctx, (0.15, 0.15, 0.18)); ctx.fill()  # sling
    if band > 0:   # bungee helping at the pelvis
        ctx.move_to(hip[0], top); ctx.line_to(hip[0], hip[1] - 20); ctx.set_dash([14, 8])
        A.rgba(ctx, (1.0, 0.45, 0.1), band); ctx.set_line_width(12); ctx.stroke(); ctx.set_dash([])
        A.txt(ctx, "ELASTIEK = HULP", hip[0] - 10, top + 80, 40, (1.0, 0.6, 0.2), band)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    wb = p(t, wt("phy4", "wiebelig."), wt("phy4", "wiebelig.") + 0.3) * (1 - p(t, T["phy5"][0], T["phy5"][0] + 0.3))
    if wb > 0:
        for s_ in (-1, 1):
            ctx.move_to(feet[0] + s_ * 70, feet[1] - 60); ctx.line_to(feet[0] + s_ * 110, feet[1] - 60)
            A.rgba(ctx, YEL, a * wb); ctx.set_line_width(8); ctx.stroke()
        A.txt(ctx, "WIEBELIG", cx - 150, cy - 240, 60, YEL, a * wb)
    on = p(t, wt("phy4", "kleine"), wt("phy4", "kleine") + 0.4) * (1 - p(t, T["phy5"][0], T["phy5"][0] + 0.3))
    if on > 0:
        C.glow_blob(ctx, hip[0] - 40, hip[1] + 30, 130, GREEN, a * on * (0.6 + 0.4 * math.sin(t * 6)))
        A.txt(ctx, "KLEINE SPIERTJES: AAN!", cx - 60, cy - 240, 52, GREEN, a * on)
    if heavy > 0:
        A.txt(ctx, "ZWAARDER", cx - 150, cy - 240, 64, RED, a * heavy)


def meter(ctx, t, cx, cy, a):
    A.txt(ctx, "HET GOEDE PUNT", cx, cy - 250, 60, WHITE, a)
    x0, x1, y = cx - 380, cx + 380, cy + 20
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgb(0, 0.4, 0.6, 0.9); g.add_color_stop_rgb(0.62, GREEN[0], GREEN[1], GREEN[2]); g.add_color_stop_rgb(0.8, GREEN[0], GREEN[1], GREEN[2]); g.add_color_stop_rgb(1, RED[0], RED[1], RED[2])
    rrect(ctx, x0, y - 30, x1 - x0, 60, 30); ctx.set_source(g); ctx.save(); ctx.push_group(); rrect(ctx, x0, y - 30, x1 - x0, 60, 30); ctx.set_source(g); ctx.fill(); ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    A.txt(ctx, "te makkelijk", x0 + 120, y + 90, 36, WHITE, a)
    A.txt(ctx, "pijn", x1 - 60, y + 90, 36, RED, a)
    A.txt(ctx, "net zwaar genoeg", cx + 150, y - 60, 40, GREEN, a * p(t, wt("phy6", "zwaar"), wt("phy6", "zwaar") + 0.3))
    u = kf(t, [(T["phy6"][0], 0.1), (T["phy6"][0] + 1.2, 0.95), (T["phy6"][0] + 2.0, 0.55), (T["phy6"][0] + 2.6, 0.72)], f=ss)
    xx = x0 + (x1 - x0) * u
    ctx.move_to(xx, y - 55); ctx.line_to(xx - 18, y - 85); ctx.line_to(xx + 18, y - 85); ctx.close_path(); A.rgba(ctx, WHITE, a); ctx.fill()
    if t > T["phy6"][0] + 2.6: A.txt(ctx, "✓", xx, y + 170, 110, GREEN, a)


def content(ctx, t, cx, cy, sc):
    a1 = 1 - p(t, T["phy4"][0] - 0.2, T["phy4"][0] + 0.3)
    if a1 > 0: spine_scene(ctx, t, cx, cy, a1)
    a2 = p(t, T["phy4"][0] - 0.2, T["phy4"][0] + 0.3) * (1 - p(t, T["phy6"][0] - 0.2, T["phy6"][0] + 0.2))
    if a2 > 0: sling_scene(ctx, t, cx, cy, a2)
    a3 = p(t, T["phy6"][0] - 0.2, T["phy6"][0] + 0.2)
    if a3 > 0: meter(ctx, t, cx, cy, a3)


def cords(ctx, x, base, s, t):
    """two red cords with slings hanging next to the patient (opening shot)"""
    for dx in (-60, 60):
        sw = 10 * math.sin(t * 1.5 + dx)
        ctx.move_to(x + dx, 0); ctx.curve_to(x + dx, base * 0.4, x + dx + sw, base * 0.7, x + dx + sw, base)
        A.rgba(ctx, CORD); ctx.set_line_width(10 * s); ctx.stroke()
        rrect(ctx, x + dx + sw - 40 * s, base - 10, 80 * s, 36 * s, 12); A.rgba(ctx, (0.15, 0.15, 0.18)); ctx.fill()


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    ca = 1 - k
    if ca > 0.01:
        ctx.push_group(); cords(ctx, 560, 1300, 1.0, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(ca)
    expr = "worried" if t < T["phy1"][0] else "happy"
    if wt("phy3", "pijn,") <= t < T["phy4"][0]: expr = "worried"
    if T["pat2"][0] <= t < T["phy7"][0]: expr = "worried"
    K.characters(ctx, t, k, dict(expr=expr, anchor=(0, -330), arm_up=0.15))
    K.monitor(ctx, t, k, content, (0, 0.35 * p(t, wt("phy3", "grote"), wt("phy3", "grote") + 0.5) * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3)), 0))
    if t < K.TX0 - 0.2:
        caption(ctx, ["WAAROM", "IN", "DE"], -1, y=410, size=110)
        caption(ctx, ["TOUWEN?"], 0, y=535, size=140)
    C.slam_word(ctx, "TEAMWORK!", t, wt("phy7", "team"), GREEN, 150, 430, hold=TOTAL - wt("phy7", "team") - 0.2, rot=0)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
