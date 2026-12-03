import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/remodel_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,G,"light"),(T["phy2"][0],Em,"tense"),(T["phy3"][0],G,"light"),(T["pat2"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.05,"whoosh",0.5),(T["phy1"][0]+0.6,"whoosh",0.6),(wt("phy2","dissolve"),"riser",0.4,0.8),
        (wt("phy3","build"),"pop",0.5),(wt("phy4","every"),"tick",0.4),(wt("phy4","new.")-0.2,"thud",0.7),(wt("pat2","merry"),"sting",0.6),(wt("phy5","stronger."),"thud",0.6)]
if __name__=="__main__": mix(D,53,sections,sfx)
