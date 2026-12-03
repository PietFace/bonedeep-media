import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/rup_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,WARN,"tense"),(T["phy2"][0],Em,"tense"),(T["phy4"][0],G,"light"),(T["phy5"][0],G,"up")]
def sfx(TL):
    T,wt=_T(TL); return [(0.25,"pop",0.9),(0.27,"thud",0.7),(T["phy1"][0],"whoosh",0.6),(wt("phy2","tore."),"sting",0.6),
        (wt("phy3","surgery"),"tick",0.5),(wt("phy3","boot"),"thud",0.5),(wt("phy4","both"),"riser",0.4,0.5),(wt("phy5","six"),"thud",0.6)]
if __name__=="__main__": mix(D,52,sections,sfx)
