from art import *
EPS = {}

# ---------------------------------------------------------------- 11 nerve speed
def c_race(c, t, e):
    a1 = 1 - e.a(t, "phy4")
    if a1 > 0:
        u = lambda v, r: -400 + 760 * eio(p(t, e.w(r), e.w(r) + v))
        def lane(y): c.rectangle(-460, y + 52, 920, 5); A.rgba(c, (.35, .4, .5)); c.fill(); c.rectangle(385, y - 60, 14, 114); A.rgba(c, WHITE); c.fill()
        def f():
            lane(-90); lane(140); x1 = u(1.1, "phy2:up") if t < e.w("phy3") else -400 + 760 * p(t, e.w("phy3"), e.w("phy3") + 1.9) ** 1.6; x2 = -330 if t < e.w("phy3") else -330 + 690 * p(t, e.w("phy3"), e.w("phy3") + 2.21) ** 1.6
            c.move_to(-440, -90); c.line_to(x1, -90); A.rgba(c, NERV, .8); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); C.glow_blob(c, x1, -90, 90, NERV, 1.8); c.arc(x1, -90, 20, 0, 6.2832); A.rgba(c, WHITE); c.fill()
            at(c, x2, 150, .78, lambda: racecar(c, t))
        fade(c, a1, f)
        TXT(c, "NERVE SIGNAL", -440, -165, 42, NERV, a1, align="l"); TXT(c, "RACE CAR", -440, 68, 42, CYAN, a1 * e.a(t, "phy3"), align="l")
        k = eo(p(t, e.w("phy2:four"), e.w("phy2$"))); TXT(c, f"{int(430 * k)} KM/H" if k > 0 else "120 M/S", 0, -225, 100, YEL, a1 * e.a(t, "phy2:hundred")); TXT(c, "~370 km/h", 330, 68, 40, WHITE, a1 * e.a(t, "phy3:car"))
    a2 = e.a(t, "phy4")
    if a2 > 0:
        q = [(330, 255), (180, 250), (90, 180), (40, 40), (-40, -60), (-60, -160)]
        def g():
            union(c, [([(20, 20), (60, 230)], 100), ([(-60, -60), (20, 20)], 120), ([(60, 235), (330, 262)], 70)], SK); at(c, -200, -130, .42, lambda: brain(c, [(0, 0, 200, YEL, .5)]))
            q2 = q + [(-130, -140)]
            for col, sp, r, dy in ((NERV, 1.3, 46, -9), ((1, .3, .35), .085, 46, 9)):
                qq = [(x, y + dy) for x, y in q2]; smooth(c, qq); A.rgba(c, INK, .5); c.set_line_width(13); c.stroke(); smooth(c, qq); A.rgba(c, col, .9); c.set_line_width(7); c.stroke()
                if col is NERV: pulses(c, qq, t, 2, sp, col, r)
                else: pulses(c, qq, (t - e.w("phy4")) , 1, sp, col, r)
            C.glow_blob(c, 330, 262, 110, RED, .9)
        fade(c, a2, g); TXT(c, "TOUCH: fast", 285, -90, 46, NERV, a2); TXT(c, "ACHE: ~1 M/S", 285, -20, 46, (1, .4, .45), a2 * e.a(t, "phy4:crawl"))
def p_race(t, e):
    if t < e.w("phy1$"): h = 30 * abs(math.sin(t * 8)); return dict(expr="hurt", legs={45: (20, -80 - h, 30, -110 - h, 0)}, hand=(110, -260), hand2=(-190, -560), anchor=(85, -140))
    return dict(expr="worried" if t < e.w("phy4") else "happy", anchor=(60, -20))
def pr_race(c, t, e, k):
    if k < .98:
        def f(): rrect(c, 470, 1590, 130, 120, 12); fo(c, (.62, .44, .28), 9); c.move_to(470, 1630); c.line_to(600, 1630); A.rgba(c, INK); c.set_line_width(6); c.stroke()
        fade(c, 1 - k, f)
