import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/sh_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,WARN,"tense"),(T["phy2"][0],Em,"tense"),(T["phy4"][0],G,"light"),(T["phy5"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.9,"sting",0.6),(T["phy1"][0],"whoosh",0.6),(wt("phy3","tightest."),"thud",0.6),
        (wt("phy3","irritated"),"heartbeat",0.4,2.0),(wt("phy4","strengthen"),"riser",0.4,0.5),(wt("phy5","exercise"),"thud",0.6)]
if __name__=="__main__": mix(D,45,sections,sfx)
