import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/pfp_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,WARN,"tense"),(T["phy2"][0],Em,"tense"),(wt("phy4","strengthen"),G,"light"),(T["phy5"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.6,"sting",0.6),(T["phy1"][0],"whoosh",0.6),(wt("phy2","presses"),"thud",0.5),
        (wt("phy3","fast,"),"heartbeat",0.4,1.8),(wt("phy4","strengthen"),"riser",0.4,0.5),(wt("phy5","common"),"thud",0.6)]
if __name__=="__main__": mix(D,50,sections,sfx)
