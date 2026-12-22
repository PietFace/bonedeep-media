from art import *
EPS = {}

# ---------------------------------------------------------------- 6 femur vs concrete
def c_femur(c, t, e):
    a1 = 1 - e.a(t, "phy4")
    f1 = eio(p(t, e.w("phy2"), e.w("phy2:thirty"))); br = p(t, e.w("phy2:thirty"), e.w("phy2:thirty") + .25); f2 = eio(p(t, e.w("phy3"), e.w("phy3:two") + .2))
    if a1 > 0:
        def press(x, f, squash=0):
            c.rectangle(x - 150, 238, 300, 26); fo(c, (.55, .6, .66), 6); y = -262 + squash
            c.rectangle(x - 22, -330, 44, y + 330 - 20); fo(c, (.7, .74, .8), 6); c.rectangle(x - 120, y - 24, 240, 26); fo(c, (.55, .6, .66), 6)
            if f > 0: arrow(c, x + 150, -330, x + 150, -330 + 90 * f, RED, 14, 1)
        def f():
            sq = 70 * br; press(-300, f1 * (1 - br), sq); rnd = random.Random(3)
            c.rectangle(-370, -238 + sq, 140, 476 - sq); fo(c, (.62, .63, .65), 8)
            for _ in range(24): x, y = rnd.uniform(-360, -240), rnd.uniform(-150, 225); c.arc(x, y, rnd.uniform(3, 9), 0, 6.2832); A.rgba(c, (.45, .46, .48)); c.fill()
            if br > 0:
                for q in ([(-340, -165), (-300, -60), (-330, 40), (-270, 130), (-300, 235)], [(-250, -165), (-290, -30), (-250, 60), (-262, 230)], [(-370, 20), (-310, 0), (-232, 40)]): smooth(c, q); A.rgba(c, INK, br); c.set_line_width(11); c.stroke()
                for i in range(12): g = rnd.uniform(0, 6.28); d = 160 * eo(p(t, e.w("phy2:thirty"), e.w("phy2:thirty") + .6)) * rnd.uniform(.6, 1.2); c.rectangle(-300 + d * math.cos(g), 40 + d * math.sin(g) + 60 * br, 22, 18); A.rgba(c, (.62, .63, .65), 1 - p(t, e.w("phy3"), e.w("phy3") + .4)); c.fill()
            press(-10, f2); at(c, -10, -5, .98, lambda: femur(c))
            for x, v, top, col, l in ((205, 30 * f1, 30, GREY, "CONCRETE"), (370, 200 * f2, 200, GREEN, "BONE")):
                h = v / 200 * 380; rrect(c, x - 55, 238 - h, 110, h + 1, 12); A.rgba(c, col); c.fill()
                if v > 1: TXT(c, ("~" if top == 30 else "≤" if f2 >= 1 else "") + str(int(v)), x, 238 - h - 18, 56, col)
                TXT(c, l, x, 290, 30, WHITE)
            TXT(c, "MPa (crushing strength)", 290, 330, 26, GREY, bold=False)
        fade(c, a1, f)
    a2 = e.a(t, "phy4")
    if a2 > 0:
        bend = math.sin(t * 5) * .06 * e.io(t, "phy4:bends", "phy4:repairs")
        fade(c, a2, lambda: at(c, -260, 0, 1.12, lambda: femur(c), rot=bend))
        for i, (w, l) in enumerate((("phy4:lighter", "LIGHTER"), ("phy4:bends", "FLEXES A LITTLE"), ("phy4:repairs", "REPAIRS ITSELF"))):
            k = e.a(t, w); tick(c, -90, -120 + i * 130, 26, GREEN, k); TXT(c, l, -40, -98 + i * 130, 56, WHITE, k, align="l")
def p_femur(t, e):
    if t < e.w("phy1$"): return dict(expr="worried", hand=(190, -500 - 50 * abs(math.sin(t * 6))), hand2=(-190, -500))
    return dict(expr="happy" if t < e.w("phy5") else "worried", hand=(170, -640) if t > e.w("pat2") else None, hand2=(-170, -640) if t > e.w("pat2") else None)
def pr_femur(c, t, e, k):
    if k > .98: return
    def f():
        at(c, 575, 1240 + 12 * math.sin(t * 6), .95, lambda: femur(c), rot=.5 + .06 * math.sin(t * 5)); 
        c.rectangle(500, 1500, 170, 170); fo(c, (.66, .67, .69), 9); rnd = random.Random(2)
        for _ in range(14): c.arc(rnd.uniform(515, 655), rnd.uniform(1515, 1655), rnd.uniform(4, 9), 0, 6.2832); A.rgba(c, (.48, .49, .51)); c.fill()
    fade(c, 1 - k, f)
