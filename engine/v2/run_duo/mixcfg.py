import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/run_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["phy2"][0],Em,"tense"),(T["phy4"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.05,"whoosh",0.5),(T["phy1"][0],"whoosh",0.6),(wt("phy2","loads"),"thud",0.6),
        (wt("phy4","less"),"tick",0.5),(T["pat2"][0],"sting",0.6),(wt("phy5","build"),"thud",0.6)]
if __name__=="__main__": mix(D,41,sections,sfx)
