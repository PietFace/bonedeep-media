import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/ach_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["phy2"][0],Em,"tense"),(T["phy5"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.05,"whoosh",0.5),(T["phy1"][0],"whoosh",0.6),(wt("phy2","twelve"),"thud",0.7),
        (wt("phy3","eight"),"riser",0.4,0.6),(wt("phy3","hundred")+0.4,"thud",0.7),(wt("phy4","irritated."),"sting",0.5),(wt("phy5","calf"),"pop",0.4)]
if __name__=="__main__": mix(D,43,sections,sfx)
