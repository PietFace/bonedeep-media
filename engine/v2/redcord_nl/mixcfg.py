import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/redcord_nl"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["phy3"][0],Em,"tense"),(T["phy4"][0],G,"light"),(T["pat2"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.05,"whoosh",0.5),(T["phy1"][0]+0.3,"whoosh",0.6),(wt("phy2","grote"),"thud",0.5),(wt("phy2","kleine,"),"pop",0.5),
        (wt("phy3","later"),"sting",0.5),(wt("phy4","wiebelig."),"whoosh",0.4),(wt("phy4","kleine"),"pop",0.5),
        (wt("phy5","elastiek"),"pop",0.4),(wt("phy5","zwaarder."),"thud",0.6),(T["phy6"][0]+2.6,"pop",0.6),(wt("phy7","team"),"thud",0.6)]
if __name__=="__main__": mix(D,70,sections,sfx)
