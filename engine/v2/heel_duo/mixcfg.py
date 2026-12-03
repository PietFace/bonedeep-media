import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/heel_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["cnt1"][0],WARN,"tense"),(T["phy3"][0],G,"light"),(T["pat3"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL)
    ev=[(0.05,"whoosh",0.5)]
    a,b=T["cnt1"][0],T["pat2"][0]-0.1; ev+=[(a+(b-a)*((i+0.5)/12)**(1/1.25),"tick",0.45) for i in range(12)]
    a,b=T["cnt2"][0],T["pat3"][0]-0.1; ev+=[(a+(b-a)*(i+0.5)/25,"tick",0.3) for i in range(25)]
    ev+=[(T["pat2"][0],"sting",0.5),(wt("phy2","twenty-five."),"thud",0.6),(T["pat3"][0],"pop",0.6),(T["phy4"][0],"thud",0.6)]
    return ev
if __name__=="__main__": mix(D,49,sections,sfx)
