import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/sq_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,Em,"tense"),(T["phy2"][0],G,"light"),(T["pat2"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.05,"whoosh",0.5),(T["phy1"][0],"whoosh",0.6),(wt("phy2","spreads"),"pop",0.5),
        (wt("phy3","calf,"),"pop",0.5),(wt("phy4","no"),"thud",0.7),(T["pat2"][0],"sting",0.5)]
if __name__=="__main__": mix(D,46,sections,sfx)
