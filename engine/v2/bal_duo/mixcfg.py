import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/bal_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["cnt1"][0],WARN,"tense"),(T["phy3"][0],G,"light"),(T["pat4"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL)
    ev=[(0.05,"whoosh",0.5)]
    a,b=T["cnt1"][0],T["pat2"][0]
    ev+=[(a+(b-a)*i/7,"tick",0.5) for i in range(7)]
    a,b=T["cnt2"][0],T["pat4"][0]-0.1
    ev+=[(a+(b-a)*i/10,"tick",0.4) for i in range(10)]
    ev+=[(T["pat2"][0],"thud",0.8),(wt("phy2","double"),"sting",0.6),(T["pat4"][0]-0.1,"pop",0.5),(T["phy4"][0],"thud",0.6)]
    return ev
if __name__=="__main__": mix(D,44,sections,sfx)
