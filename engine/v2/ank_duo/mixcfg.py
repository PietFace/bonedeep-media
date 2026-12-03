import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/ank_duo"
def _T(TL): return {x['id']:(x['t0'],x['t1']) for x in TL.segs}, TL.wt
def sections(TL):
    T,wt=_T(TL); return [(0,WARN,"tense"),(T["phy2"][0],Em,"tense"),(wt("phy4","move"),G,"light"),(T["pat2"][0],Em,"tense")]
def sfx(TL):
    T,wt=_T(TL); return [(wt("pat1","rolled")-0.2,"crack",0.7),(T["phy1"][0],"whoosh",0.6),(wt("phy2","rolls"),"whoosh",0.4),
        (wt("phy2","tears."),"pop",0.8),(wt("phy3","swells"),"heartbeat",0.4,1.6),(wt("phy4","move"),"thud",0.6),(wt("phy5","checked"),"sting",0.5)]
if __name__=="__main__": mix(D,47,sections,sfx)
