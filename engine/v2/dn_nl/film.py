import sys, math, random
sys.path.insert(0, "/home/claude/v2/mascot"); sys.path.insert(0, "/home/claude/short")
from auto import *
from draw import ell
duo.POSTER = False
D = "/home/claude/v2/dn_nl"
TL0 = C.Timeline(D + "/timeline.json"); T0 = TL0.T
K = Duo(D, (T0["phy1"][0], T0["phy1"][1] + 0.2), (T0["phy9"][1] + 0.05, T0["pat2"][0] + 0.25))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
ACT = (0.95, 0.45, 0.45); MYO = (0.45, 0.65, 1.0); ZC = (0.9, 0.9, 0.95)
ATPC = (1.0, 0.85, 0.2); PAINC = (0.75, 0.4, 1.0)
TSEARCH = wt("phy6", "zoek")      # needle searching
TN = wt("phy6", "prik")           # needle in
TTW = wt("phy7", "raak!")         # local twitch response
TREF = wt("phy8", "reflex.")      # reflex explained
TSHOCK = wt("phy8", "schok.")     # second, slow-motion twitch
TREL = T["phy9"][0]               # release


def sarcomere(ctx, cx, cy, L0, h, c, phase, locked=0.0, glow=0.0, alpha=1.0):
    """one sarcomere. c = contraction 0..1 (1 = fully shortened). heads cycle with phase."""
    L = L0 * (1 - 0.32 * c)
    zl, zr = cx - L / 2, cx + L / 2
    al = L0 * 0.40; ml = L0 * 0.56
    ys_a = [cy - h * 0.5, cy, cy + h * 0.5]
    ys_m = [cy - h * 0.25, cy + h * 0.25]
    ctx.save(); ctx.push_group()
    for y in ys_a:   # actin from both Z lines
        for x0, x1 in ((zl, zl + al), (zr, zr - al)):
            ctx.move_to(x0, y); ctx.line_to(x1, y); A.rgba(ctx, ACT); ctx.set_line_width(7); ctx.stroke()
    for y in ys_m:   # myosin with heads
        ctx.move_to(cx - ml / 2, y); ctx.line_to(cx + ml / 2, y); A.rgba(ctx, MYO); ctx.set_line_width(15); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        for side in (-1, 1):
            for i in range(5):
                hx = cx + side * (ml * 0.12 + i * ml * 0.075)
                for dy in (-1, 1):
                    st = 0.5 + 0.5 * math.sin(phase * 2 * math.pi + i * 1.3 + (dy > 0)) if locked < 0.5 else 0.15
                    ang = (0.9 - 0.7 * st) * side
                    tx = hx + side * 14 * math.sin(abs(ang)) ; ty = y + dy * (h * 0.25 - 6)
                    ctx.move_to(hx, y + dy * 6); ctx.line_to(tx + side * 10 * (1 - st), ty)
                    col = RED if locked > 0.5 else MYO
                    A.rgba(ctx, col); ctx.set_line_width(5); ctx.stroke()
                    ctx.arc(tx + side * 10 * (1 - st), ty, 5, 0, 2 * math.pi); ctx.fill()
    for x in (zl, zr):  # Z discs
        ctx.move_to(x, cy - h * 0.62); ctx.line_to(x, cy + h * 0.62); A.rgba(ctx, ZC); ctx.set_line_width(9); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()
    if glow > 0: C.glow_blob(ctx, cx, cy, L * 0.7, RED, glow)
    return zl, zr


def fiber_row(ctx, t, cx, cy, L0, h, knot, phase, locked, alpha, twc=0.0):
    """7 sarcomeres in series; the middle 3 shortened by 'knot', the outer ones stretched. twc = twitch of the whole row."""
    n = 7; cs = []
    for i in range(n):
        d = abs(i - 3)
        c = knot * (1.0 if d <= 1 else -0.6)
        cs.append(c + (0.9 - c) * twc)
    Ls = [L0 * (1 - 0.32 * c) for c in cs]
    x = cx - sum(Ls) / 2
    for i, c in enumerate(cs):
        sarcomere(ctx, x + Ls[i] / 2, cy, L0, h, c, phase, locked if abs(i - 3) <= 1 else 0, alpha=alpha)
        x += Ls[i]


