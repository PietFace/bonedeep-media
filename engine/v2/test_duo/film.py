import sys, math
sys.path.insert(0, "/home/claude/v2/mascot")
from duokit import *
duo.POSTER = False
D = "/home/claude/v2/test_duo"
K = Duo(D, (999, 999), (999, 999))
T, wt, TOTAL = K.T, K.wt, K.TOTAL
S = 1.18
FEET = 1800
PATX = 330


def phys_x(t):
    x = kf(t, [(0.0, 1300), (1.3, 800), (T["phy2"][0] - 0.1, 800), (T["phy2"][0] + 0.6, 660), (T["phy3"][1] - 0.3, 660),
               (T["phy3"][1] + 0.4, 800), (TOTAL - 0.9, 800), (TOTAL - 0.05, 1300)], f=ss)
    return x


def walking(t):
    return (t < 1.3) or (T["phy2"][0] - 0.1 < t < T["phy2"][0] + 0.6) or (T["phy3"][1] - 0.3 < t < T["phy3"][1] + 0.4) or (t > TOTAL - 0.9)


def walk_legs(t, on):
    if not on: return None
    ph = math.sin(t * 2 * math.pi * 2.2)
    return {-45: (0, -40 * max(0, ph), 0, -70 * max(0, ph), 0), 45: (0, -40 * max(0, -ph), 0, -70 * max(0, -ph), 0)}


def sl_squat(t):
    """one-leg squat amount and valgus (knee caving in)"""
    a0 = wt("pat1", "easy!")
    if a0 - 0.3 <= t < T["phy3"][0] + 0.5:
        q = 0.5 - 0.5 * math.cos((t - (a0 - 0.3)) * 2 * math.pi / 1.6)
        return q, q
    b0 = T["pat2"][0] - 0.5
    if b0 <= t < T["phy5"][0]:
        q = 0.5 - 0.5 * math.cos((t - b0) * 2 * math.pi / 1.6)
        return q, 0.0
    return 0.0, 0.0


def one_leg(t):
    return (wt("phy1", "leg,") <= t < T["phy3"][0] + 0.8) or (T["pat2"][0] - 0.7 <= t < T["phy5"][0] + 0.2)


def side_steps(t):
    a, b = wt("phy4", "side"), T["phy4"][1] + 0.3
    if a <= t < b:
        return math.sin((t - a) * 2 * math.pi * 0.9)
    return None


