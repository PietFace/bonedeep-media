import sys; sys.path.insert(0, "/home/claude/v2")
import common as C
TL = C.Timeline("/home/claude/v2/crackduo/timeline.json"); T = TL.T
TCRACK = T["crack"][0] + 0.05; TPOP = T["pop"][0] + 0.05
G = [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]
Em = [[52, 55, 59], [48, 52, 55], [50, 54, 57], [47, 50, 54]]
cfg = dict(bpm=112, seed=141, arp_step=1,
           sections=[(0, G, "intro"), (T["phy1"][0], Em, "explain"), (T["phy4"][0], G, "good"), (T["phy5"][0], [[52, 55, 58], [52, 55, 59]], "warn"), (T["pat3"][0], G, "good")],
           drops=[(TCRACK - 0.3, TCRACK + 0.25)],
           sfx=[(TCRACK, "crack", 1.0), (TCRACK, "thud", 0.6), (T["phy1"][1] - 0.2, "whoosh", 1.0, 1.0), (TPOP, "pop", 1.0),
                (TL.wt("phy3", "tendon"), "tick", 0.6), (TL.wt("phy4", "harmless."), "thud", 0.7), (TL.wt("phy5", "get"), "thud", 0.7),
                (T["phy5"][1], "whoosh", 0.8, 1.0), (T["phy6"][0], "sting", 0.5)])
C.make_mix(TL, "/home/claude/v2/crackduo", cfg)
print("mix ok")
