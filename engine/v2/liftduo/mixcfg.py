import sys; sys.path.insert(0, "/home/claude/v2")
import common as C
TL = C.Timeline("/home/claude/v2/liftduo/timeline.json"); T = TL.T
G = [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]
Em = [[52, 55, 59], [48, 52, 55], [50, 54, 57], [47, 50, 54]]
cfg = dict(bpm=110, seed=151, arp_step=1,
           sections=[(0, Em, "intro"), (T["phy1"][0], Em, "explain"), (T["phy3"][0], G, "good"), (T["phy4"][0], [[52, 55, 58], [52, 55, 59]], "warn"), (T["pat2"][0], G, "good")],
           drops=[],
           sfx=[(0.05, "thud", 0.6), (T["phy1"][0], "whoosh", 1.0, 0.9), (TL.wt("phy2", "built"), "tick", 0.7), (TL.wt("phy2", "tilts"), "tick", 0.7),
                (TL.wt("phy3", "no"), "thud", 0.8), (TL.wt("phy4", "heavy,"), "tick", 0.6), (TL.wt("phy4", "often,"), "tick", 0.6), (TL.wt("phy4", "used"), "tick", 0.6),
                (T["phy4"][1], "whoosh", 0.8, 0.9), (T["pat2"][0], "sting", 0.6), (TL.wt("phy5", "train"), "thud", 0.7)])
C.make_mix(TL, "/home/claude/v2/liftduo", cfg)
print("mix ok")
