import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/bones_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["phy2"][0],Em,"tense"),(T["phy4"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL)
    ev=[(0.05,"whoosh",0.5),(T["phy1"][0],"whoosh",0.6),(wt("phy1","six."),"thud",0.6)]
    a,b=T["phy2"][0]+0.1,T["phy2"][1]-0.3; ev+=[(a+(b-a)*i/14,"tick",0.3) for i in range(14)]
    a,b=T["phy3"][0]+0.1,T["phy3"][1]; ev+=[(a+(b-a)*i/13,"tick",0.3) for i in range(13)]
    ev+=[(wt("phy4","half"),"sting",0.6),(T["pat2"][0],"pop",0.5),(wt("phy5","follow"),"thud",0.6)]
    return ev
if __name__=="__main__": mix(D,48,sections,sfx)