def pat_pose(t):
    kw = dict(bandage=False)
    q, v = sl_squat(t)
    ss_ = side_steps(t)
    if one_leg(t):
        lift = min(1, (t - wt("phy1", "leg,")) * 3) if t < T["phy3"][0] + 0.8 else 1.0
        legs = {-45: (-20 * lift, -110 * lift + 120 * q, 20 * lift, -170 * lift + 150 * q, 0),
                45: (-54 * q - 95 * v, 0, 0, 0, 0)}
        kw.update(squat=0.6 * q, legs=legs, hand=(150, -560), hand2=(-150, -560))   # arms out for balance
    elif ss_ is not None:
        spread = 40 + 40 * abs(ss_)
        kw.update(legs={-45: (-spread * 0.5, 0, -spread, 0, 0), 45: (spread * 0.5, 0, spread, 0, 0)})
    else:
        kw.update(squat=0.0)
    if t < wt("pat1", "easy!"): kw["expr"] = "happy"
    elif t < T["phy4"][0]: kw["expr"] = "worried"
    elif t < T["pat2"][0] - 0.5: kw["expr"] = "worried"
    else: kw["expr"] = "happy"
    return kw


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    duo.room(ctx)
    # ----- patient -----
    ss_ = side_steps(t)
    px = PATX + (60 * ss_ if ss_ is not None else 0)
    ctx.save(); ctx.translate(px, FEET); ctx.scale(S, S)
    kw = pat_pose(t)
    duo.person.legpts = {}
    duo.person(ctx, 0, -712, mouth=K.mouth(t, "pat"), blink=((t % 3.3) < 0.12), bob=3 * math.sin(t * 5), **kw, **duo.PAT)
    lp = dict(duo.person.legpts)
    dev = lambda q: ctx.user_to_device(*q)
    q, v = sl_squat(t)
    hip, kn, ank = [dev(pq) for pq in lp.get(45, ((0, 0), (0, 0), (0, 0)))]
    lhip = dev(lp.get(-45, ((0, 0),))[0])
    ctx.restore()
    if ss_ is not None:   # resistance band around the knees
        lk = dev2 = None
    # alignment line during the test
    show = one_leg(t) and q > 0.1
    if show:
        bad = v > 0.15
        col = RED if bad else GREEN
        ctx.set_dash([18, 12])
        ctx.move_to(*hip); ctx.line_to(*kn); ctx.line_to(*ank); A.rgba(ctx, col, 0.9); ctx.set_line_width(9); ctx.stroke()
        ctx.set_dash([])
        if bad and t > T["phy2"][0]:
            C.glow_blob(ctx, kn[0], kn[1], 110, RED, 0.8 * (0.6 + 0.4 * math.sin(t * 8)))
    # hip muscle glow (gluteus medius)
    hm = p(t, wt("phy3", "hip"), wt("phy3", "hip") + 0.3) * (1 - p(t, T["phy4"][1], T["phy4"][1] + 0.3))
    if hm > 0:
        col = RED if t < T["phy4"][0] else GREEN
        C.glow_blob(ctx, hip[0] + 40, hip[1] - 60, 150, col, hm * (0.6 + 0.4 * math.sin(t * 6)))
    if ss_ is not None:   # band
        lp2 = lp
        ctx.save(); ctx.translate(px, FEET); ctx.scale(S, S)
        a_ = lp2[-45][1]; b_ = lp2[45][1]
        ctx.move_to(a_[0], a_[1] + 30); ctx.line_to(b_[0], b_[1] + 30); A.rgba(ctx, (0.95, 0.25, 0.3)); ctx.set_line_width(16); ctx.stroke()
        ctx.restore()
    # ----- physio -----
    fx = phys_x(t)
    talking = K.speaking(t, "phy")
    hand = None; arm = 0.3
    if T["phy2"][0] + 0.5 <= t < T["phy3"][1] - 0.3:   # hand on the patient's knee / hip
        tgt = kn if t < wt("phy3", "hip") else (hip[0] + 30, hip[1] - 40)
        hand = (-(tgt[0] - fx) / S, (tgt[1] - FEET) / S + 712 - 712)
    elif talking:
        arm = 1.0
    if T["phy5"][0] <= t:   # point at the viewer
        hand = None; arm = 1.0
    ctx.save(); ctx.translate(fx, FEET); ctx.scale(S, S)
    duo.person(ctx, 0, -712, expr="happy", physio=True, flip=True, arm_up=arm, hand=hand,
               legs=walk_legs(t, walking(t)), mouth=K.mouth(t, "phy") if talking else 0.0,
               blink=(((t + 1.4) % 3.3) < 0.12), bob=4 * math.sin(t * 2 * math.pi * 0.8 + 1), **duo.PHY)
    ctx.restore()
    # ----- text -----
    from anim import rrect
    if t < T["phy2"][0]:
      rrect(ctx, W / 2 - 200, 250, 400, 64, 32); A.rgba(ctx, YEL, 0.18); ctx.fill_preserve(); A.rgba(ctx, YEL, 0.9); ctx.set_line_width(3); ctx.stroke()
      A.txt(ctx, "TEST YOURSELF", W / 2, 296, 38, INK, 1, shadow=False)
    if t < T["phy2"][0]:
        caption(ctx, ["CAN", "YOU", "DO", "THIS?"], 3, y=410, size=110)
    C.stamp(ctx, t, wt("phy2", "caving"), "KNEE CAVES IN", T["phy2"][1] + 0.5, y=420, col=RED)
    C.slam_word(ctx, "WEAK HIPS?", t, wt("phy3", "hip"), RED, 120, 430, hold=wt("phy3", "stress") - wt("phy3", "hip") - 0.1, rot=0)
    C.slam_word(ctx, "STRESS ON THE KNEE", t, wt("phy3", "stress"), RED, 90, 430, hold=T["phy3"][1] - wt("phy3", "stress") + 0.2, rot=0)
    C.slam_word(ctx, "TRAIN YOUR HIPS", t, T["phy4"][0], GREEN, 104, 430, hold=T["phy4"][1] - T["phy4"][0] + 0.2, rot=0)
    C.stamp(ctx, t, T["pat2"][0], "STRAIGHT!", T["pat2"][1] + 0.3, y=420, col=GREEN)
    C.slam_word(ctx, "TRY IT!", t, T["phy5"][0], YEL, 170, 430, hold=TOTAL - T["phy5"][0] - 0.1, rot=0)
    for s in K.TL.segs:   # captions just above the heads
        if not s["words"] or not (s["t0"] - 0.05 <= t <= s["t1"] + 0.25): continue
        ws = s["words"]; wi = max([i for i, w_ in enumerate(ws) if w_["t0"] <= t] or [0])
        chunk = ws[(wi // 4) * 4:(wi // 4) * 4 + 4]
        caption(ctx, [w_["w"].upper() for w_ in chunk], wi % 4, y=560, size=84)
    return surf


BLUR = []
if __name__ == "__main__":
    C.run(render, TOTAL, BLUR, sys.argv)
