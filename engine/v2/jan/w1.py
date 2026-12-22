from art import *
sys.path.insert(0, "/home/claude/v2/back")
import spine as SP
EPS = {}

# ---------------------------------------------------------------- 1 heart
def c_heart(c, t, e):
    b = beat(t)
    a1 = 1 - e.a(t, "phy3")
    fade(c, a1, lambda: at(c, -225, 20, 1.1, lambda: heart(c, b)))
    if a1 > 0:
        k = e.a(t, "phy2:five"); TXT(c, "5 LITERS", 240, -30, 88, RED, a1 * k); TXT(c, "every minute", 235, 40, 48, WHITE, a1 * k)
        u = min(5, (t - e.w("phy2")) * 1.6)
        for i in range(5):
            x = 95 + i * 70; f = max(0, min(1, u - i)); rrect(c, x - 26, 90, 52, 90, 10); A.rgba(c, (.2, .25, .35), a1 * k); c.fill()
            rrect(c, x - 26, 90 + 90 * (1 - f), 52, 90 * f + .1, 10); A.rgba(c, RED, a1 * k); c.fill()
    a2 = e.io(t, "phy3", "phy4")
    if a2 > 0:
        n = 50 * eio(p(t, e.w("phy3:seven"), e.w("phy3$")))
        for i in range(50):
            f = max(0, min(1, n - i)); at(c, -405 + (i % 10) * 90, -95 + (i // 10) * 72, 1.05, lambda: bathtub(c, f, a2))
        TXT(c, f"{int(7200 * min(1, n / 48)):,} L", 0, -215, 110, RED, a2); TXT(c, "every single day", 0, -160, 44, WHITE, a2)
        TXT(c, "≈ 50 BATHTUBS", 0, 290, 64, YEL, a2 * e.a(t, "phy3:fifty"))
    a3 = e.a(t, "phy4")
    if a3 > 0:
        n = 84 * eio(p(t, e.w("phy4") + .3, e.w("phy4$")))
        for i in range(84):
            x, y = -385 + (i % 12) * 70, -130 + (i // 12) * 56
            rrect(c, x - 28, y - 19, 56, 38, 6); A.rgba(c, RED if i < n else (.2, .25, .35), a3); c.fill_preserve(); A.rgba(c, WHITE, .7 * a3); c.set_line_width(3); c.stroke()
        TXT(c, f"{int(n)} OLYMPIC POOLS", 0, -215, 78, YEL, a3); TXT(c, "in 80 years", 0, 300, 52, WHITE, a3)
def p_heart(t, e):
    kw = dict(anchor=(20, -480), expr="worried" if t < e.w("phy1") else "happy", hand=(25, -505) if t < e.w("phy1$") else None)
    if t > e.w("phy5:walk"): kw["legs"] = run_legs(t, .8, 2.0)
    return kw
def o_heart(c, t, e, k):
    if k < .5: C.glow_blob(c, e.K.PK[0], e.K.PK[1], 120 + 70 * beat(t, 100), RED, 1.1 * (1 - 2 * k))
EPS["heart"] = dict(date="2027-01-04", seed=101, hook=("YOUR HEART FILLS", "50 BATHTUBS A DAY", 2, 0), content=c_heart, pat=p_heart, over=o_heart,
 segs=[("pat1", "How hard does my heart actually work?", .2, 0), ("phy1", "Harder than you think. Look.", .15, 0), ("phy2", "It pumps about five liters of blood every minute. Even on the couch.", .2, 0),
  ("phy3", "That's over seven thousand liters a day. Around fifty bathtubs.", .3, 0), ("phy4", "In eighty years? More than eighty Olympic swimming pools.", .4, 0), ("pat2", "And it never takes a break?", .15, 0), ("phy5", "Never. So take it for a walk!", .9, 0)],
 end=[("phy5:walk", "KEEP IT MOVING", RED, None)], music=[("pat1", "G"), ("phy2", "E"), ("phy4", "U"), ("pat2", "G")],
 sfx=[("pat1", "heartbeat", .8, 2.2), ("phy3:fifty", "thud", .5)],
 title="Your heart fills 50 bathtubs a day", text="Your heart pumps about 5 liters a minute at rest. That's more than 7,000 liters a day. Follow for more body facts. #heart #bodyfacts #anatomy #didyouknow #physiotherapy")

# ---------------------------------------------------------------- 2 back crack
def jointview(c, t, gap, bub, fl):
    rrect(c, -190, -150, 380, 300, 130); A.rgba(c, (.35, .65, .95), .30); c.fill_preserve(); A.rgba(c, (.75, .85, 1), .8); c.set_line_width(8); c.stroke()
    for sg in (-1, 1):
        c.save(); c.scale(sg, 1); x = gap / 2
        c.move_to(-440, -100); c.line_to(-x - 60, -110); c.curve_to(-x + 6, -90, -x + 6, 90, -x - 60, 110); c.line_to(-440, 100); c.close_path(); fo(c, (.95, .90, .78), 8)
        smooth(c, [(-x - 40, -98), (-x - 8, 0), (-x - 40, 98)]); A.rgba(c, CYAN, .9); c.set_line_width(14); c.stroke(); c.restore()
    if bub > 0:
        for x, y, r in ((0, -20, 34), (6, 42, 20), (-6, -70, 15)):
            c.arc(x, y, r * bub, 0, 6.2832); A.rgba(c, (.9, .97, 1), .95); c.fill_preserve(); A.rgba(c, BL); c.set_line_width(4); c.stroke()
    if fl > 0: C.glow_blob(c, 0, 0, 330, YEL, 1.5 * fl)
def pelvis(c, a, col=(.95, .90, .78)):
    for sg in (-1, 1):
        c.save(); c.scale(sg, 1); smooth(c, [(38, -60), (95, -95), (150, -60), (150, 15), (100, 60), (85, 115), (45, 125), (30, 85), (62, 45), (45, 0)], True); fo(c, col, 7, a); c.restore()
    c.move_to(-44, -75); c.line_to(44, -75); c.line_to(16, 45); c.line_to(-16, 45); c.close_path(); fo(c, (.85, .78, .64), 7, a)
def c_crack(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        tb = e.w("phy2:bubble"); g = 34 + 46 * eio(p(t, e.w("phy2"), tb)) - 22 * p(t, tb + .3, tb + 1)
        fade(c, a1, lambda: at(c, 0, 20, 1, lambda: jointview(c, t, g, eo(p(t, tb, tb + .15)), p(t, tb, tb + .03) * (1 - p(t, tb + .03, tb + .5)))))
        TXT(c, "JOINT FLUID", 0, 220, 46, CYAN, a1 * e.a(t, "phy2:fluid")); TXT(c, "GAS BUBBLE", 0, 290, 60, YEL, a1 * e.a(t, "phy2:bubble"))
    a2 = e.io(t, "phy3", "phy4")
    if a2 > 0:
        for x, l, r in ((-225, "BEFORE", "phy3"), (225, "AFTER", "phy3:after")):
            k = a2 * e.a(t, r)
            at(c, x, 10, 1.25, lambda: pelvis(c, k)); TXT(c, l, x, -165, 54, WHITE, k)
            for sx in (-1, 1): c.arc(x + sx * 52, -55, 13, 0, 6.2832); A.rgba(c, RED, k); c.fill()
            c.move_to(x - 200, -55); c.line_to(x + 200, -55); A.rgba(c, RED, .8 * k); c.set_line_width(4); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
        TXT(c, "SAME POSITION", 0, 240, 72, GREEN, a2 * e.a(t, "phy3:didn't")); TXT(c, "Tullberg et al., 1998 · 10 patients, sacroiliac joint", 0, 300, 28, GREY, a2, bold=False, shadow=False)
    a3 = e.a(t, "phy4")
    if a3 > 0:
        r = e.a(t, "phy4:relaxing", .9)
        fade(c, a3, lambda: at(c, 190, 60, .55, lambda: SP.spine(c, t, {"flex": .1, "spasm": 1 - r, "green": r}, {})))
        TXT(c, "MUSCLES", -220, -40, 70, GREEN if r > .5 else RED, a3); TXT(c, "relax" if r > .5 else "tense", -220, 30, 56, WHITE, a3); TXT(c, "for a while", -220, 90, 40, GREY, a3 * r)
def p_crack(t, e):
    d = t - .15; tw = math.sin(min(1, max(0, d) / .25) * math.pi) * 70 if d < .3 else 0
    kw = dict(expr="hurt" if t < .5 else "happy", hand=(130, -430 - tw), hand2=(-130, -430 + tw), anchor=(0, -430))
    if t > e.w("phy1"): kw.update(expr="worried" if t < e.w("phy4") else "happy", hand=None, hand2=None)
    return kw
def o_crack(c, t, e, k):
    if .12 < t < .8:
        q = 1 - p(t, .12, .8)
        for i in range(8):
            g = i * .785; r0, r1 = 210, 210 + 90 * eo(p(t, .12, .3)); x, y = 330, 1290
            c.move_to(x + r0 * math.cos(g), y + r0 * math.sin(g)); c.line_to(x + r1 * math.cos(g), y + r1 * math.sin(g)); A.rgba(c, YEL, q); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
EPS["backcrack"] = dict(date="2027-01-05", seed=102, hook=("“CRACK! BACK", "IN PLACE!”", 2, 1), content=c_crack, pat=p_crack, over=o_crack, shakes=[("pat1", 14)],
 segs=[("pat1", "Crack! Aah. Back in place!", .2, 0), ("phy1", "It was never out of place.", .15, 0), ("phy2", "That sound is a gas bubble, forming in the fluid of a small joint.", .3, 0),
  ("phy3", "Researchers measured a pelvic joint before and after a manipulation. Its position didn't change.", .3, 0), ("phy4", "So why does it feel good? Probably your nervous system, relaxing the muscles for a while.", .35, 0), ("pat2", "So nothing was out?", .15, 0), ("phy5", "Nothing was out!", 1.0, 0)],
 stamps=[("phy1:never", "NEVER OUT", RED, "phy2:gas")], end=[("pat2", "MYTH", GREEN, "phy5"), ("phy5", "NOTHING WAS OUT", GREEN, None)], music=[("pat1", "G"), ("phy2", "E"), ("phy4", "G"), ("pat2", "U")], sfx=[("pat1", "crack", 1.0), ("phy2:bubble", "crack", .7)],
 title="Does cracking your back put it back in place?", text="\"Crack! Back in place!\" Myth or fact? What that sound really is. Source: Tullberg et al., 1998 (Spine; small study, sacroiliac joint). Follow for more myths. General information, not personal medical advice. #backcrack #backpain #mythbusting #physiotherapy #anatomy")

# ---------------------------------------------------------------- 3 palmaris
TH_T = [(-50, 0), (-92, -70), (-40, -150)]; PK_T = [(58, -108), (60, -180), (-10, -170)]
def tendon(c, k, col=TEND, dy=0, a=1.0):
    q = [(0, 36), (3, 100), (6, 220), (14, 380)]
    c.save(); c.translate(0, dy); smooth(c, q); A.rgba(c, SKD, k * a); c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, q); A.rgba(c, col, k * a); c.set_line_width(16); c.stroke(); c.restore()
def c_palm(c, t, e):
    a1 = 1 - e.a(t, "phy2:one")
    if a1 > 0:
        k = eio(e.a(t, "phy1:thumb", .7)); w = eio(e.a(t, "phy1:bend", .6)); mix_ = lambda A_, B_: [tuple(u + (v - u) * k for u, v in zip(x, y)) for x, y in zip(A_, B_)]
        def f():
            at(c, 0, 20, 1.12, lambda: (hand(c, thumb=mix_([(-50, 0), (-108, -60), (-140, -128)], TH_T), pinky=mix_([(58, -108), (72, -165), (84, -218)], PK_T)), tendon(c, w)))
        fade(c, a1, f)
        ta = a1 * e.a(t, "pat1:cord")
        if ta > 0: C.glow_blob(c, 0, 140, 120, YEL, ta * (.6 + .4 * math.sin(t * 8))); arrow(c, 330, 190, 60, 150, YEL, 14, ta)
        TXT(c, "PALMARIS", 330, 250, 52, YEL, a1 * e.a(t, "phy2:palmaris")); TXT(c, "LONGUS", 330, 306, 52, YEL, a1 * e.a(t, "phy2:palmaris"))
        TXT(c, "1. THUMB TO PINKY", -285, -240, 31, WHITE, a1 * k * (1 - ta)); TXT(c, "2. BEND WRIST", -285, -195, 31, WHITE, a1 * w * (1 - ta))
    a2 = e.io(t, "phy2:one", "phy3")
    if a2 > 0:
        for i in range(5):
            m = i == 4; at(c, -340 + i * 170, 40, .42, lambda: fade(c, a2 * p(t, e.w("phy2:one") + i * .12, e.w("phy2:one") + i * .12 + .2), lambda: (hand(c, thumb=TH_T, pinky=PK_T, arm=350), tendon(c, 0 if m else 1))))
            (cross if m else tick)(c, -340 + i * 170, 295, 26, RED if m else GREEN, a2)
        TXT(c, "~1 IN 5 HAVE NO TENDON", 0, -190, 64, YEL, a2); TXT(c, "varies a lot between populations", 0, -140, 32, GREY, a2, bold=False)
    a3 = e.io(t, "phy3", "phy4")
    if a3 > 0:
        h = eo(e.a(t, "phy3:no", .7))
        for x, l, col in ((-190, "WITH", GREEN), (190, "WITHOUT", CYAN)):
            rrect(c, x - 110, 220 - 330 * h, 220, 330 * h + 1, 18); A.rgba(c, col, .9 * a3); c.fill(); TXT(c, l, x, 280, 48, WHITE, a3)
        TXT(c, "GRIP STRENGTH", 0, -210, 66, WHITE, a3); TXT(c, "=", 0, 90, 120, YEL, a3 * h)
    a4 = e.a(t, "phy4")
    if a4 > 0:
        m = eio(e.a(t, "phy4:spare", .8))
        fade(c, a4, lambda: at(c, -150, 30, 1.05, lambda: (hand(c), tendon(c, 1, a=1 - m))))
        c.save(); c.translate(-150 + 380 * m, 30 - 120 * m); c.scale(1.05, 1.05); tendon(c, a4, CYAN); c.restore(); TXT(c, "SPARE PART", 230, -130, 62, CYAN, a4 * m)
def p_palm(t, e):
    kw = dict(anchor=(120, -560), hand=(130, -560)); kw["expr"] = "worried" if e.w("pat1") < t < e.w("phy3") else "happy"
    if t > e.w("pat2"): kw.update(hand2=(-130, -560), expr="worried" if t < e.w("phy5") else "happy")
    return kw
EPS["palmaris"] = dict(date="2027-01-06", seed=103, open=1.1, hook=("DO YOU HAVE", "THIS TENDON?", 2, 0), content=c_palm, pat=p_palm,
 segs=[("phy1", "Touch your thumb to your little finger, and bend your wrist.", .2, 0), ("pat1", "Whoa! What's that cord?", .2, 0), ("phy2", "The tendon of your palmaris longus. But roughly one in five people don't have it!", .3, 0),
  ("phy3", "Missing it? No problem. Studies found no difference in grip strength.", .25, 0), ("phy4", "Surgeons even use it as a spare part, to repair other tendons.", .35, 0), ("pat2", "My other arm doesn't have one!", .15, 0), ("phy5", "Also normal. Do you have it? Tell me!", 1.0, 0)],
 end=[("phy5:do", "DO YOU HAVE IT?", YEL, None)], music=[("phy1", "G"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("pat1:cord", "sting", .4), ("phy4:spare", "pop", .5)],
 title="Do you have this tendon? 1 in 5 don't", text="Thumb to little finger, bend your wrist. Do you see the tendon? Tell me: left, right, both or none 👇 Source: Yammine, 2013 (meta-analysis, ~20%, varies a lot between populations). Follow for more body tests. #palmarislongus #testyourself #bodyfacts #anatomy #physiotherapy")

# ---------------------------------------------------------------- 4 baby bones
def babysk(c):
    duo.skeleton(c, 0, 330, .52); c.save(); c.translate(0, -60)
    ell(c, 0, -30, 98, 92); fo(c, BONE, 7); ell(c, 0, 42, 46, 26); fo(c, BONE, 6)
    for sx in (-1, 1): ell(c, sx * 36, -2, 22, 24); A.rgba(c, INK); c.fill()
    for q in ([(0, -122), (4, -90), (0, -62)], [(-70, -88), (-30, -80), (0, -92), (34, -80), (72, -86)]): smooth(c, q); A.rgba(c, CYAN); c.set_line_width(7); c.stroke()
    c.restore()
def skulltop(c, k, a):
    ga = 26 * (1 - k); O = [(-150, 0), (-120, -120), (0, -190), (120, -120), (150, 0), (150, 90), (100, 190), (0, 225), (-100, 190), (-150, 90)]
    for (dx, dy), clipr in [((-ga, -ga), (-300, -300, 300, 260)), ((ga, -ga), (0, -300, 300, 260)), ((-ga, 0), (-300, -40, 300, 190)), ((ga, 0), (0, -40, 300, 190)), ((0, ga), (-300, 150, 600, 200))]:
        c.save(); c.translate(dx, dy); c.rectangle(*clipr); c.clip(); smooth(c, O, True); A.rgba(c, BONE, a); c.fill_preserve(); A.rgba(c, INK, a); c.set_line_width(9); c.stroke(); c.restore()
    if k > .6:
        for q in ([(0, -185), (5, -100), (-4, -40)], [(-145, -40), (-60, -34), (0, -44), (70, -34), (146, -40)], [(0, -40), (-5, 60), (3, 150)], [(-130, 150), (-50, 142), (0, 152), (60, 142), (130, 150)]):
            smooth(c, q); A.rgba(c, (.6, .5, .38), a * (k - .6) * 2.5); c.set_line_width(5); c.stroke()
def c_baby(c, t, e):
    a1 = 1 - e.a(t, "phy3")
    if a1 > 0:
        fade(c, a1, lambda: (at(c, -260, 60, .82, lambda: babysk(c)), duo.skeleton(c, 250, 335, .52)))
        n = int(300 * eo(e.a(t, "phy2:three", .9))); TXT(c, f"~{n}" if n else "", -260, -215, 110, CYAN, a1); TXT(c, "206", 250, -215, 100, YEL, a1 * e.a(t, "phy2:two")); TXT(c, "BABY", -260, -160, 40, WHITE, a1); TXT(c, "YOU", 250, -160, 40, WHITE, a1 * e.a(t, "phy2:two")); 
    a2 = e.io(t, "phy3", "phy4")
    if a2 > 0:
        k = eio(p(t, e.w("phy3:fused"), e.w("phy3$"))); k = max(k, 0)
        at(c, 0, 30, 1.15, lambda: skulltop(c, k, a2)); TXT(c, "SKULL PLATES" if k < .8 else "FUSED", 0, -230, 60, CYAN if k < .8 else GREEN, a2)
    a3 = e.a(t, "phy4")
    if a3 > 0:
        k = eio(p(t, e.w("phy4:became") - .2, e.w("phy4:became") + .6)); y = -150
        for i in range(5):
            h = 84 - i * 9; w = 300 - i * 48; yy = y + (1 - k) * i * 20
            c.move_to(-w / 2, yy); c.line_to(w / 2, yy); c.line_to(w / 2 - 24, yy + h); c.line_to(-w / 2 + 24, yy + h); c.close_path(); fo(c, BONE, 9 - 5 * k, a3)
            for sx in (-1, 1): ell(c, sx * w * .24, yy + h - 14, 12, 9); A.rgba(c, INK, a3 * k); c.fill()
            y += h
        TXT(c, "5", -330, 60, 170, CYAN, a3); arrow(c, 210, 30, 300, 30, WHITE, 12, a3 * k); TXT(c, "1", 370, 90, 170, GREEN, a3 * k); TXT(c, "SACRUM", 0, -205, 58, WHITE, a3)
def p_baby(t, e): return dict(expr="worried" if t < e.w("phy1") or t > e.w("pat2") and t < e.w("phy5") else "happy", hand=(60, -590) if t < e.w("phy1$") else None)
def pr_baby(c, t, e, k):
    if k > .98: return
    b = 14 * abs(math.sin(t * 6)); a = 1 - k        # crawling baby between them
    def f():
        c.translate(575 + 10 * math.sin(t * 3), 1650 - b); c.scale(1.15, 1.15)
        union(c, [([(-40, 0), (60, 10)], 90), ([(80, 30), (90, 90)], 34), ([(30, 40), (20, 92)], 34), ([(-50, 30), (-62, 92)], 30)], (.98, .8, .66)); union(c, [([(70, 10), (40, 20)], 88)], WHITE, 10)
        c.arc(-85, -60, 78, 0, 6.2832); fo(c, (.99, .82, .68), 9)
        for x in (-115, -62): c.arc(x, -62, 10, 0, 6.2832); A.rgba(c, INK); c.fill()
        ell(c, -90, -26, 15, 11); fo(c, (.45, .1, .12), 5); smooth(c, [(-85, -138), (-70, -165), (-95, -168)]); A.rgba(c, (.55, .33, .16)); c.set_line_width(9); c.stroke()
    fade(c, a, f)
EPS["babybones"] = dict(date="2027-01-07", seed=104, hook=("BABIES HAVE", "MORE BONES THAN YOU", 2, 0), content=c_baby, pat=p_baby, prop=pr_baby,
 segs=[("pat1", "Wait. That baby has more bones than me?", .2, 0), ("phy1", "Way more. Look.", .15, 0), ("phy2", "A newborn has around three hundred bones and bone parts. You have two hundred and six.", .3, 0),
  ("phy3", "They didn't disappear. They fused. Your skull started as separate plates.", .4, 0), ("phy4", "And at the bottom of your spine, five bones became one.", .5, 0), ("pat2", "So where did mine go?", .15, 0), ("phy5", "Nowhere. They teamed up!", 1.0, 0)],
 end=[("phy5:teamed", "FUSED, NOT GONE", YEL, None)], music=[("pat1", "G"), ("phy2", "E"), ("phy3", "G"), ("pat2", "U")], sfx=[("phy2:three", "riser", .35, .5), ("phy3:fused", "pop", .6), ("phy4:became", "thud", .7)],
 title="Babies have more bones than you", text="A newborn has around 275 to 300 bones and bone parts. Most adults have 206. They fuse as you grow. Source: Cleveland Clinic. Follow for more body facts. #babybones #skeleton #bodyfacts #didyouknow #anatomy")

# ---------------------------------------------------------------- 5 foot asleep
NL = [(-340, -138), (-120, -134), (-20, -128), (8, -90), (12, 20), (20, 130), (30, 215), (130, 262), (272, 272)]
def c_foot(c, t, e):
    sq = eio(e.a(t, "phy2:squeeze", .5)) * (1 - eio(e.a(t, "phy4", .4))); num = e.io(t, "phy3:numb", "phy4:wakes"); fire = e.a(t, "phy4:fires", .3)
    leg(c, (-420, -170), (30, -170), (40, 215), (270, 255), (150, 118, 84))
    if num > 0:
        union(c, [([(44, 130), (40, 215)], 84), ([(40, 215), (270, 255)], 78)], (.55, .62, .75), 0, .85 * num)
    smooth(c, NL); A.rgba(c, INK, .7); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); smooth(c, NL); A.rgba(c, NERV); c.set_line_width(12); c.stroke()
    R = NL[::-1]
    if sq < .5 and fire <= 0: pulses(c, R, t, 3, .7)
    elif fire <= 0:
        pulses(c, R, t, 2, .5, u1=.6, a=.8); cross(c, -45, -132, 30, RED, sq)
    if sq > 0:
        d_ = 60 * (1 - sq); rrect(c, -440, -104 + d_, 420, 70, 26); fo(c, (.45, .32, .22), 9, sq); TXT(c, "PRESSURE", -210, 80 + d_, 54, RED, sq); arrow(c, -45, 60 + d_, -45, -18 + d_, RED, 16, sq)
    if num > 0: TXT(c, "NUMB", 330, 170, 74, (.7, .8, 1), num)
    if fire > 0:
        pulses(c, R, t, 7, 1.6, YEL, 44, fire); rnd = random.Random(int(t * 14))
        for _ in range(16): x, y = rnd.uniform(20, 290), rnd.uniform(130, 300); c.arc(x, y, rnd.uniform(4, 10), 0, 6.2832); A.rgba(c, YEL, fire); c.fill()
        TXT(c, "PINS & NEEDLES", -215, 120, 54, YEL, e.a(t, "phy4:pins"))
    TXT(c, "NERVE", -250, -250, 48, NERV, e.a(t, "phy2:nerve") * (1 - fire))
def p_foot(t, e):
    if t < e.w("phy1$"):
        h = abs(math.sin(t * 9)); return dict(expr="hurt", legs={45: (20, -90, 40, -130 - 30 * h, 0), -45: (0, 0, 0, 0, 0)}, hand=(120, -330), hand2=(-200, -560), anchor=(100, -130))
    return dict(expr="worried" if t < e.w("phy4") else "happy", legs=run_legs(t, .4, 2) if t > e.w("phy5") else None, anchor=(60, -100))
def o_foot(c, t, e, k):
    if k < .5:
        rnd = random.Random(int(t * 12))
        for _ in range(9): x, y = e.K.PK[0] + rnd.uniform(-90, 90), e.K.PK[1] + rnd.uniform(-80, 60); c.move_to(x - 12, y); c.line_to(x + 12, y + 8); A.rgba(c, YEL, (1 - 2 * k) * (t < e.w("phy1$"))); c.set_line_width(9); c.stroke()
EPS["footasleep"] = dict(date="2027-01-08", seed=105, hook=("WHY YOUR FOOT", "FALLS ASLEEP", 2, 1), content=c_foot, pat=p_foot, over=o_foot,
 segs=[("pat1", "Aah! My foot is asleep!", .2, 0), ("phy1", "Let's see why.", .15, 0), ("phy2", "Sit on your leg too long, and you squeeze the nerve, and its blood supply.", .25, 0), ("phy3", "The signals to your brain get scrambled, or stop. So your foot goes numb.", .3, 0),
  ("phy4", "Move, and the nerve wakes up. It fires like crazy. Those are the pins and needles!", .35, 0), ("pat2", "So it's not dangerous?", .15, 0), ("phy5", "Not if it's gone within minutes. Keeps coming back? Get it checked.", .9, 0)],
 end=[("phy5:minutes", "GONE IN MINUTES", GREEN, "phy5:back"), ("phy5:checked", "GET IT CHECKED", YEL, None)], tint=lambda t, e: (0, .4 * e.io(t, "phy2:squeeze", "phy4"), 0),
 music=[("pat1", "W"), ("phy2", "E"), ("phy4", "U"), ("pat2", "G")], sfx=[("pat1", "sting", .5), ("phy4:fires", "sting", .45)],
 title="Why your foot falls asleep", text="Pins and needles? That's your nerve waking up again. Usually harmless if it's gone within minutes. Numbness that stays or keeps coming back: get it checked. Follow for more. General information, not personal medical advice. #pinsandneedles #nerves #bodyfacts #physiotherapy #anatomy")
