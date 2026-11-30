import sys; sys.path.insert(0, "/home/claude/v2")
import common as C
G = [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]
Em = [[52, 55, 59], [48, 52, 55], [50, 54, 57], [47, 50, 54]]
WARN = [[52, 55, 58], [52, 55, 59]]


def mix(D, seed, sections, sfx):
    TL = C.Timeline(D + "/timeline.json")
    C.make_mix(TL, D, dict(bpm=110, seed=seed, arp_step=1, sections=sections(TL), drops=[], sfx=sfx(TL)))
    print("mix ok", D)
