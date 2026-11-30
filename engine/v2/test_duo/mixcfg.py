import sys; sys.path.insert(0,"/home/claude/v2/mascot")
from duomix import *
D="/home/claude/v2/test_duo"
def sections(TL):
    T={x['id']:(x['t0'],x['t1']) for x in TL.segs}; wt=TL.wt
    return [(0,G,"light"),(T["phy2"][0],WARN,"tense"),(T["phy4"][0],G,"light"),(T["pat2"][0],G,"up")]
def sfx(TL):
    T={x['id']:(x['t0'],x['t1']) for x in TL.segs}; wt=TL.wt
    return [(0.05,"whoosh",0.5),(wt("pat1","easy!"),"pop",0.4),(wt("phy2","caving"),"sting",0.6),
            (wt("phy3","hip"),"thud",0.6),(T["phy4"][0],"whoosh",0.5),(T["pat2"][0],"riser",0.4,0.8),
            (T["phy5"][0],"thud",0.7)]
if __name__=="__main__": mix(D,31,sections,sfx)