def dots(ctx, t, n, seed, col, cx, cy, w, h, a, r=9, drift=(0, 0)):
    if a <= 0: return
    R = random.Random(seed)
    for i in range(n):
        x0, y0, ph = R.uniform(-w / 2, w / 2), R.uniform(-h / 2, h / 2), R.uniform(0, 6.28)
        x = cx + ((x0 + drift[0] * t + w / 2) % w) - w / 2 + 8 * math.sin(t * 2 + ph)
        y = cy + y0 + drift[1] * t + 8 * math.cos(t * 1.7 + ph)
        g = cairo.RadialGradient(x, y, 1, x, y, r * 1.8)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
        ctx.set_source(g); ctx.arc(x, y, r * 1.8, 0, 2 * math.pi); ctx.fill()


SKIN = (0.96, 0.80, 0.68)


def arm(ctx, x, y, s, th, c):
    """side view: shoulder at (x,y), humerus down, forearm flexes forward (to the right) by th degrees"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    E = (0, 330); a = math.radians(th)
    d = (math.sin(a), math.cos(a)); Hn = (E[0] + 300 * d[0], E[1] + 300 * d[1])
    for (p0, p1, w) in (((0, -10), E, 150), (E, Hn, 118)):        # skin
        ctx.move_to(*p0); ctx.line_to(*p1); A.rgba(ctx, SKIN, 0.22); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for (p0, p1, w) in (((-5, 0), (0, E[1] - 10), 34), ((E[0] + 8 * d[0], E[1] + 8 * d[1]), (E[0] + 280 * d[0], E[1] + 280 * d[1]), 26)):
        for lw, col in ((w + 8, (0.35, 0.3, 0.25)), (w, BONE)):
            ctx.move_to(*p0); ctx.line_to(*p1); A.rgba(ctx, col); ctx.set_line_width(lw); ctx.stroke()
    ctx.arc(E[0], E[1], 26, 0, 2 * math.pi); A.rgba(ctx, BONE); ctx.fill_preserve(); A.rgba(ctx, (0.35, 0.3, 0.25)); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(Hn[0], Hn[1], 46, 0, 2 * math.pi); A.rgba(ctx, SKIN, 0.9); ctx.fill_preserve(); A.rgba(ctx, INK); ctx.set_line_width(5); ctx.stroke()
    # biceps: origin near shoulder, insertion on forearm just below the elbow
    O = (22, 30); I = (E[0] + 60 * d[0] + 18 * d[1], E[1] + 60 * d[1] - 18 * d[0])
    P = (95 + 55 * c, 170 + 10 * c)
    pts_l, pts_r = [], []
    N = 24
    for i in range(N + 1):
        u = i / N
        bx = (1 - u) ** 2 * O[0] + 2 * (1 - u) * u * P[0] + u * u * I[0]
        by = (1 - u) ** 2 * O[1] + 2 * (1 - u) * u * P[1] + u * u * I[1]
        tx = 2 * (1 - u) * (P[0] - O[0]) + 2 * u * (I[0] - P[0]); ty = 2 * (1 - u) * (P[1] - O[1]) + 2 * u * (I[1] - P[1])
        L = math.hypot(tx, ty) or 1; nx, ny = -ty / L, tx / L
        core = max(0.0, math.sin(math.pi * min(1, max(0, (u - 0.12) / 0.72))))
        w = 7 + core ** 0.8 * (34 + 26 * c)
        pts_l.append((bx + nx * w, by + ny * w)); pts_r.append((bx - nx * w, by - ny * w))
    ctx.move_to(*pts_l[0])
    for q in pts_l[1:]: ctx.line_to(*q)
    for q in reversed(pts_r): ctx.line_to(*q)
    ctx.close_path()
    g = cairo.LinearGradient(0, 0, 160, 0); g.add_color_stop_rgb(0, 0.62, 0.12, 0.14); g.add_color_stop_rgb(1, 0.9, 0.3, 0.3)
    ctx.set_source(g); ctx.fill_preserve(); A.rgba(ctx, (0.35, 0.05, 0.08)); ctx.set_line_width(4); ctx.stroke()
    for k in range(1, 4):   # fibre direction lines
        ctx.move_to(*pts_l[4]); 
        for i in range(5, N - 3): 
            q = (pts_l[i][0] * (1 - k / 4) + pts_r[i][0] * k / 4, pts_l[i][1] * (1 - k / 4) + pts_r[i][1] * k / 4); ctx.line_to(*q)
        A.rgba(ctx, (1, 0.6, 0.6), 0.35); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def bundles(ctx, cx, cy, c, a):
    """muscle chunk: long red cylinder with an end face full of bundles"""
    L = 640 * (1 - 0.12 * c); Hh = 260 * (1 + 0.1 * c)
    ctx.save(); ctx.push_group()
    rrect(ctx, cx - L / 2, cy - Hh / 2, L, Hh, Hh / 2); g = cairo.LinearGradient(0, cy - Hh / 2, 0, cy + Hh / 2)
    g.add_color_stop_rgb(0, 0.85, 0.3, 0.3); g.add_color_stop_rgb(1, 0.55, 0.1, 0.12); ctx.set_source(g); ctx.fill()
    for k in range(1, 7):
        y = cy - Hh / 2 + Hh * k / 7
        ctx.move_to(cx - L / 2 + 120, y); ctx.line_to(cx + L / 2 - 40, y); A.rgba(ctx, (1, 0.7, 0.7), 0.3); ctx.set_line_width(3); ctx.stroke()
    ex = cx - L / 2 + Hh / 2
    ell(ctx, ex, cy, Hh * 0.32, Hh / 2); A.rgba(ctx, (0.95, 0.85, 0.8)); ctx.fill()
    R = random.Random(5)
    for i in range(16):
        ang = R.uniform(0, 6.28); rr = R.uniform(0, 0.8)
        bx, by = ex + math.cos(ang) * rr * Hh * 0.24, cy + math.sin(ang) * rr * Hh * 0.38
        ell(ctx, bx, by, Hh * 0.07, Hh * 0.1); A.rgba(ctx, (0.8, 0.25, 0.28)); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()


def fibre(ctx, cx, cy, c, a):
    """one muscle fibre with stripes (sarcomeres) that move closer together when contracting"""
    L = 760; Hh = 170; sp = 70 * (1 - 0.3 * c)
    ctx.save(); ctx.push_group()
    rrect(ctx, cx - L / 2, cy - Hh / 2, L, Hh, Hh / 2); ctx.clip_preserve()
    A.rgba(ctx, (0.88, 0.45, 0.45)); ctx.fill()
    n = int(L / sp) + 2
    for i in range(-n, n):
        x = cx + i * sp
        ctx.rectangle(x - sp * 0.22, cy - Hh / 2, sp * 0.44, Hh); A.rgba(ctx, (0.55, 0.12, 0.16), 0.9); ctx.fill()
        ctx.move_to(x + sp / 2, cy - Hh / 2); ctx.line_to(x + sp / 2, cy + Hh / 2); A.rgba(ctx, (1, 0.85, 0.85), 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.reset_clip()
    rrect(ctx, cx - L / 2, cy - Hh / 2, L, Hh, Hh / 2); A.rgba(ctx, (0.35, 0.05, 0.08)); ctx.set_line_width(5); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()



def desk_scene(ctx, t, cx, cy):
    a = p(t, T["phy3b"][0], T["phy3b"][0] + 0.4) * (1 - p(t, T["phy3c"][0] - 0.2, T["phy3c"][0] + 0.2))
    if a <= 0: return
    ctx.save(); ctx.push_group()
    # desk + laptop
    rrect(ctx, cx - 60, cy + 60, 420, 26, 8); A.rgba(ctx, (0.6, 0.45, 0.3)); ctx.fill()
    ctx.rectangle(cx + 300, cy + 86, 18, 230); ctx.rectangle(cx - 40, cy + 86, 18, 230); A.rgba(ctx, (0.45, 0.33, 0.22)); ctx.fill()
    rrect(ctx, cx + 120, cy - 120, 220, 150, 10); A.rgba(ctx, (0.2, 0.22, 0.28)); ctx.fill_preserve(); A.rgba(ctx, (0.7, 0.75, 0.8)); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, cx + 135, cy - 105, 190, 120, 6); A.rgba(ctx, (0.45, 0.7, 0.95), 0.8); ctx.fill()
    # seated patient
    ctx.save(); ctx.translate(cx - 180, cy + 330); ctx.scale(0.62, 0.62)
    duo.person(ctx, 0, -712, expr="worried", squat=0.75, hand=(260, -470), hand2=(120, -470), blink=False, **duo.PAT)
    tl = ctx.user_to_device(-115, -525); tr = ctx.user_to_device(115, -525)
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    g = p(t, wt("phy3b", "schouders"), wt("phy3b", "schouders") + 0.4)
    for q in (tl, tr):
        C.glow_blob(ctx, q[0], q[1], 55, RED, a * g * (0.6 + 0.4 * math.sin(t * 6)))
    A.txt(ctx, "UREN SCHOUDERS OPTREKKEN", cx, cy - 250, 48, WHITE, a * g)
    hrs = (t - T["phy3b"][0]) * 1.6
    A.txt(ctx, f"{9 + int(hrs) % 9}:{int((hrs % 1) * 60):02d}", cx + 230, cy - 30, 54, WHITE, a)


def content(ctx, t, cx, cy, sc):
    # --- zoom chain: arm -> bundles -> fibre -> sarcomere (all contract together)
    cyc = 0.5 - 0.5 * math.cos((t - T["phy1"][0]) * 2 * math.pi / 2.4)
    t_b, t_f, t_s = wt("phy2b", "bundeltjes."), wt("phy2b", "spiervezels,"), wt("phy2", "motortje.")
    end1 = 1 - p(t, T["phy3b"][0] - 0.2, T["phy3b"][0] + 0.3)
    s_arm = 1 - p(t, t_b - 0.4, t_b)
    s_bun = p(t, t_b - 0.4, t_b) * (1 - p(t, t_f - 0.3, t_f))
    s_fib = p(t, t_f - 0.3, t_f) * (1 - p(t, t_s - 0.3, t_s))
    s_sar = p(t, t_s - 0.3, t_s) * end1
    if s_arm > 0:
        z = 1 + 1.6 * eio(p(t, t_b - 1.0, t_b))
        ctx.save(); ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)
        ctx.push_group(); arm(ctx, cx - 210, cy - 310, 1.3, 35 + 95 * cyc, cyc); ctx.pop_group_to_source(); ctx.paint_with_alpha(s_arm); ctx.restore()
        A.txt(ctx, "BICEPS", cx + 250, cy - 120, 64, RED, s_arm * p(t, wt("phy2a", "biceps."), wt("phy2a", "biceps.") + 0.3))
        A.txt(ctx, "korter + dikker", cx + 250, cy - 50, 40, WHITE, s_arm * p(t, wt("phy2a", "korter"), wt("phy2a", "korter") + 0.3))
    if s_bun > 0:
        bundles(ctx, cx, cy + 30, cyc, s_bun)
        A.txt(ctx, "BUNDELTJES", cx, cy - 250, 64, WHITE, s_bun)
    if s_fib > 0:
        fibre(ctx, cx, cy + 30, cyc, s_fib)
        A.txt(ctx, "SPIERVEZEL", cx, cy - 250, 64, WHITE, s_fib)
        A.txt(ctx, "met streepjes", cx, cy + 200, 44, YEL, s_fib * p(t, wt("phy2b", "streepjes."), wt("phy2b", "streepjes.") + 0.3))
    if s_sar > 0:
        sarcomere(ctx, cx, cy + 50, 700, 240, cyc, t * 1.6, alpha=s_sar)
        A.txt(ctx, "1 STREEPJE = 1 MOTORTJE", cx + 40, cy - 260, 44, WHITE, s_sar * (1 - p(t, wt("phy2", "haakjes"), wt("phy2", "haakjes") + 0.3)))
        A.txt(ctx, "HAAKJES TREKKEN AAN TOUWTJES", cx + 40, cy - 260, 44, WHITE, s_sar * p(t, wt("phy2", "haakjes"), wt("phy2", "haakjes") + 0.3) * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3)))
        A.txt(ctx, "MYOSINE = haakjes", cx + 170, cy + 240, 42, MYO, s_sar * p(t, wt("phy2", "myosine."), wt("phy2", "myosine.") + 0.3))
        A.txt(ctx, "ACTINE = touwtjes", cx - 190, cy + 300, 42, ACT, s_sar * p(t, wt("phy2", "actine."), wt("phy2", "actine.") + 0.3))
        # small arm inset, moving in sync
        ctx.save(); ctx.translate(cx - 420, cy - 340); ctx.scale(0.24, 0.24)
        ctx.push_group(); arm(ctx, 0, 0, 1.0, 35 + 95 * cyc, cyc); ctx.pop_group_to_source(); ctx.paint_with_alpha(s_sar * (1 - p(t, T["phy3"][0], T["phy3"][0] + 0.3)))
        ctx.restore()
        atp = p(t, wt("phy3", "energie"), wt("phy3", "energie") + 0.5)
        dots(ctx, t, 16, 3, ATPC, cx, cy + 50, 660, 240, s_sar * atp, r=10)
        if atp > 0: A.txt(ctx, "ATP = ENERGIE OM LOS TE LATEN", cx, cy - 200, 44, ATPC, s_sar * p(t, wt("phy3", "ATP."), wt("phy3", "ATP.") + 0.3))
    # --- phase 3-7: fiber row with trigger point
    desk_scene(ctx, t, cx, cy)
    a2 = p(t, T["phy3c"][0] - 0.1, T["phy3c"][0] + 0.4)
    if a2 > 0:
        TK = wt("phy3c", "trekken!")
        knot = max(0.55 * p(t, TK - 0.6, TK + 0.4), p(t, wt("phy4", "knoop,"), wt("phy4", "knoop,") + 1.0)) * (1 - eio(p(t, TREL + 0.3, TREL + 2.0)))
        locked = 1.0 if (TK <= t < wt("phy9", "los,")) else 0.0
        tw = math.exp(-(t - TTW) * 6) * math.sin((t - TTW) * 60) if TTW <= t < TTW + 0.8 else 0
        # twitch: the whole bundle shortens at once (fast at 'raak', slow-motion at 'schok')
        twc = 0.0
        if TTW <= t < TTW + 0.5: twc = math.sin(p(t, TTW, TTW + 0.5) * math.pi)
        if TSHOCK - 0.2 <= t < TSHOCK + 1.4: twc = math.sin(p(t, TSHOCK - 0.2, TSHOCK + 1.4) * math.pi)
        ry = cy + 90 + 18 * tw
        # capillary above
        sq = knot
        ctx.save()
        top = cy - 160
        ctx.move_to(cx - 420, top - 40); ctx.line_to(cx - 120, top - 40); ctx.curve_to(cx - 60, top - 40 + 34 * sq, cx + 60, top - 40 + 34 * sq, cx + 120, top - 40); ctx.line_to(cx + 420, top - 40)
        ctx.move_to(cx - 420, top + 40); ctx.line_to(cx - 120, top + 40); ctx.curve_to(cx - 60, top + 40 - 34 * sq, cx + 60, top + 40 - 34 * sq, cx + 120, top + 40); ctx.line_to(cx + 420, top + 40)
        A.rgba(ctx, (0.85, 0.25, 0.3), a2); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
        flow = (1 - 0.85 * sq)
        dots(ctx, t, int(4 + 14 * flow), 9, (1.0, 0.3, 0.3), cx, top, 820, 50, a2 * 0.9, r=9, drift=(160 * flow, 0))
        A.txt(ctx, "BLOEDVAATJE", cx - 300, top - 70, 34, (1.0, 0.5, 0.5), a2)
        fiber_row(ctx, t, cx, ry, 240, 150, knot, t * 1.2, locked, a2, twc)
        # ATP in the fibre: fewer when knot is tight
        dots(ctx, t, int(14 * (1 - 0.85 * knot)), 21, ATPC, cx, ry, 800, 170, a2 * 0.9, r=8)
        ref = p(t, wt("phy5", "ruggenmerg"), wt("phy5", "ruggenmerg") + 0.3) * (1 - p(t, T["phy5"][1] + 0.1, T["phy5"][1] + 0.4))
        cyl0 = p(t, wt("phy5", "houdt"), wt("phy5", "houdt") + 0.3) * (1 - p(t, wt("phy5", "stofjes"), wt("phy5", "stofjes") + 0.3))
        if wt("phy4", "knoop,") <= t < T["phy5"][1] and cyl0 < 0.5 and ref < 0.5:
            A.txt(ctx, "TRIGGERPOINT = KNOOP", cx, cy + 300, 52, RED, a2 * p(t, wt("phy4", "knoop,"), wt("phy4", "knoop,") + 0.3))
        # motor end plate releasing acetylcholine
        ep = p(t, wt("phy3c", "eindplaatje"), wt("phy3c", "eindplaatje") + 0.4) * (1 - p(t, wt("phy4", "bloedvaatjes"), wt("phy4", "bloedvaatjes") + 0.5))
        if ep > 0:
            ex_, ey_ = cx - 20, ry - 105
            ctx.move_to(cx - 440, cy - 60); ctx.curve_to(cx - 250, cy - 60, ex_ - 80, ey_ - 40, ex_, ey_)
            A.rgba(ctx, YEL, ep); ctx.set_line_width(10); ctx.stroke()
            ell(ctx, ex_, ey_, 46, 20); A.rgba(ctx, YEL, ep); ctx.fill()
            A.txt(ctx, "ZENUW-EINDPLAATJE", cx - 260, cy - 85, 34, YEL, ep)
            ach = p(t, wt("phy3c", "te"), wt("phy3c", "te") + 0.6)
            R = random.Random(11)
            for i in range(26):
                ph = R.uniform(0, 1); xo = R.uniform(-90, 90)
                u = ((t * 0.9 + ph) % 1.0)
                x, y = ex_ + xo * u, ey_ + 20 + 90 * u
                ctx.arc(x, y, 11, 0, 2 * math.pi); A.rgba(ctx, (0.4, 1.0, 0.6), ep * ach * (1 - 0.7 * u)); ctx.fill()
            A.txt(ctx, "ACETYLCHOLINE = 'TREKKEN!'", cx, cy + 300, 44, (0.4, 1.0, 0.6), ep * ach * (1 - p(t, T["phy4"][0], T["phy4"][0] + 0.3)))
        # pain substances + nerve ending
        pain = p(t, wt("phy5", "stofjes"), wt("phy5", "stofjes") + 0.8) * (1 - p(t, wt("phy9", "pijnstofjes"), wt("phy9", "pijnstofjes") + 1.2))
        dots(ctx, t, 18, 33, PAINC, cx, ry + 40, 360, 220, a2 * pain, r=11)
        if pain > 0:
            ctx.move_to(cx + 440, cy + 330); ctx.curve_to(cx + 300, cy + 300, cx + 250, cy + 220, cx + 150, cy + 200)
            A.rgba(ctx, YEL, a2 * pain * (0.5 + 0.5 * math.sin(t * 10))); ctx.set_line_width(9); ctx.stroke()
            A.txt(ctx, "PIJN", cx + 380, cy + 280, 50, YEL, a2 * pain * (1 - ref))
            if ref > 0:
                u = ((t - wt("phy5", "ruggenmerg")) * 0.8) % 1.0
                x = cx + 150 + (290) * u; y = cy + 200 + 130 * u ** 1.5
                C.glow_blob(ctx, x, y, 50, YEL, a2 * pain * ref)
                A.txt(ctx, "VIA RUGGENMERG: OOK VERDEROP PIJN", cx - 60, cy + 310, 36, YEL, a2 * pain * ref)
        # cycle label
        cyl = cyl0
        if cyl > 0:
            A.txt(ctx, "KNOOP → MINDER BLOED → MINDER ENERGIE", cx, cy + 280, 36, WHITE, a2 * cyl)
            A.txt(ctx, "→ KNOOP BLIJFT ZITTEN", cx, cy + 330, 36, RED, a2 * cyl)
        # needle: comes in, searches for the knot, then dives in
        nd = p(t, wt("phy6", "naald."), wt("phy6", "naald.") + 0.4) * (1 - p(t, TREL + 1.2, TREL + 1.8))
        if nd > 0:
            dive = eo(p(t, TN - 0.1, TN + 0.5))
            sx_ = cx + 10 + (1 - dive) * 160 * math.sin((t - TSEARCH) * 2.2) * p(t, TSEARCH, TSEARCH + 0.3) if t < TN + 0.5 else cx + 10
            ln = 700
            y0 = ry - 40 - (1 - dive) * 260
            ctx.move_to(sx_ + 0.35 * ln, y0 - ln); ctx.line_to(sx_, y0)
            A.rgba(ctx, (0.85, 0.88, 0.92), nd); ctx.set_line_width(7); ctx.stroke()
            ctx.move_to(sx_ + 0.35 * ln, y0 - ln); ctx.line_to(sx_ + 0.35 * (ln - 120), y0 - ln + 120)
            A.rgba(ctx, (0.3, 0.75, 0.95), nd); ctx.set_line_width(22); ctx.stroke()
            if TSEARCH <= t < TN: A.txt(ctx, "ZOEKEN...", cx - 280, cy - 250, 50, WHITE, nd)
        # reflex: signal from the knot to the spinal cord and back
        rf = p(t, TREF - 0.2, TREF + 0.3) * (1 - p(t, TREL, TREL + 0.5))
        if rf > 0:
            sc_ = (cx + 380, cy - 250)
            rrect(ctx, sc_[0] - 50, sc_[1] - 70, 100, 140, 40); A.rgba(ctx, (0.95, 0.9, 0.75), rf); ctx.fill()
            A.txt(ctx, "RUGGENMERG", sc_[0] - 60, sc_[1] + 110, 32, WHITE, rf)
            path = [(cx + 20, ry - 60), (cx + 220, cy - 60), (sc_[0] - 40, sc_[1] + 20)]
            ctx.move_to(*path[0]); ctx.curve_to(*path[1], *path[1], *path[2]); A.rgba(ctx, YEL, 0.5 * rf); ctx.set_line_width(8); ctx.stroke()
            def bez(u):
                a, b, c = path; return ((1-u)**2*a[0]+2*(1-u)*u*b[0]+u*u*c[0], (1-u)**2*a[1]+2*(1-u)*u*b[1]+u*u*c[1])
            for (t0, t1, up) in ((TREF, TREF + 0.9, True), (TSHOCK - 1.0, TSHOCK - 0.2, False)):
                if t0 <= t < t1:
                    u = p(t, t0, t1); u = u if up else 1 - u
                    x, y = bez(u); C.glow_blob(ctx, x, y, 60, YEL, 1.0)
            A.txt(ctx, "REFLEX", cx - 250, cy - 250, 80, YEL, rf * (1 - p(t, TSHOCK + 1.2, TSHOCK + 1.6)))
        if TTW <= t < TTW + 0.6:
            C.glow_blob(ctx, cx, ry, 300, YEL, 1 - p(t, TTW, TTW + 0.6))
        twl = p(t, wt("phy7", "twitch."), wt("phy7", "twitch.") + 0.3) * (1 - p(t, T["phy8"][0], T["phy8"][0] + 0.3))
        if twl > 0: A.txt(ctx, "TWITCH = SPIER SCHIET SAMEN", cx, cy + 300, 46, YEL, twl)
        if TSHOCK - 0.2 <= t < TSHOCK + 1.4:
            C.glow_blob(ctx, cx, ry, 420, YEL, 0.6 * math.sin(p(t, TSHOCK - 0.2, TSHOCK + 1.4) * math.pi))
            A.txt(ctx, "HELE BUNDELTJE: SCHOK!", cx, cy + 300, 46, YEL, 1)


def render(t):
    k = K.k(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    shake = 14 * math.exp(-(t - TTW) * 7) * math.sin(t * 80) if TTW <= t < TTW + 0.6 else 0
    ctx.save(); ctx.translate(shake, 0)
    duo.room(ctx)
    kw = dict(anchor=(-105, -540), arm_up=0.15)
    if t < T["phy1"][0]:
        kw["expr"] = "hurt"; kw["hand"] = (-90, -560)     # hand on the sore shoulder
    else:
        kw["expr"] = "hurt" if TTW <= t < TTW + 0.8 else ("worried" if t < TREL else "happy")
    if t >= T["pat2"][0]:
        kw["arm_up"] = 0.5 + 0.4 * math.sin(t * 3)
    K.characters(ctx, t, k, kw)
    if t < T["phy1"][0]:
        C.glow_blob(ctx, K.PK[0], K.PK[1], 130, RED, 0.8 * (0.6 + 0.4 * math.sin(t * 8)))
    green = p(t, TREL + 0.3, TREL + 1.0) * (1 - p(t, K.TB0, K.TB0 + 0.2))
    red = 0.4 * p(t, wt("phy5", "laat"), wt("phy5", "laat") + 0.4) * (1 - p(t, TREL, TREL + 0.6))
    K.monitor(ctx, t, k, content, (green, red, 0))
    ctx.restore()
    if t < K.TX0 - 0.2:
        caption(ctx, ["DRY", "NEEDLING:"], 0, y=410, size=120)
        caption(ctx, ["WAT", "GEBEURT", "ER", "IN"], 1, y=535, size=92)
        caption(ctx, ["JE", "SPIER?"], 1, y=640, size=110)
    C.stamp(ctx, t, wt("phy3c", "trekken!"), "TREKKEN!", T["phy3c"][1] + 0.3, y=400, col=YEL)
    C.stamp(ctx, t, wt("phy4", "vast"), "VAST!", wt("phy4", "drukt"), y=400, col=RED)
    C.stamp(ctx, t, TTW, "RAAK!", TTW + 1.0, y=400, col=YEL)
    C.stamp(ctx, t, wt("phy9", "los,"), "LOS", T["phy9"][1] + 0.2, y=400, col=GREEN)
    C.slam_word(ctx, "THEORIE", t, wt("phy10", "theorie,"), YEL, 150, 430, hold=wt("phy10", "maar") - wt("phy10", "theorie,") - 0.1, rot=0)
    C.slam_word(ctx, "MINDER PIJN", t, wt("phy10", "pijn"), GREEN, 140, 430, hold=TOTAL - wt("phy10", "pijn") - 0.2, rot=0)
    if t >= wt("phy10", "theorie,"):
        A.txt(ctx, "Simons, 2004 · Shah et al., 2008", W / 2, 330, 30, INK, 0.8, bold=False, shadow=False)
    K.captions(ctx, t, k)
    return surf


BLUR = [(K.TX0, K.TX1), (K.TB0, K.TB1)]
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