def o_race(c, t, e, k):
    if k < .5: C.glow_blob(c, e.K.PK[0], e.K.PK[1], 120, RED, (1 - 2 * k) * 1.4 * (t < e.w("phy1$")))
EPS["nervespeed"] = dict(date="2027-01-18", seed=111, hook=("YOUR NERVES ARE", "FASTER THAN A RACE CAR", 2, 0), content=c_race, pat=p_race, prop=pr_race, over=o_race, shakes=[("pat1", 16)],
 segs=[("pat1", "Ouch! I stubbed my toe!", .15, 0), ("phy1", "Watch this race.", .15, 0), ("phy2", "Your fastest nerve signals travel up to a hundred and twenty meters per second. That's four hundred and thirty kilometers per hour!", .25, 0), ("phy3", "Faster than a Formula One car.", .5, 0),
  ("phy4", "But the slow pain signals crawl along at about one meter per second.", .4, 0), ("pat2", "So that's why the ache comes later!", .15, 0), ("phy5", "Exactly. First the bump, then the ouch.", .9, 0)],
 end=[("phy5:first", "BUMP... THEN OUCH", YEL, None)], music=[("pat1", "W"), ("phy2", "U"), ("phy4", "E"), ("pat2", "G")], sfx=[("pat1", "thud", .9), ("phy2:up", "whoosh", .7, .8), ("phy3", "whoosh", .8, 1.9)],
 title="Your nerves are faster than a race car", text="Your fastest nerve fibers reach up to 120 m/s (about 430 km/h). The slowest pain fibers: around 1 m/s. That's why the ache comes after the bump. Follow for more body facts. #nerves #bodyfacts #didyouknow #anatomy #physiotherapy")

