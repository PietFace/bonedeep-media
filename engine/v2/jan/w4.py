from art import *
EPS = {}

# ---------------------------------------------------------------- 16 stapes
def stapes(c, a=1.0, col=BONE):
    c.save(); smooth(c, [(-6, -4), (-40, 30), (-58, 78)]); A.rgba(c, INK, a); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, [(6, -4), (40, 30), (58, 78)]); c.stroke()
    ell(c, 0, 90, 84, 17); fo(c, col, 8, a); c.arc(0, -22, 22, 0, 6.2832); fo(c, col, 8, a)
    for sg in (-1, 1): smooth(c, [(sg * 6, -4), (sg * 40, 30), (sg * 58, 80)]); A.rgba(c, col, a); c.set_line_width(14); c.stroke()
    c.restore()
def ear(c, t, amp):
    v = amp * math.sin(t * 38); rnd = random.Random(1)
    c.rectangle(-480, -460, 960, 860); A.rgba(c, (.42, .28, .24)); c.fill()
    for _ in range(70): c.arc(rnd.uniform(-470, 470), rnd.uniform(-440, 370), rnd.uniform(4, 13), 0, 6.2832); A.rgba(c, (.34, .22, .19)); c.fill()
    smooth(c, [(-520, -60), (-300, -80), (-150, -95), (-120, 0), (-150, 110), (-300, 90), (-520, 80)]); A.rgba(c, (.12, .08, .1)); c.fill()                 # canal
    smooth(c, [(-140, -110), (-60, -190), (90, -190), (170, -90), (170, 90), (80, 150), (-60, 150), (-130, 110)], True); A.rgba(c, (.16, .10, .13)); c.fill()    # middle ear
    d = 9 * v; smooth(c, [(-128, -112), (-150 + d, 0), (-136, 116)]); A.rgba(c, INK); c.set_line_width(22); c.stroke(); smooth(c, [(-128, -112), (-150 + d, 0), (-136, 116)]); A.rgba(c, (.98, .75, .72)); c.set_line_width(12); c.stroke()
    union(c, [([(-140 + d, 0), (-105, -70), (-75, -130)], 22), ([(-72, -140)], 58)], BONE); union(c, [([(-18, -128)], 52), ([(-18, -120), (0, -40), (42 + d * .8, 2)], 22), ([(-30, -138), (20, -150)], 24)], (.90, .85, .72))
    c.save(); c.translate(62 + d, 4); c.rotate(-1.5708); c.scale(.62, .62); stapes(c, 1, (1, .95, .7)); c.restore()
    P = [(285 + 140 * (1 - i / 60) * math.cos(3.6 + i * .27), 60 + 128 * (1 - i / 60) * math.sin(3.6 + i * .27)) for i in range(56)]      # cochlea
    union(c, [([(148, -14), (170, 0), P[0]], 70)], (.62, .55, .85), 12); smooth(c, P); A.rgba(c, INK); c.set_line_width(48); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, P); A.rgba(c, (.62, .55, .85)); c.set_line_width(34); c.stroke()
    if amp > 0: pulses(c, P, t, 4, .7, CYAN, 30, amp)
    for i in range(4):
        x = -480 + ((t * 260 + i * 95) % 380); a = amp * (1 - (x + 480) / 420); c.arc(x - 60, 5, 74, -.7, .7); A.rgba(c, CYAN, max(0, a)); c.set_line_width(9); c.stroke()
