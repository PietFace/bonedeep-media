import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/dn_nl"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,WARN,"tense"),(T["phy2"][0],G,"light"),(T["phy3b"][0],Em,"tense"),(T["phy5"][0],WARN,"tense"),(T["phy9"][0],G,"light"),(T["pat2"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.3,"sting",0.6),(T["phy1"][0],"whoosh",0.6),(wt("phy2a","buigt,"),"whoosh",0.4),(wt("phy2b","bundeltjes."),"pop",0.4),(wt("phy2b","spiervezels,"),"pop",0.4),(wt("phy2","motortje."),"pop",0.5),(wt("phy3","ATP."),"pop",0.5),
        (wt("phy3b","schouders"),"sting",0.4),(wt("phy3c","eindplaatje"),"riser",0.4,1.2),(wt("phy3c","trekken!"),"thud",0.7),(wt("phy4","vast"),"thud",0.6),(wt("phy5","ruggenmerg"),"whoosh",0.4),(wt("phy5","houdt"),"sting",0.5),(wt("phy5","stofjes"),"heartbeat",0.4,2.0),
        (wt("phy6","naald."),"whoosh",0.5),(wt("phy6","zoek"),"tick",0.3),(wt("phy6","prik"),"riser",0.4,0.5),(wt("phy7","raak!"),"thud",0.9),(wt("phy7","raak!")+0.05,"pop",0.6),
        (wt("phy8","reflex."),"whoosh",0.4),(wt("phy8","schok."),"thud",0.8),(T["phy9"][0]+0.4,"riser",0.4,0.6),(wt("phy10","pijn"),"thud",0.6)]
if __name__=="__main__": mix(D,60,sections,sfx)