# ---------------------------------------------------------------- 12 text neck
def c_tneck(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        fl = .55 + .45 * math.sin(t * 1.6); d = math.radians(-8 - 42 * fl); w = e.a(t, "phy2:work")
        def f():
            c.translate(-40, 10)
            smooth(c, [(-150, 345), (-120, 190), (10, 150), (140, 185), (200, 345)]); A.rgba(c, INK); c.set_line_width(20); c.stroke_preserve(); A.rgba(c, (.10, .62, .72)); c.fill()
            nb = (45, 175); up = lambda L, o=0: (nb[0] + L * math.sin(d) + o * math.cos(d), nb[1] - L * math.cos(d) + o * math.sin(d))
            union(c, [([nb, up(80), up(130)], 96)], SK)
            for i in range(7): x, y = up(8 + i * 22, 4 + 6 * math.sin(i / 6 * 3.14)); c.save(); c.translate(x, y); c.rotate(d); rrect(c, -20, -8, 40, 16, 5); fo(c, BONE, 4); c.restore()
            m = [(110, 215), up(30, 40), up(90, 44), up(150, 60)]; smooth(c, m); A.rgba(c, INK); c.set_line_width(38); c.stroke(); smooth(c, m); A.rgba(c, C.mix(MUS, (1, .3, .2), fl)); c.set_line_width(26); c.stroke()
            if w > 0: x, y = up(70, 60); C.glow_blob(c, x, y, 110, ORG, w * (.5 + fl))
            hx, hy = up(215, -20); at(c, hx, hy, .82, lambda: sidehead(c), rot=d * .9)
            rrect(c, -330, 120, 74, 124, 12); fo(c, (.12, .13, .18), 6); rrect(c, -321, 132, 56, 96, 6); A.rgba(c, CYAN, .85); c.fill(); union(c, [([(-90, 270), (-210, 260), (-290, 215)], 44)], SK)
        fade(c, a1, f); TXT(c, "MUSCLES WORK HARDER", 0, -245, 52, ORG, a1 * w)
    a2 = e.io(t, "phy3", "phy4")
    if a2 > 0:
        for i in range(60): person_dot(c, -385 + (i % 15) * 55, -105 + (i // 15) * 66, .92, CYAN, a2 * p(t, e.w("phy3") + i * .012, e.w("phy3") + i * .012 + .2))
        TXT(c, "400+ ADULTS · 1 YEAR", 0, -215, 66, WHITE, a2); k = e.a(t, "phy3:predict"); TXT(c, "NECK ANGLE → PAIN?", -60, 205, 56, WHITE, a2 * e.a(t, "phy3:bent")); cross(c, 330, 188, 34, RED, a2 * k); TXT(c, "NOT A RISK FACTOR", 0, 290, 58, GREEN, a2 * k)
    a3 = e.a(t, "phy4")
    if a3 > 0:
        TXT(c, "WHAT DID MATTER", 0, -200, 62, WHITE, a3)
        for x, w, l in ((-225, "phy4:sleep", "POOR SLEEP"), (225, "phy4:exercise", "LOW ACTIVITY")):
            k = eo(e.a(t, w)); rrect(c, x - 195, -140, 390, 390, 40); A.rgba(c, (.14, .18, .27), a3); c.fill()
            if k <= 0: continue
            def ic():
                if x < 0:
                    rrect(c, -130, 20, 260, 56, 14); fo(c, (.45, .55, .85), 7); rrect(c, -130, -26, 80, 50, 18); fo(c, WHITE, 6); c.rectangle(-140, -50, 14, 160); c.rectangle(126, 10, 14, 100); A.rgba(c, (.6, .45, .3)); c.fill(); c.arc(-30, -8, 32, 0, 6.2832); fo(c, SK, 6)
                    c.arc(80, -90, 36, 0, 6.2832); A.rgba(c, YEL); c.fill(); c.arc(98, -102, 34, 0, 6.2832); A.rgba(c, (.14, .18, .27)); c.fill()
                else: union(c, [([(-30, -40), (-45, 40)], 34), ([(-45, 40), (20, 60), (10, 120)], 26), ([(-45, 40), (-80, 90), (-130, 70)], 26), ([(-30, -30), (40, -10), (70, -50)], 20)], CYAN); c.arc(-10, -90, 32, 0, 6.2832); fo(c, SK, 6)
            at(c, x, 20, k, ic); TXT(c, l, x, 215, 44, YEL, k)
def p_tneck(t, e):
    ph = t < e.w("phy1$") or t > e.w("pat2"); kw = dict(expr="hurt" if t < 1.2 else "worried" if t < e.w("phy4") else "happy", anchor=(80, -420))
    if ph: kw.update(hand=(75, -440), hand2=(-150 + 40 * (t < 1.6), -585 - 0) if t < e.w("phy1$") else None)
    return kw
def o_tneck(c, t, e, k):
    if t < e.K.TX1 or t > e.K.TB0:
        px, pf, s = e.K.pos("pat", k); x, y = px + 75 * s, pf - 440 * s; rrect(c, x - 26 * s, y - 62 * s, 52 * s, 88 * s, 9 * s); fo(c, (.1, .11, .15), 5); rrect(c, x - 19 * s, y - 53 * s, 38 * s, 68 * s, 4); A.rgba(c, CYAN); c.fill()
EPS["textneck"] = dict(date="2027-01-19", seed=112, hook=("“YOUR PHONE IS", "KILLING YOUR NECK”", 2, 0), content=c_tneck, pat=p_tneck, over=o_tneck,
 segs=[("pat1", "Ow! My phone is destroying my neck!", .2, 0), ("phy1", "Let's check that.", .15, 0), ("phy2", "Looking down does make your neck muscles work harder.", .3, 0), ("phy3", "But researchers followed over four hundred adults for a year. How far they bent their neck didn't predict neck pain.", .3, 0),
  ("phy4", "What did? Poor sleep, and too little exercise.", .4, 0), ("pat2", "So I can keep scrolling?", .15, 0), ("phy5", "Sure. Just change position. And go to bed on time!", .9, 0)],
 stamps=[("phy3:didn't", "MOSTLY A MYTH", GREEN, "phy4")], end=[("phy5:bed", "GO TO BED ON TIME", YEL, None)], music=[("pat1", "W"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("pat1", "sting", .4), ("phy4:sleep", "pop", .5), ("phy4:exercise", "pop", .5)],
 title="Is your phone destroying your neck?", text="\"Text neck\": myth or fact? In a one-year study of 457 adults, neck angle while texting didn't predict neck pain. Poor sleep and too little activity did. Source: Correia et al., longitudinal study. Follow for more myths. General information, not personal medical advice. #textneck #neckpain #mythbusting #physiotherapy #posture")

# ---------------------------------------------------------------- 13 chair stand
def chairfront(c, a=1.0):
    for x in (-105, 105): c.rectangle(x - 10, -300, 20, 300); fo(c, (.45, .32, .22), 5, a)
    rrect(c, -140, -330, 280, 36, 10); fo(c, (.62, .45, .3), 7, a); rrect(c, -130, -640, 260, 150, 24); fo(c, (.62, .45, .3), 7, a); 
    for x in (-105, 105): c.rectangle(x - 9, -500, 18, 175); fo(c, (.45, .32, .22), 5, a)
def cnt(t, e):
    a, b = e.w("gap1"), e.w("pat2"); return 14 * p(t, a, b - .1)
def c_chair(c, t, e):
    R_ = [("60–64", 14, 12), ("70–74", 12, 10), ("80–84", 10, 9)]; TXT(c, "BELOW AVERAGE IF UNDER", 0, -215, 54, WHITE, 1)
    a3 = e.a(t, "phy3"); a1 = 1 - a3
    TX = lambda s_, x, y, z, col, a: TXT(c, s_, x, y, z, col, a)
    if a1 > 0:
        TX("AGE", -290, -130, 42, GREY, a1); TX("MEN", 0, -130, 42, CYAN, a1); TX("WOMEN", 280, -130, 42, PINK, a1)
        for i, (g, m, w) in enumerate(R_):
            k = a1 * p(t, e.w("phy2:sixty") + i * .25 - .3, e.w("phy2:sixty") + i * .25); y = -20 + i * 118
            rrect(c, -430, y - 68, 860, 100, 22); A.rgba(c, (.16, .22, .33) if i else (.24, .34, .5), k); c.fill(); TX(g, -290, y + 4, 58, WHITE, k); TX(str(m), 0, y + 8, 78, CYAN, k); TX(str(w), 280, y + 8, 78, PINK, k)
        TXT(c, "CDC STEADI, 30-second chair stand", 0, 330, 28, GREY, a1, bold=False, shadow=False)
    if a3 > 0:
        c.save(); c.rectangle(-480, -280, 960, 80); A.rgba(c, (.055, .08, .14), a3); c.fill(); c.restore()
        u = .5 - .5 * math.cos((t - e.w("phy3")) * 3.2)
        def g():
            an, hp = (-60, 300), (-60 + 190 * u, 40 + 60 * u); kn = (-95 - 0, 110); hp = (kn[0] + 215 * math.sin(u * 1.5) + 10, kn[1] - 215 * math.cos(u * 1.5)); lean = -.55 * math.sin(u * 3.14)
            sh = (hp[0] + 210 * math.sin(lean), hp[1] - 210 * math.cos(lean))
            c.rectangle(110, 125, 190, 24); fo(c, (.62, .45, .3), 6); c.rectangle(278, -110, 22, 240); fo(c, (.62, .45, .3), 6); c.rectangle(124, 150, 18, 160); c.rectangle(278, 150, 18, 160); fo(c, (.45, .32, .22), 5)
            union(c, [([hp, kn], 76), ([kn, an], 54), ([an, (-150, 308)], 38)], (.25, .3, .45)); q = [(kn[0] * .8 + hp[0] * .2 - 6, kn[1] * .8 + hp[1] * .2 - 22 * u), ((kn[0] + hp[0]) / 2 - 14 * (1 - u), (kn[1] + hp[1]) / 2 - 26 * u), (kn[0] * .2 + hp[0] * .8 - 6, kn[1] * .2 + hp[1] * .8 - 20 * u)]
            smooth(c, q); A.rgba(c, INK); c.set_line_width(46); c.stroke(); smooth(c, q); A.rgba(c, MUS); c.set_line_width(34); c.stroke(); C.glow_blob(c, *q[1], 130, GREEN, 1.2)
            union(c, [([hp, sh], 92)], (.10, .62, .72)); c.arc(sh[0] - 10, sh[1] - 78, 60, 0, 6.2832); fo(c, SK, 8); smooth(c, [(sh[0] - 60, sh[1] - 110), (sh[0] + 10, sh[1] - 150), (sh[0] + 56, sh[1] - 90), (sh[0] + 44, sh[1] - 50), (sh[0] + 14, sh[1] - 90)], True); fo(c, (.75, .76, .8), 7)
        fade(c, a3, lambda: at(c, -120, 20, .92, g)); TXT(c, "LEG", 300, -190, 64, GREEN, a3); TXT(c, "STRENGTH", 300, -130, 48, GREEN, a3)
def p_chair(t, e):
    kw = dict(hand=(-60, -480), hand2=(60, -480), anchor=(0, -330), expr="happy")
    n = cnt(t, e); sq = 0
    if t < e.w("gap1"): sq = .85 * (.5 + .5 * math.cos(t * 2.6))
    elif t < e.w("pat2"): sq = .85 * (.5 + .5 * math.cos(n * 2 * math.pi)); kw["expr"] = "happy" if n < 9 else "hurt"
    elif t < e.w("pat3"): kw["expr"] = "worried" if t < e.w("phy2") else "happy"
    kw["squat"] = sq
    if t > e.w("phy2"): kw.update(hand=None, hand2=None)
    if t > e.w("pat3"): kw["expr"] = "hurt" if t < e.w("phy4") else "happy"
    return kw
def pr_chair(c, t, e, k): px, pf, s = e.K.pos("pat", k); at(c, px, pf - 6, s, lambda: chairfront(c))
def o_chair(c, t, e, k):
    if k < .3 and e.w("gap1") - .2 < t < e.w("phy2") + .1:
        n = int(cnt(t, e) + .02); done = t > e.w("pat2"); a = 1 - 3 * k; col = YEL; x, y = 540, 470
        c.arc(x, y, 125, 0, 6.2832); A.rgba(c, (.08, .1, .15), .94 * a); c.fill(); c.arc(x, y, 116, -1.5708, -1.5708 + 6.2832 * (1 if done else p(t, e.w("gap1"), e.w("pat2")))); A.rgba(c, col, a); c.set_line_width(14); c.stroke()
        TXT(c, str(n), x, y + 40, 116, col, a, shadow=False); TXT(c, "30 sec · fast-forward", x, y + 175, 34, INK, a, bold=False, shadow=False)
EPS["chairstand"] = dict(date="2027-01-20", seed=113, open="phy2", close="pat3", hook=("30 SECONDS", "HOW MANY?", 2, 1), content=c_chair, pat=p_chair, prop=pr_chair, over=o_chair, hook_end="gap1",
 segs=[("phy1", "Thirty seconds, arms crossed. How often can you stand up?", .1, 0), ("gap1", None, 0, 4.0), ("pat2", "Phew! Fourteen! Is that good?", .15, 0), ("phy2", "At sixty? Just enough. Under fourteen is below average for men, under twelve for women.", .3, 0),
  ("phy3", "It's a quick check of your leg strength. And strong legs help prevent falls.", .35, 0), ("pat3", "But I'm thirty!", .15, 0), ("phy4", "Then you've got work to do! What's your score?", .9, 0)],
 end=[("phy4:what's", "YOUR SCORE?", YEL, None)], music=[("phy1", "G"), ("gap1", "W"), ("phy2", "E"), ("phy3", "G"), ("pat3", "U")], sfx=[("pat2", "pop", .6), ("pat3", "sting", .3)] + [(f"gap1+{.14 + i * .277:.3f}", "tick", .45) for i in range(14)],
 title="30 seconds: how often can you stand up?", text="30 seconds, arms crossed, sturdy chair against a wall. How many full stands? Comment your score and age 👇 Below average at 60-64: under 14 (men), under 12 (women). Source: CDC STEADI. Follow for more body tests. General information, not personal medical advice. #testyourself #legstrength #healthyaging #physiotherapy")

# ---------------------------------------------------------------- 14 funny bone
UL = [(-14, -330), (-12, -150), (-34, 40), (-30, 110), (40, 142), (180, 132), (300, 128)]
def c_funny(c, t, e):
    hit = e.a(t, "phy3:bump", .2); zap = e.a(t, "phy4", .2)
    def f():
        c.translate(-130, 10); union(c, [([(0, -340), (0, 70)], 170), ([(0, 80), (300, 95)], 122)], SK)
        union(c, [([(320, 92), (380, 95)], 104)], SK); union(c, [([(410, 58), (505, 40)], 26), ([(415, 86), (525, 80)], 26), ([(412, 114), (515, 118)], 26), ([(400, 138), (480, 152)], 23), ([(350, 50), (420, 0)], 28)], SK)
        union(c, [([(0, -335), (0, 40)], 46), ([(-24, 62)], 46), ([(22, 62)], 50)], BONE); union(c, [([(18, 96), (300, 82)], 24), ([(-20, 104), (300, 112)], 26), ([(-26, 100)], 40)], BONE)
        smooth(c, UL); A.rgba(c, INK, .75); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, UL); A.rgba(c, NERV); c.set_line_width(14); c.stroke()
        for q in ([(300, 128), (380, 120), (510, 118)], [(300, 128), (380, 138), (478, 152)]): smooth(c, q); A.rgba(c, NERV); c.set_line_width(7); c.stroke()
        if zap > 0:
            pulses(c, UL[3:] + [(400, 122), (510, 118)], t, 5, 2.0, YEL, 44, zap); 
            for x, y in ((505, 118), (475, 152)): C.glow_blob(c, x, y, 70, YEL, zap * (1.2 + .5 * math.sin(t * 20)))
        if e.w("phy3") <= t:
            d = 150 * (1 - eo(p(t, e.w("phy3:bump") - .25, e.w("phy3:bump")))) ; c.move_to(-60 - d, 60 + d * .6); c.line_to(-60 - d, 190 + d * .6); c.line_to(-230 - d, 190 + d * .6); c.line_to(-230 - d, 60 + d * .6); c.close_path(); fo(c, (.62, .45, .3), 9, 1 - e.a(t, "phy4:zaps"))
        if hit > 0: C.glow_blob(c, -34, 85, 150, RED, hit * 1.3 * (1 - .6 * zap))
    c.save(); f(); c.restore(); TXT(c, "ULNAR NERVE", 230, -170, 58, NERV, e.a(t, "phy2:ulnar") * (1 - zap)); arrow(c, -390, -20, -215, 95, NERV, 11, e.io(t, "phy2:behind", "phy4")); TXT(c, "RING FINGER + PINKY", 225, -170, 42, YEL, e.a(t, "phy4:ring")); TXT(c, "NO PADDING", 200, 280, 56, RED, e.io(t, "phy3:no", "phy4"))
def p_funny(t, e):
    if t < e.w("phy1$"): return dict(expr="hurt", hand=(195, -500), hand2=(150, -480), anchor=(150, -500))
    return dict(expr="worried" if t < e.w("phy5") else "happy", hand=(60, -600) if t > e.w("pat2") else None, anchor=(150, -500))
def o_funny(c, t, e, k):
    if k < .5 and t < e.w("phy1$"):
        q = (1 - 2 * k); x, y = 330 + 195 * 1.05, 1700 - 500 * 1.05
        for i in range(9): g = i * .7 + t * 2; r0, r1 = 55, 105 + 25 * math.sin(t * 25 + i); c.move_to(x + r0 * math.cos(g), y + r0 * math.sin(g)); c.line_to(x + r1 * math.cos(g), y + r1 * math.sin(g)); A.rgba(c, YEL, q); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
EPS["funnybone"] = dict(date="2027-01-21", seed=114, hook=("YOUR FUNNY BONE", "IS NOT A BONE", 2, 1), content=c_funny, pat=p_funny, over=o_funny, shakes=[("pat1", 18), ("phy3:bump", 16)],
 segs=[("pat1", "Ow! My funny bone!", .15, 0), ("phy1", "That's not a bone!", .15, 0), ("phy2", "You just hit your ulnar nerve. It runs behind your elbow, right under the skin.", .3, 0), ("phy3", "There's almost no padding there. So a bump squeezes the nerve against the bone.", .35, 0),
  ("phy4", "That's why it zaps all the way into your ring finger and pinky.", .4, 0), ("pat2", "Not funny.", .2, 0), ("phy5", "The upper arm bone is called the humerus. So maybe it's a joke!", .9, 0)],
 end=[("phy5:humerus", "HUMERUS... HA HA", YEL, None)], music=[("pat1", "W"), ("phy2", "E"), ("phy4", "U"), ("pat2", "G")], sfx=[("pat1", "sting", .6), ("phy3:bump", "thud", .9), ("phy4:zaps", "sting", .4)],
 title="Your funny bone is not a bone", text="Hitting your \"funny bone\"? That's your ulnar nerve, right under the skin behind your elbow. Follow for more body facts. #funnybone #nerves #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 15 stiff neck
def backneck(c, tilt, tight, t, heal=0):
    smooth(c, [(-330, 360), (-300, 220), (-180, 150), (-80, 110), (80, 110), (180, 150), (300, 220), (330, 360)]); A.rgba(c, INK); c.set_line_width(20); c.stroke_preserve(); A.rgba(c, SK); c.fill()
    hd = (150 * math.sin(tilt), -70 + 40 * (1 - math.cos(tilt)) - 10); union(c, [([(0, 160), (hd[0] * .45, 40), (hd[0] * .8, -20)], 150)], SK)
    for i in range(8): u = i / 7; x = hd[0] * .8 * u ** 1.3; y = 190 - 200 * u; rrect(c, x - 26, y - 10, 52, 20, 7); fo(c, BONE, 4)
    for sg in (-1, 1):
        k = tight if sg > 0 else 0; top = (hd[0] * .85 + sg * 48, -30); q = [top, (hd[0] * .4 + sg * 62, 60), (sg * 110, 150), (sg * 225, 225)]; w = 40 + 22 * k
        smooth(c, q); A.rgba(c, INK); c.set_line_width(w + 12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, q); A.rgba(c, C.mix((.80, .36, .34), (1, .14, .12), k)); c.set_line_width(w); c.stroke()
        for o in (-9, 9): smooth(c, [(x + o, y) for x, y in q]); A.rgba(c, (1, .75, .7), .45); c.set_line_width(4); c.stroke()
        if k > 0: C.glow_blob(c, sg * 80 + hd[0] * .3, 90, 150, RED, k * (.9 + .4 * math.sin(t * 8)))
    c.save(); c.translate(*hd); c.rotate(tilt); 
    for sg in (-1, 1): ell(c, sg * 122, -70, 22, 34); fo(c, SK, 7)
    smooth(c, [(-118, -60), (-112, -170), (0, -235), (112, -170), (118, -60), (92, 20), (0, 42), (-92, 20)], True); fo(c, (.55, .33, .16), 10)
    for i in range(5): smooth(c, [(-60 + i * 30, -200 + abs(i - 2) * 12), (-70 + i * 35, -90), (-56 + i * 28, 20)]); A.rgba(c, (.40, .22, .10), .7); c.set_line_width(5); c.stroke()
    c.restore()
def c_stiff(c, t, e):
    ok = eio(e.a(t, "phy4:settles", .9)); tight = e.a(t, "phy2:tighten", .5) * (1 - ok); tilt = .38 * (1 - ok) + (.22 * math.sin(t * 2.6)) * ok
    at(c, -150, 40, .92, lambda: backneck(c, tilt, tight, t)); k2 = e.io(t, "phy2:tighten", "phy3")
    TXT(c, "MUSCLES", 285, -110, 60, RED, k2); TXT(c, "GUARDING", 285, -45, 60, RED, k2); TXT(c, "CAUSE: OFTEN", 285, -110, 48, YEL, e.io(t, "phy3:exact", "phy4")); TXT(c, "UNCLEAR", 285, -45, 62, YEL, e.io(t, "phy3:unclear", "phy4"))
    TXT(c, "1–2 DAYS", 285, -130, 74, GREEN, e.a(t, "phy4:day")); TXT(c, "up to a week", 285, -75, 42, WHITE, e.a(t, "phy4:week"))
    for i, (w, l) in enumerate((("phy4:moving", "MOVE GENTLY"), ("phy4:heat", "HEAT"))): k = e.a(t, w); tick(c, 125, 30 + i * 80, 18, GREEN, k); TXT(c, l, 158, 46 + i * 80, 38, WHITE, k, align="l")
def p_stiff(t, e): return dict(expr="hurt" if t < e.w("phy1$") else "worried" if t < e.w("phy4") else "happy", hand=(120, -590) if t < e.w("phy1$") else None, anchor=(90, -600))
def o_stiff(c, t, e, k):
    if k < .5: C.glow_blob(c, e.K.PK[0], e.K.PK[1], 110, RED, (1 - 2 * k) * (1.2 + .4 * math.sin(t * 10)) * (t < e.w("phy1$")))
EPS["stiffneck"] = dict(date="2027-01-22", seed=115, hook=("WOKE UP", "LIKE THIS?", 2, 1), content=c_stiff, pat=p_stiff, over=o_stiff, tiltpat=True,
 segs=[("pat1", "Ow! I can't turn my head!", .2, 0), ("phy1", "Slept wrong? Let's look.", .15, 0), ("phy2", "Overnight, the muscles on one side of your neck can tighten up, and guard a sore spot.", .3, 0), ("phy3", "The exact cause is often unclear. But it usually looks worse than it is.", .3, 0),
  ("phy4", "It mostly settles in a day or two, sometimes a week. Keep moving it gently, and try some heat.", .4, 0), ("pat2", "No collar?", .15, 0), ("phy5", "No collar. Arm pain, numbness or fever? Get it checked.", .9, 0)],
 end=[("phy5", "NO COLLAR", GREEN, "phy5:arm"), ("phy5:checked", "GET IT CHECKED", YEL, None)], tint=lambda t, e: (0, .35 * e.io(t, "phy2:tighten", "phy4:settles"), 0), music=[("pat1", "W"), ("phy2", "E"), ("phy4", "G"), ("pat2", "U")], sfx=[("pat1", "sting", .5), ("phy2:tighten", "thud", .6), ("phy4:settles", "pop", .5)],
 title="Woke up with a stiff neck?", text="Woke up and can't turn your head? It usually settles within a day or two, sometimes a week. Keep moving gently. After an accident, or with fever, numbness or arm pain: get it checked. Source: NHS / nidirect. Follow for more. General information, not personal medical advice. #stiffneck #neckpain #sleep #physiotherapy #anatomy")
