import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/dn_nl"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,WARN,"tense"),(T["phy2"][0],G,"light"),(T["phy4"][0],Em,"tense"),(T["phy5"][0],WARN,"tense"),(T["phy7"][0],G,"light"),(T["pat2"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.3,"sting",0.6),(T["phy1"][0],"whoosh",0.6),(wt("phy3","ATP."),"pop",0.5),
        (wt("phy4","aangespannen."),"thud",0.6),(wt("phy5","laat"),"sting",0.5),(wt("phy5","stoffen"),"heartbeat",0.4,2.0),
        (wt("phy6","naald")-0.2,"whoosh",0.5),(wt("phy6","schokt"),"thud",0.9),(T["phy7"][0]+0.4,"riser",0.4,0.6),(wt("phy8","pijn"),"thud",0.6)]
if __name__=="__main__": mix(D,60,sections,sfx)