EPS["femur"] = dict(date="2027-01-11", seed=106, hook=("BONE vs CONCRETE", "WHO WINS?", 2, 1), content=c_femur, pat=p_femur, prop=pr_femur, shakes=[("phy2:thirty", 18)],
 segs=[("pat1", "Bone against concrete. Who wins?", .2, 0), ("phy1", "Let's test it.", .15, 0), ("phy2", "Ordinary concrete gets crushed at around thirty megapascals.", .45, 0), ("phy3", "The hard outer layer of your thigh bone? Up to around two hundred!", .4, 0),
  ("phy4", "And it's lighter, it bends a little, and it repairs itself.", .35, 0), ("pat2", "So I'm unbreakable?", .15, 0), ("phy5", "No! A twist or a hard fall can still snap it.", .9, 0)],
 end=[("phy5", "NOT UNBREAKABLE", RED, None)], music=[("pat1", "G"), ("phy2", "E"), ("phy3", "U"), ("pat2", "G")], sfx=[("phy2:thirty", "crack", 1.0), ("phy2:thirty", "thud", .9), ("phy3:two", "sting", .3)],
 title="Bone vs concrete: who wins?", text="Under pure compression, the hard outer layer of your bone (about 130-200 MPa) beats ordinary concrete (about 30 MPa). Twisting and bending are a different story. Follow for more body facts. #bones #femur #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 7 ten percent
SPOTS = [(-200, -60, 110), (-90, -150, 120), (60, -160, 120), (190, -90, 110), (-150, 70, 100), (-10, -20, 120), (120, 20, 120), (220, 20, 90), (10, 70, 100)]
HC = [(1, .85, .2), (1, .45, .15), (.3, 1, .6), (.3, .85, 1), (1, .35, .6)]
def c_ten(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        s2 = e.a(t, "phy2", .5); lit = [(-200, -120, 95, (1, .85, .2), 1 - s2)]
        for i, (x, y, r) in enumerate(SPOTS): lit.append((x, y, r, HC[i % 5], s2 * (.35 + .65 * max(0, math.sin(t * 3.1 + i * 1.9)))))
        fade(c, a1, lambda: at(c, 0, 45, 1.0, lambda: brain(c, lit, base=(.42, .40, .50))))
        y = -230 + 460 * (.5 + .5 * math.sin(t * 2.2)); c.move_to(-400, y); c.line_to(400, y); A.rgba(c, CYAN, .7 * a1); c.set_line_width(6); c.stroke()
        TXT(c, "10%?", -330, -230, 80, YEL, a1 * (1 - s2)); TXT(c, "ACTIVITY ALL OVER", 0, -225, 60, GREEN, a1 * e.a(t, "phy2:all"))
        zz = a1 * e.a(t, "phy2:sleep"); 
        for i in range(3): TXT(c, "z", 300 + i * 40, -190 - i * 40, 50 + i * 16, WHITE, zz)
    a2 = e.a(t, "phy3")
    if a2 > 0:
        fade(c, a2, lambda: at(c, -290, -20, .52, lambda: brain(c, [(x, y, r, HC[i % 5], .4 + .4 * math.sin(t * 3 + i)) for i, (x, y, r) in enumerate(SPOTS)])))
        for y, w, v, col, l in ((-120, "phy3:two", .02, CYAN, "OF YOUR WEIGHT"), (90, "phy3:twenty", .20, ORG, "OF YOUR ENERGY")):
            k = eo(e.a(t, w, .6)); TXT(c, f"~{int(v * 100)}%", 0, y + 12, 110, col, k, align="l"); TXT(c, l, 0, y + 64, 40, WHITE, k, align="l")
            rrect(c, 0, y + 84, 400, 34, 17); A.rgba(c, (.2, .24, .32), a2); c.fill(); rrect(c, 0, y + 84, max(34, 400 * v * k), 34, 17); A.rgba(c, col, k); c.fill()
def p_ten(t, e): return dict(expr="happy" if t < e.w("phy1") or t > e.w("phy5") else "worried", hand=(135, -735) if t < e.w("phy1$") else None, anchor=(0, -800))
def o_ten(c, t, e, k):
    if k < .5: x, y = 330, 1700 - 860 * 1.05; u = 1 - 2 * k; ell(c, x + 175, y - 30, 105, 62); fo(c, WHITE, 8, u); c.arc(x + 95, y + 45, 13, 0, 6.2832); fo(c, WHITE, 6, u); A.font(c, 62); A.txt(c, "10%" if t < e.w("phy5") else "100%", x + 175, y - 8, 56, INK, u, shadow=False)
EPS["tenpercent"] = dict(date="2027-01-12", seed=107, hook=("“YOU ONLY USE", "10% OF YOUR BRAIN”", 2, 0), content=c_ten, pat=p_ten, over=o_ten,
 segs=[("pat1", "We only use ten percent of our brain, right?", .2, 0), ("phy1", "Let's scan yours.", .15, 0), ("phy2", "Brain scans show activity all over. Even while you sleep.", .35, 0), ("phy3", "Your brain is about two percent of your weight, but it burns around twenty percent of your energy.", .3, 0),
  ("phy4", "Your body wouldn't pay that for ninety percent of nothing.", .35, 0), ("pat2", "So I already use all of it?", .15, 0), ("phy5", "Yes. Just not all at the same moment.", .9, 0)],
 stamps=[("phy4", "MYTH", GREEN, "pat2")], end=[("phy5", "YOU USE ALL OF IT", GREEN, None)], tint=lambda t, e: (0, 0, .7), music=[("pat1", "G"), ("phy2", "E"), ("phy4", "G"), ("pat2", "U")], sfx=[("phy2:all", "riser", .3, .6), ("phy3:twenty", "thud", .5)],
 title="Do we only use 10% of our brain?", text="\"We only use 10% of our brain.\" Myth! Brain scans show activity all over, and your brain burns around 20% of your energy at rest. Follow for more myths. #brain #mythbusting #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 8 toe touch
def bender(c, th, ham, col=GREEN, brake=0, t=0):
    """side view, hip at (0,-20); th = torso flexion in degrees (0 upright)"""
    a = math.radians(th); H_ = (0, -20); up = lambda L, o=0: (H_[0] - L * math.sin(a) + o * math.cos(a), H_[1] - L * math.cos(a) - o * math.sin(a))
    sh = up(205); hd = up(300, 0); reach = 215
    union(c, [([H_, (4, 140), (0, 290)], 66), ([(0, 292), (-86, 300)], 40)], (.25, .3, .45))
    smooth(c, [(30, 0), (44, 70), (30, 140)]); A.rgba(c, INK); c.set_line_width(48); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, [(30, 0), (44, 70), (30, 140)]); A.rgba(c, MUS); c.set_line_width(36); c.stroke()
    C.glow_blob(c, 42, 70, 120, col, 1.4 * ham)
    m = up(110, 18 * math.sin(a)); union(c, [([H_, m, sh], 92)], (.10, .62, .72))
    g = a * 1.0; hx, hy = sh[0] - 14 - (20 if th > 60 else 0), sh[1] + reach; union(c, [([sh, (hx, hy)], 34)], (.10, .62, .72)); c.arc(hx, hy + 8, 22, 0, 6.2832); fo(c, SK, 7)
    c.arc(hd[0], hd[1], 62, 0, 6.2832); fo(c, SK, 9); c.save(); c.translate(*hd); c.rotate(-a * .85); smooth(c, [(-40, -46), (10, -70), (60, -20), (54, 24), (30, -10)], True); fo(c, (.55, .33, .16), 7); c.arc(-34, 0, 7, 0, 6.2832); A.rgba(c, INK); c.fill(); c.restore()
    if brake > 0:
        q = [(44, 70), (70, -10), up(60, 40), up(170, 34)]; smooth(c, q); A.rgba(c, NERV, brake); c.set_line_width(9); c.stroke(); pulses(c, q, t, 3, 1.2, a=brake)
    return hy
def c_toes(c, t, e):
    wk = eio(p(t, e.w("phy3") + .2, e.w("phy3:further") + .4)); th = 78 + 3 * math.sin(t * 4) + 42 * wk
    at(c, -85, 30, .9, lambda: bender(c, th, e.a(t, "phy2:hamstrings"), RED if wk < .3 else GREEN, e.io(t, "phy2:nervous", "phy3") , t))
    TXT(c, "HAMSTRINGS", 235, 60, 58, RED if wk < .3 else GREEN, e.a(t, "phy2:hamstrings")); TXT(c, "BRAKES ON", 235, -60, 64, YEL, e.io(t, "phy2:brakes", "phy3"))
    k = e.a(t, "phy3"); TXT(c, f"WEEK {1 + int(5.99 * wk)}", 235, -150, 90, WHITE, k); TXT(c, "more stretch", 235, 170, 46, GREEN, e.a(t, "phy3:tolerates")); TXT(c, "tolerance", 235, 222, 46, GREEN, e.a(t, "phy3:tolerates"))
def p_toes(t, e):
    if t < e.K.TX0 + .3:
        b = eio(p(t, .1, .9)) * (.78 + .05 * math.sin(t * 9)); return dict(expr="worried" if t < e.w("pat1") else "hurt", bend=b, hand=(75, -712 + 640 - 230 * b - 60), hand2=(-75, -712 + 640 - 230 * b - 60), anchor=(0, -300))
    if t > e.K.TB0:
        b = eio(p(t, e.K.TB0, e.w("pat2:got") + .1)) * (1 - .0) * (1 - eio(p(t, e.w("phy5"), e.w("phy5") + .5))); return dict(expr="happy", bend=b, hand=(75, -712 + 690 - 230 * b) if b > .1 else None, hand2=(-75, -712 + 690 - 230 * b) if b > .1 else None, anchor=(0, -300))
    return dict(expr="happy")
EPS["toetouch"] = dict(date="2027-01-13", seed=108, open="phy2", hook=("CAN YOU TOUCH", "YOUR TOES?", 2, 1), content=c_toes, pat=p_toes,
 segs=[("phy1", "Legs straight. Can you touch your toes?", .15, 0), ("pat1", "Nngh! Almost!", .2, 0), ("phy2", "Feel that pull? Those are your hamstrings, and your nervous system hitting the brakes.", .3, 0),
  ("phy3", "Stretch for a few weeks, and you'll get further. Mostly because your body tolerates the stretch better.", .4, 0), ("pat2", "Ha! Got them!", .3, 0), ("phy5", "How far do you get? Knees, shins, or toes?", .9, 0)],
 end=[("pat2:got", "GOT THEM!", GREEN, "phy5"), ("phy5:knees", "KNEES, SHINS, TOES?", YEL, None)], music=[("phy1", "G"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("pat1", "sting", .3), ("phy2:brakes", "tick", .6), ("pat2:got", "pop", .6)],
 title="Can you touch your toes?", text="Legs straight: how far do you get? Knees, shins, toes or floor? Tell me 👇 Go easy, no bouncing. Source: Weppler & Magnusson, 2010 (Physical Therapy). Follow for more body tests. General information, not personal medical advice. #flexibility #hamstrings #testyourself #stretching #physiotherapy")

# ---------------------------------------------------------------- 9 no muscles in fingers
def c_fing(c, t, e):
    cu = [max(0, math.sin(t * 4.2 - i * .9)) for i in range(4)]
    s_ = e.a(t, "phy2", .5); tn = e.a(t, "phy3:tendons", .5) if t > e.w("phy3") else 0; tn = max(tn, 0)
    def f():
        c.translate(-130, 10); c.scale(.86, .86); P2, th = hand(c, curl=cu, creases=s_ < .5, arm=420)
        if s_ > 0:
            for i, x in enumerate((-30, -10, 12, 32)):
                g = cu[i] * s_; q = [(x * 1.0, 170), (x * 1.25, 260), (x * 1.1, 470)]
                if tn > 0 or s_ > 0:
                    k = KN[i]; line = [(x, 180), (x * .6, 70), (k[0] * .8, k[1] + 40), k, P2[i][0][-1]]; smooth(c, line); A.rgba(c, INK, .6 * max(tn, .25) * s_); c.set_line_width(12); c.stroke(); smooth(c, line); A.rgba(c, TEND, max(tn, .25) * s_); c.set_line_width(8); c.stroke()
                w = 22 + 10 * g; smooth(c, q); A.rgba(c, MUSD, s_); c.set_line_width(w + 6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, q); A.rgba(c, C.mix(MUS, (1, .55, .4), g), s_); c.set_line_width(w); c.stroke()
            pk = e.a(t, "phy2:palm") * s_
            if pk > 0:
                ell(c, -52, -12, 26, 42); A.rgba(c, MUS, pk * .9); c.fill(); ell(c, 50, -10, 20, 40); A.rgba(c, MUS, pk * .9); c.fill()
    c.save(); f(); c.restore()
    n = 1 - e.a(t, "phy2"); cross(c, 215, -222, 30, RED, n * e.a(t, "phy1:question")); TXT(c, "0 MUSCLES", 280, -110, 64, RED, n * e.a(t, "phy1:question")); arrow(c, 150, -222, 0, -222, RED, 12, n * e.a(t, "phy1:question"))
    TXT(c, "MUSCLES", 260, 250, 64, (1, .5, .45), e.a(t, "phy2:forearm")); arrow(c, 95, 232, -55, 232, (1, .5, .45), 12, e.a(t, "phy2:forearm")); TXT(c, "TENDONS", 260, 60, 64, TEND, tn); arrow(c, 105, 42, -55, 62, TEND, 12, tn); TXT(c, "like strings", 260, 110, 40, WHITE, e.a(t, "phy3:strings"))
def p_fing(t, e):
    w = 14 * math.sin(t * 16); kw = dict(expr="happy", anchor=(170, -600))
    if t < e.w("phy1$") or t > e.w("phy4"): kw.update(hand=(170, -600 + w), hand2=(-170, -600 - w))
    if t > e.w("pat2"): kw.update(hand=(180, -560 - 70 * math.sin(t * 7)), hand2=(-180, -560 + 70 * math.sin(t * 7)), legs=run_legs(t, .5, 1.2))
    return kw
def o_fing(c, t, e, k):
    if t > e.K.TB1:       # puppet strings
        for x in (330 - 190, 330 + 190, 330): c.move_to(x, 0); c.line_to(x, 1700 - 600 * 1.05 if x != 330 else 760); A.rgba(c, INK, .75 * p(t, e.K.TB1, e.K.TB1 + .3)); c.set_line_width(5); c.stroke()
EPS["fingers"] = dict(date="2027-01-14", seed=109, hook=("YOUR FINGERS HAVE", "NO MUSCLES", 2, 0), content=c_fing, pat=p_fing, over=o_fing,
 segs=[("pat1", "How strong are the muscles in my fingers?", .2, 0), ("phy1", "Trick question. There are none!", .2, 0), ("phy2", "The muscles that move them sit in your forearm, and in the palm of your hand.", .25, 0), ("phy3", "They pull on long tendons. Like strings on a puppet.", .3, 0),
  ("phy4", "Wiggle your fingers and look at your forearm. You'll see it move.", .35, 0), ("pat2", "I'm a puppet!", .15, 0), ("phy5", "Your own puppet!", 1.0, 0)],
 stamps=[("phy4:look", "TRY IT NOW", YEL, "pat2")], end=[("pat2", "LIKE A PUPPET", YEL, None)], music=[("pat1", "G"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("phy1:none", "sting", .35), ("phy3:strings", "pop", .5)],
 title="There are no muscles in your fingers", text="The muscles that move your fingers sit in your forearm and palm. Wiggle your fingers and watch your forearm move! Follow for more body facts. #hands #tendons #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 10 calf cramp
def c_cramp(c, t, e):
    cr = 1 - eio(e.a(t, "phy3:breaks", .7)); st = eio(e.a(t, "phy3", .8)); a4 = e.a(t, "phy4"); a1 = 1 - a4
    if a1 > 0:
        def f():
            an = (250, 40); ta = math.radians(35 - 62 * st); toe = (an[0] + 165 * math.sin(ta) + 0, an[1] - 165 * math.cos(ta)); sh = 5 * cr * math.sin(t * 60)
            union(c, [([(-440, -20), (-190, -10)], 140), ([(-190, -10), an], 88), ([an, toe], 58), ([(270, 62)], 78)], SK)
            q = [(-170, 40 + sh), (-60 - 20 * cr, 74 + sh), (70, 48), (250, 66)]; w = 62 + 40 * cr - 16 * st
            c.save(); smooth(c, q); A.rgba(c, INK); c.set_line_width(16); c.stroke(); smooth(c, [(60, 50), (160, 52), (262, 70)]); A.rgba(c, TEND); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
            m = [(-175, 34 + sh), (-120 + 10 * cr, 34 + w * .72 + sh), (-40 - 30 * cr, 40 + w + sh), (40 - 50 * cr, 42 + w * .6), (90 - 30 * cr + 30 * st, 52), (0, 34 + sh), (-90, 22 + sh)]
            smooth(c, m, True); fo(c, C.mix((.85, .3, .3), (1, .12, .12), cr), 8); C.glow_blob(c, -60, 80, 190, RED if cr > .3 else GREEN, (.7 + .4 * math.sin(t * 9)) * max(cr, .7))
            for i in range(4): smooth(c, [(-150, 34 + i * w * .2), (-50, 44 + i * w * .26), (50, 46 + i * 8)]); A.rgba(c, (1, .7, .65), .5); c.set_line_width(4); c.stroke()
            N = [(-430, -52), (-200, -46), (-110, 0), (-60, 50)]; smooth(c, N); A.rgba(c, INK, .6); c.set_line_width(18); c.stroke(); smooth(c, N); A.rgba(c, NERV); c.set_line_width(10); c.stroke(); pulses(c, N, t, 6 if cr > .3 else 2, 2.2 if cr > .3 else .6, r=36)
            if st > 0: arrow(c, 345, -80, 235, -100, GREEN, 16, st)
        fade(c, a1, f); TXT(c, "NERVE KEEPS FIRING", -170, -170, 50, NERV, a1 * e.io(t, "phy2:firing", "phy3")); TXT(c, "LOCKED", -60, 250, 84, RED, a1 * e.io(t, "phy2:locks", "phy3")); TXT(c, "STRETCH: TOES UP", -60, 250, 66, GREEN, a1 * e.a(t, "phy3"))
    if a4 > 0:
        def g():
            c.arc(-250, -30, 150, 0, 6.2832); A.rgba(c, (.97, .93, .72)); c.fill(); c.arc(-190, -70, 135, 0, 6.2832); A.rgba(c, (.05, .06, .13)); c.fill()
            rnd = random.Random(4)
            for _ in range(22): c.arc(rnd.uniform(-440, 440), rnd.uniform(-300, 320), rnd.uniform(2, 5), 0, 6.2832); A.rgba(c, WHITE, .5 + .4 * math.sin(t * 3 + _)); c.fill()
            TXT(c, "3:00", 190, -90, 150, CYAN)
        fade(c, a4, g); TXT(c, "WHY AT NIGHT? UNCLEAR", 0, 170, 60, YEL, e.a(t, "phy4:nobody")); TXT(c, "tired muscles · age", 0, 240, 50, WHITE, e.a(t, "phy4:tired"))
def p_cramp(t, e):
    if t < e.w("phy1$"): j = 14 * math.sin(t * 40) * math.exp(-t); return dict(expr="hurt", legs={45: (45, -70, 30 + j, -110, 0)}, hand=(130, -250), hand2=(-190, -600), anchor=(75, -150))
    return dict(expr="hurt" if t < e.w("phy3:breaks") else "happy" if t < e.w("pat2") or t > e.w("phy5") else "worried", anchor=(60, -140))
def o_cramp(c, t, e, k):
    if k < .5: C.glow_blob(c, e.K.PK[0], e.K.PK[1], 150, RED, (1 - 2 * k) * (1.1 + .4 * math.sin(t * 12)) * (t < e.w("phy1$")))
EPS["cramp"] = dict(date="2027-01-15", seed=110, hook=("CALF CRAMP", "AT 3 AM?", 2, 1), content=c_cramp, pat=p_cramp, over=o_cramp, shakes=[("phy2:locks", 14)],
 segs=[("pat1", "Aaah! My calf!", .15, 0), ("phy1", "Quick, pull your toes up!", .15, 0), ("phy2", "In a cramp, the nerve keeps firing. The muscle locks, and won't let go.", .25, 0), ("phy3", "Stretching it usually breaks the cramp.", .5, 0),
  ("phy4", "Why at night? Nobody knows for sure. Tired muscles and age seem to play a role.", .35, 0), ("pat2", "Can I prevent it?", .15, 0), ("phy5", "Stretching before bed may help, but studies disagree.", .9, 0)],
 end=[("phy5", "TRY: STRETCH BEFORE BED", GREEN, None)], tint=lambda t, e: (0, .4 * e.io(t, "phy2", "phy3:breaks"), e.a(t, "phy4")), music=[("pat1", "W"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("pat1", "sting", .55), ("phy2:locks", "thud", .8), ("phy3:breaks", "pop", .5)],
 title="Calf cramp at 3 AM? Do this", text="Calf cramp at night? Pull your toes up and hold. Stretching before bed may help, but the studies disagree (Hallegraeff et al., 2012 vs Coppin et al., 2005). Often, or with swelling or weakness? Get it checked. Follow for more. General information, not personal medical advice. #legcramps #calfcramp #sleep #physiotherapy #anatomy")