def c_stapes(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        z = eio(p(t, e.w("phy1:zoom") - .3, e.w("phy2") + .3))
        def f():
            c.save(); s = 1 + 5 * z; c.scale(s, s); c.translate(0, 0); al = 1 - p(z, .5, .95)
            if al > 0: fade(c, al, lambda: at(c, -28, 0, 1.4, lambda: sidehead(c)))
            c.restore(); k = p(z, .6, 1)
            if k > 0:
                at(c, -200, 10, 2.1 * k, lambda: stapes(c)); at(c, 235, 60, k, lambda: (ell(c, 0, 0, 150, 48), fo(c, (.98, .96, .90), 8), smooth(c, [(-110, -8), (0, -20), (110, -8)]), A.rgba(c, WHITE, .8), c.set_line_width(8), c.stroke()))
                TXT(c, "rice", 235, 165, 48, WHITE, k * e.a(t, "phy2:rice")); TXT(c, "STAPES", -200, -150, 72, YEL, k * e.a(t, "phy2:stapes"))
                m = e.a(t, "phy2:three"); 
                if m > 0:
                    for x in (-376, -24): c.move_to(x, 252); c.line_to(x, 288); A.rgba(c, CYAN, m); c.set_line_width(7); c.stroke()
                    c.move_to(-376, 270); c.line_to(-24, 270); c.stroke(); TXT(c, "~3 mm", -200, 330, 52, CYAN, m)
        fade(c, a1, f)
    a2 = e.a(t, "phy3")
    if a2 > 0:
        fade(c, a2, lambda: ear(c, t, e.a(t, "phy3:sound", .4))); TXT(c, "EARDRUM", -300, -140, 44, WHITE, e.io(t, "phy3:eardrum", "phy4")); TXT(c, "3 TINY BONES", 60, -235, 50, YEL, e.io(t, "phy3:three", "phy4")); TXT(c, "INNER EAR", 290, 255, 48, (.85, .8, 1), e.a(t, "phy4:inner"))
        k = e.a(t, "phy4:stapes" if False else "phy4"); C.glow_blob(c, 90, 4, 120, YEL, k * (.6 + .4 * math.sin(t * 12))); TXT(c, "STAPES", 20, 175, 46, YEL, k)
def p_stapes(t, e): return dict(expr="worried" if t < e.w("phy1") else "happy", hand=(165, -690) if t < e.w("phy1$") or t > e.w("pat2") else None, anchor=(145, -735))
def o_stapes(c, t, e, k):
    if k < .5:
        for i in range(3): u = (t * 1.4 + i / 3) % 1; c.arc(330 + 150 * 1.05, 1700 - 735 * 1.05, 40 + 120 * u, -1.1, .9); A.rgba(c, (.1, .6, .9), (1 - u) * (1 - 2 * k)); c.set_line_width(10); c.stroke()
EPS["stapes"] = dict(date="2027-01-25", seed=116, hook=("YOUR SMALLEST BONE", "IS LISTENING", 2, 1), content=c_stapes, pat=p_stapes, over=o_stapes,
 segs=[("pat1", "What's the smallest bone I've got?", .2, 0), ("phy1", "It's in your ear. Zoom in!", .3, 0), ("phy2", "The stapes. About three millimeters. Smaller than a grain of rice!", .3, 0), ("phy3", "Sound makes your eardrum shake. Three tiny bones pass it on.", .3, 0),
  ("phy4", "The last one knocks on your inner ear. That's how you're hearing me right now.", .4, 0), ("pat2", "Say something!", .15, 0), ("phy5", "Something.", 1.3, 0)],
 end=[("phy5", "THANKS, STAPES!", YEL, None)], music=[("pat1", "G"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("phy1:zoom", "whoosh", .8, .9), ("phy2:three", "tick", .6), ("phy4", "tick", .7)],
 title="Your smallest bone is listening", text="The stapes in your ear is only about 3 mm long, and you need it to hear this video. Follow for more body facts. #stapes #ear #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 17 lactic acid
def c_lactic(c, t, e):
    a1 = 1 - e.a(t, "phy4")
    if a1 > 0:
        X = [(-390, "0h"), (-250, "1h"), (-60, "24h"), (140, "48h"), (340, "72h")]; y0 = 225
        def f():
            c.move_to(-420, -170); c.line_to(-420, y0); c.line_to(420, y0); A.rgba(c, GREY); c.set_line_width(6); c.stroke()
            for x, l in X: c.move_to(x, y0); c.line_to(x, y0 + 14); c.stroke(); TXT(c, l, x, y0 + 58, 38, WHITE)
            TXT(c, "time after workout (not to scale)", 0, y0 + 102, 26, GREY, bold=False, shadow=False)
            def curve(fn, k, col, x0, x1):
                if k <= 0: return
                n = 60; pts = [(x0 + (x1 - x0) * i / n * k, y0 - 4 - fn((i / n) * k)) for i in range(n + 1)]
                c.move_to(pts[0][0], y0); [c.line_to(*q) for q in pts]; c.line_to(pts[-1][0], y0); c.close_path(); A.rgba(c, col, .22); c.fill(); smooth(c, pts[::3] + [pts[-1]]); A.rgba(c, col); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.arc(*pts[-1], 13, 0, 6.2832); A.rgba(c, WHITE); c.fill()
            curve(lambda u: 310 * math.exp(-u * 4.6), p(t, e.w("phy1") + .6, e.w("phy2:hour") + .3), CYAN, -390, -190)
            curve(lambda u: 300 * math.exp(-((u - .56) / .24) ** 2), p(t, e.w("phy3"), e.w("phy3:later") + .2), RED, -250, 400)
        fade(c, a1, f); TXT(c, "LACTIC ACID", -235, -185, 50, CYAN, a1 * e.a(t, "phy2")); TXT(c, "SORENESS", 130, -110, 56, RED, a1 * e.a(t, "phy3:peaks"))
    a2 = e.a(t, "phy4")
    if a2 > 0:
        h = eio(e.a(t, "phy4:repair", 1.2))
        def g():
            for r in range(3):
                y = -120 + r * 125; rrect(c, -420, y - 48, 840, 96, 46); c.save(); c.clip_preserve(); A.rgba(c, C.mix((.80, .36, .36), (.90, .42, .40), h)); c.fill()
                for i in range(30): c.rectangle(-420 + i * 29, y - 50, 12, 100); A.rgba(c, (.58, .16, .19)); c.fill()
                c.restore(); rrect(c, -420, y - 48, 840, 96, 46); A.rgba(c, INK); c.set_line_width(8); c.stroke()
                for j, x in enumerate((-240, 40, 260)):
                    xx = x + r * 40 - 40; q = [(xx - 14, y - 44), (xx + 16, y - 16), (xx - 12, y + 10), (xx + 14, y + 42)]
                    c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; A.rgba(c, (.1, .02, .04), 1 - h); c.set_line_width(20); c.stroke(); C.glow_blob(c, xx, y, 80, RED if h < .5 else GREEN, .9 * max(1 - h, .6 * h))
        fade(c, a2, g); TXT(c, "TINY DAMAGE" if h < .5 else "REPAIR", 0, -205, 68, RED if h < .5 else GREEN, a2)
def p_lactic(t, e):
    if t < e.w("phy1$"): w = .25 + .12 * math.sin(t * 9); return dict(expr="hurt", squat=w, hand=(95, -330), hand2=(-95, -330), anchor=(50, -260), legs={-45: (0, -14 * max(0, math.sin(t * 5)), 0, -26 * max(0, math.sin(t * 5)), 0)})
    kw = dict(expr="worried" if t < e.w("phy5:adapt") else "happy", anchor=(50, -260))
    if t > e.w("phy5:next"): kw["legs"] = run_legs(t, .7, 2)
    return kw
def o_lactic(c, t, e, k):
    if k < .5 and t < e.w("phy1$"):
        for sx in (-45, 45): C.glow_blob(c, 330 + sx * 1.05, 1700 - 270 * 1.05, 95, RED, (1 - 2 * k) * (1.1 + .4 * math.sin(t * 10)))
EPS["lactic"] = dict(date="2027-01-26", seed=117, hook=("“I'M SORE FROM", "LACTIC ACID!”", 2, 0), content=c_lactic, pat=p_lactic, over=o_lactic,
 segs=[("pat1", "Ow, my legs! It's the lactic acid!", .2, 0), ("phy1", "Let's look at the clock.", .15, 0), ("phy2", "Lactic acid is mostly gone about an hour after your workout.", .3, 0), ("phy3", "But the soreness peaks one to three days later. That doesn't add up!", .35, 0),
  ("phy4", "More likely? Tiny damage in the muscle fibers, and the repair work that follows.", .5, 0), ("pat2", "So I broke my legs?", .15, 0), ("phy5", "No! Your muscles adapt. Next time, it'll hurt less.", .9, 0)],
 stamps=[("phy3:doesn't", "MYTH", GREEN, "phy4")], end=[("phy5:next", "NEXT TIME: LESS SORE", GREEN, None)], music=[("pat1", "W"), ("phy2", "E"), ("phy4", "G"), ("pat2", "U")], sfx=[("pat1", "sting", .4), ("phy2:hour", "pop", .5), ("phy3:peaks", "riser", .3, .5), ("phy4:repair", "pop", .5)],
 title="Is lactic acid making you sore?", text="\"I'm sore from the lactic acid.\" Myth! It's mostly cleared within about an hour. Soreness peaks 1 to 3 days later. Source: Schwane et al., 1983. Follow for more myths. #musclesoreness #doms #gym #mythbusting #physiotherapy")

# ---------------------------------------------------------------- 18 thumb
def bent(c, k, push=1.0, t=0):
    """side view from the thumb side: forearm up, wrist flexed to the right, thumb pressed down to the forearm"""
    w = 1.05 * k; W0 = (0, 0); d = lambda L, o=0: (W0[0] + L * math.sin(w) + o * math.cos(w), W0[1] - L * math.cos(w) + o * math.sin(w))
    for o, ln in ((-26, 262), (-6, 285), (16, 270)): union(c, [([d(110, o), d(190, o * 1.05), d(ln, o * 1.1 + 8 * k)], 40)], (.93, .74, .60))
    union(c, [([(0, 420), (0, 60), W0], 116), ([W0, d(70), d(135)], 104)], SK)
    A.rgba(c, SKD, .8 * k); c.set_line_width(5); smooth(c, [(20, -28), (36, 2), (52, 22)]); c.stroke()
    TH = [d(30, 20), d(75, 78), d(140, 105)]; tg = [d(34, 22), (150, 78), (82, 196)]
    q = [tuple(x + (y - x) * k for x, y in zip(u, v)) for u, v in zip(TH, tg)]
    if push > 0: fx, fy = q[1][0] + 34, q[1][1] + 26; union(c, [([(fx + 330, fy - 70), (fx + 190, fy - 52), (fx + 84, fy - 4), (fx + 16, fy + 6)], 50)], (.86, .66, .52), 12, push); smooth(c, [(fx + 14, fy - 10), (fx + 40, fy - 14)]); A.rgba(c, (1, .88, .82), push); c.set_line_width(13); c.stroke()
    union(c, [(q, 50)], SK); union(c, [([q[0], ((q[0][0] * 2 + q[1][0]) / 3, (q[0][1] * 2 + q[1][1]) / 3)], 52)], SK, 0)
    g = math.atan2(q[2][1] - q[1][1], q[2][0] - q[1][0]); c.save(); c.translate(q[2][0] + 6, q[2][1]); c.rotate(g); rrect(c, -14, -26, 34, 20, 9); A.rgba(c, (1, .88, .82)); c.fill(); c.restore()
    return q[-1]
def c_thumb(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        k = eio(e.a(t, "phy1:bend", .9)); x = [None]
        def f(): c.translate(-190, 0); x[0] = bent(c, k, 1, t)
        fade(c, a1, f); C.glow_blob(c, -190 + x[0][0], x[0][1], 110, YEL, a1 * e.a(t, "pat1") * (.7 + .3 * math.sin(t * 8))); TXT(c, "BEIGHTON SCORE", 215, -215, 50, YEL, a1 * e.a(t, "phy2:beighton")); TXT(c, "1 of 5 moves", 215, -160, 40, WHITE, a1 * e.a(t, "phy2:beighton"))
    a2 = e.io(t, "phy3", "phy4")
    if a2 > 0:
        for i in range(30):
            on = i % 3 == 0 and i < 30; k = a2 * p(t, e.w("phy3") + i * .025, e.w("phy3") + i * .025 + .2); person_dot(c, -370 + (i % 10) * 82, -90 + (i // 10) * 105, 1.6, YEL if on and t > e.w("phy3:one") else (.35, .42, .55), k)
        TXT(c, "~1 IN 3 YOUNG ADULTS", 0, -205, 66, YEL, a2 * e.a(t, "phy3:one")); TXT(c, "Antonio & Magalhaes, 2018 · ~390 young adults", 0, 290, 28, GREY, a2, bold=False, shadow=False)
    a3 = e.a(t, "phy4")
    if a3 > 0:
        for i, (w, l, col) in enumerate((("phy4:bendy", "JUST BENDY? OFTEN HARMLESS", GREEN), ("phy4:pain", "LOTS OF PAIN? CHECK", ORG), ("phy4:dislocations", "DISLOCATIONS? CHECK", RED))):
            k = eo(e.a(t, w)); y = -130 + i * 145; rrect(c, -430 - 60 * (1 - k), y - 62, 860, 116, 28); A.rgba(c, (.15, .2, .3), k); c.fill(); c.arc(-370, y - 4, 24, 0, 6.2832); A.rgba(c, col, k); c.fill(); TXT(c, l, -325, y + 14, 44, WHITE, k, align="l")
def p_thumb(t, e):
    if t < e.K.TX1: return dict(expr="worried", hand=(40, -560), hand2=(-60, -520), anchor=(0, -550))
    return dict(expr="happy", hand=(170, -640) if t > e.w("pat2") else None, anchor=(0, -550))
EPS["thumb"] = dict(date="2027-01-27", seed=118, open=.9, hook=("CAN YOUR THUMB", "DO THIS?", 2, 1), content=c_thumb, pat=p_thumb,
 segs=[("phy1", "Can you bend your thumb down to your forearm?", .25, 0), ("pat1", "Whoa, like this?!", .2, 0), ("phy2", "That's one move from the Beighton score, a test for very flexible joints.", .3, 0), ("phy3", "In one survey of young adults, about one in three could do it.", .35, 0),
  ("phy4", "Being bendy is often harmless. But lots of pain, or dislocations? Get it checked.", .4, 0), ("pat2", "Party trick!", .15, 0), ("phy5", "Just don't force it. Can you do it? Tell me!", .9, 0)],
 end=[("phy5:can", "YES OR NO?", YEL, None)], music=[("phy1", "G"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("phy1:bend", "riser", .3, .5), ("pat1", "sting", .3), ("phy3:one", "pop", .6)],
 title="Can your thumb touch your forearm?", text="Gently help your thumb toward your forearm. Does it touch? Yes or no 👇 Don't force it. It's one of the moves in the Beighton score for joint flexibility. Source: Antonio & Magalhaes, 2018. Follow for more body tests. General information, not personal medical advice. #hypermobility #flexible #testyourself #physiotherapy")

# ---------------------------------------------------------------- 19 brain feels no pain
def c_bpain(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        pk = .5 + .5 * math.sin((t - e.w("phy2")) * 3)
        def f():
            at(c, -40, 60, .95, lambda: brain(c)); x, y = 70, -175 - 60 * pk
            c.move_to(x + 260, y - 170); c.line_to(x, y); A.rgba(c, INK); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.move_to(x + 260, y - 170); c.line_to(x, y); A.rgba(c, (.82, .86, .9)); c.set_line_width(13); c.stroke(); c.move_to(x + 260, y - 170); c.line_to(x + 130, y - 85); A.rgba(c, CYAN); c.set_line_width(26); c.stroke()
        fade(c, a1, f); TXT(c, "PAIN SENSORS: 0", -215, -235, 52, GREEN, a1 * e.a(t, "phy2:no")); TXT(c, "patient awake", 300, 300, 46, WHITE, a1 * e.a(t, "phy2:awake"))
    a2 = e.io(t, "phy3", "phy4")
    if a2 > 0:
        L = [("phy3:membranes", "MEMBRANES", (1, .45, .5), 344, 262), ("phy3:blood", "BLOOD VESSELS", (1, .25, .3), 0, 0), ("phy3:muscles", "MUSCLES", (.9, .4, .3), 0, 0)]
        def g():
            c.translate(-145, 40); at(c, 0, 20, .82, lambda: brain(c)); O = [(-265, 70), (-285, -40), (-225, -165), (-110, -222), (20, -232), (150, -205), (238, -115), (262, 0), (250, 130), (170, 190)]
            m = e.a(t, "phy3:membranes"); smooth(c, O); A.rgba(c, (1, .5, .55), .35 + .65 * m); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            v = e.a(t, "phy3:blood")
            for q in ([(-250, 20), (-200, -110), (-90, -170), (10, -150)], [(-120, -165), (-60, -110), (-80, -40)], [(230, 60), (190, -80), (90, -160), (30, -150)], [(120, -140), (110, -70), (150, -20)]): smooth(c, q); A.rgba(c, RED, v); c.set_line_width(11 + 3 * math.sin(t * 7)); c.stroke()
            u = e.a(t, "phy3:muscles"); 
            if u > 0:
                O2 = [(int(x * 1.14), int(y * 1.14)) for x, y in O]
                for i0, i1 in ((0, 3), (6, 10)): smooth(c, O2[i0:i1]); A.rgba(c, MUS, u); c.set_line_width(28); c.stroke()
        fade(c, a2, g)
        for i, (w, l, col, *_r) in enumerate(L): k = e.a(t, w); TXT(c, l, 336, -120 + i * 90, 28, col, a2 * k)
    a3 = e.a(t, "phy4")
    if a3 > 0:
        def h():
            duo.skeleton(c, -40, 345, .74); at(c, -40, -275, .24, lambda: brain(c, [(0, 0, 220, YEL, .9)]))
            for q in ([(-130, 60), (-80, -80), (-40, -200)], [(50, 60), (20, -80), (-40, -200)], [(-80, 300), (-60, 100), (-40, -200)], [(4, 300), (-20, 100), (-40, -200)]): pulses(c, q, t, 2, .9, (1, .35, .35), 38)
        fade(c, a3, h); TXT(c, "PAIN FROM", 280, -60, 48, WHITE, a3); TXT(c, "EVERYWHERE", 280, 0, 46, RED, a3); TXT(c, "...except itself", 290, 60, 40, YEL, e.a(t, "phy4:just"))
def p_bpain(t, e):
    if t < e.w("phy1$"): return dict(expr="hurt", hand=(140, -690), hand2=(-140, -690), anchor=(0, -760))
    return dict(expr="worried" if t < e.w("phy4") or e.w("pat2") < t < e.w("phy5") or t > e.w("phy5:sudden") else "happy", anchor=(0, -760))
def o_bpain(c, t, e, k):
    if k < .5 and t < e.w("phy1$"):
        u = 1 - 2 * k
        for i in range(3): x = 230 + i * 100; y = 745 + 18 * math.sin(t * 14 + i * 2); c.move_to(x + 14, y - 50); c.line_to(x - 12, y - 14); c.line_to(x + 12, y - 14); c.line_to(x - 14, y + 26); A.rgba(c, INK, u); c.set_line_width(24); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); A.rgba(c, YEL, u); c.set_line_width(12); c.stroke()
EPS["brainpain"] = dict(date="2027-01-28", seed=119, hook=("YOUR BRAIN", "FEELS NO PAIN", 2, 1), content=c_bpain, pat=p_bpain, over=o_bpain,
 segs=[("pat1", "Ow, my head! Is that my brain?", .2, 0), ("phy1", "No. Your brain can't feel pain!", .15, 0), ("phy2", "It has no pain sensors. Surgeons can even operate on it while you're awake.", .3, 0), ("phy3", "A headache comes from around it: the membranes, blood vessels, and muscles.", .35, 0),
  ("phy4", "So your brain notices pain from your whole body. Just not its own.", .4, 0), ("pat2", "So headaches are harmless?", .15, 0), ("phy5", "Mostly. But a sudden, worst ever headache? Get help right away.", .9, 0)],
 end=[("phy5:sudden", "SUDDEN + WORST EVER?", RED, "phy5:get"), ("phy5:get", "GET HELP RIGHT AWAY", RED, None)], music=[("pat1", "W"), ("phy2", "E"), ("phy4", "G"), ("pat2", "G")], sfx=[("pat1", "sting", .5), ("phy2:no", "pop", .5), ("phy3:membranes", "tick", .5), ("phy3:blood", "tick", .5), ("phy3:muscles", "tick", .5)],
 title="Your brain can't feel pain", text="Your brain tissue has no pain sensors. Headaches come from the structures around it. A sudden, worst-ever headache is an emergency. Source: BrainFacts.org (Society for Neuroscience). Follow for more body facts. General information, not personal medical advice. #brain #headache #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 20 side stitch
def torso(c, t, irr, br, bounce, meal):
    B = [(-120, -330), (-215, -270), (-235, -120), (-200, 60), (-215, 230), (-200, 380), (200, 380), (215, 230), (200, 60), (235, -120), (215, -270), (120, -330)]
    smooth(c, B, True); fo(c, SK, 11); y = bounce
    for sg in (-1, 1): smooth(c, [(sg * 28, -290), (sg * 130, -270), (sg * 165, -120), (sg * 150, 10), (sg * 60, -20), (sg * 30, -100)], True); fo(c, (.95, .66, .68), 6)
    for sg in (-1, 1):
        for i in range(6): yy = -270 + i * 46; w = 140 + 8 * i - 3 * i * i; smooth(c, [(sg * 12, yy + 10), (sg * w * .7, yy - 6), (sg * w, yy + 26)]); A.rgba(c, INK, .8); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, [(sg * 12, yy + 10), (sg * w * .7, yy - 6), (sg * w, yy + 26)]); A.rgba(c, BONE); c.set_line_width(12); c.stroke()
    rrect(c, -14, -280, 28, 220, 12); fo(c, BONE, 5); dy = 26 * br
    c.move_to(-165, 40 + y); c.curve_to(-150, -40 + y + dy, -20, -20 + y + dy, 70, -8 + y + dy); c.curve_to(40, 60 + y, -80, 90 + y, -165, 100 + y); c.close_path(); fo(c, (.60, .22, .20), 7)   # liver (viewer's left)
    s = 1 + .35 * meal; c.save(); c.translate(80, 60 + y); c.scale(s, s); smooth(c, [(-20, -50), (50, -60), (75, 0), (40, 50), (-40, 46), (-30, 20), (10, 0)], True); fo(c, (.95, .70, .62), 7); c.restore()
    P = [(-150, 170), (-150, 330), (150, 330), (150, 170)]; union(c, [([(-140, 150 + y), (-140, 310 + y), (0, 325 + y), (140, 310 + y), (140, 150 + y), (0, 140 + y), (-130, 150 + y)], 44)], (.90, .62, .60), 9); union(c, [([(-90, 200 + y), (90, 210 + y), (-80, 240 + y), (90, 265 + y)], 28)], (.96, .72, .68), 8)
    smooth(c, [(-185, 40), (-120, -45 + dy), (0, -30 + dy), (120, -45 + dy), (185, 40)]); A.rgba(c, INK); c.set_line_width(24); c.stroke(); smooth(c, [(-185, 40), (-120, -45 + dy), (0, -30 + dy), (120, -45 + dy), (185, 40)]); A.rgba(c, MUS); c.set_line_width(14); c.stroke()
    if irr > 0:
        q = [(-120, -10), (-188, 60), (-192, 200), (-180, 330), (0, 362), (180, 330), (192, 200), (188, 60), (120, -10)]; smooth(c, q); A.rgba(c, C.mix(CYAN, RED, .0), irr); c.set_line_width(12); c.stroke()
def c_stitch(c, t, e):
    irr = e.a(t, "phy2:lining"); bn = 13 * abs(math.sin(t * 7)) * (1 - e.a(t, "phy4", .6)); br = math.sin(t * (5 if t < e.w("phy4") else 2)) * (.4 if t < e.w("phy4") else 1); meal = e.a(t, "phy3:big", .5) * (1 - e.a(t, "phy4"))
    at(c, -170, 0, .96, lambda: torso(c, t, irr, br, bn, meal)); x, y = -170 - 178, 95; r = e.a(t, "phy2:irritated") * (1 - .75 * e.a(t, "phy4:fades", .8)); C.glow_blob(c, x, y, 130, RED, r * (1.2 + .5 * math.sin(t * 9)))
    TXT(c, "CAUSE: NOT SURE", 270, -200, 39, YEL, e.io(t, "phy2", "phy2:lining")); TXT(c, "BELLY LINING", 275, -130, 54, CYAN, irr * (1 - e.a(t, "phy3"))); TXT(c, "irritated", 275, -75, 44, RED, e.io(t, "phy2:irritated", "phy3"))
    TXT(c, "BIG MEAL", 275, -110, 60, ORG, e.io(t, "phy3:big", "phy4")); TXT(c, "SUGARY DRINK", 270, -30, 43, ORG, e.io(t, "phy3:sugary", "phy4"))
    for i, (w, l) in enumerate((("phy4", "SLOW DOWN"), ("phy4:breathe", "BREATHE DEEP"), ("phy4:press", "PRESS ON IT"))): k = e.a(t, w); tick(c, 95, -130 + i * 95, 20, GREEN, k); TXT(c, l, 132, -112 + i * 95, 39, WHITE, k, align="l")
def p_stitch(t, e):
    if t < e.w("phy1$"): return dict(expr="hurt" if t > .15 else "happy", hand=(-105, -430), hand2=(-150, -470), legs=run_legs(t, 1.0 if t < 1.2 else .3, 2.6), anchor=(-100, -430))
    return dict(expr="worried" if t < e.w("phy4") else "happy", legs=run_legs(t, .9, 2.2) if t > e.w("phy5:hours") else None, anchor=(-100, -430))
def o_stitch(c, t, e, k):
    if k < .5 and t < e.w("phy1$"): C.glow_blob(c, e.K.PK[0], e.K.PK[1], 120, RED, (1 - 2 * k) * (1.3 + .5 * math.sin(t * 12)))
EPS["sidestitch"] = dict(date="2027-01-29", seed=120, hook=("STABBING PAIN", "WHILE RUNNING?", 2, 1), content=c_stitch, pat=p_stitch, over=o_stitch,
 segs=[("pat1", "Ow! Something's stabbing me!", .2, 0), ("phy1", "That's a side stitch.", .15, 0), ("phy2", "Nobody knows the cause for sure. The best theory? The lining around your belly gets irritated as you bounce.", .3, 0), ("phy3", "A big meal or a sugary drink right before makes it more likely.", .3, 0),
  ("phy4", "Slow down, breathe deep, and press on the spot. It usually fades fast.", .4, 0), ("pat2", "And next time?", .15, 0), ("phy5", "After a big meal, wait at least two hours.", .9, 0)],
 end=[("phy5:wait", "WAIT 2 HOURS", GREEN, None)], tint=lambda t, e: (0, .3 * e.io(t, "phy2:irritated", "phy4"), 0), music=[("pat1", "W"), ("phy2", "E"), ("phy4", "G"), ("pat2", "U")], sfx=[("pat1", "sting", .55), ("phy2:irritated", "thud", .5), ("phy4:fades", "pop", .5)],
 title="Side stitch while running? Do this", text="That stabbing pain in your side? Slow down, breathe deep, press on the spot. Not fading, or pain in your chest? Stop and get it checked. Source: Morton & Callister, 2015 (Sports Medicine). Follow for more. General information, not personal medical advice. #running #sidestitch #runningtips #physiotherapy #anatomy")
