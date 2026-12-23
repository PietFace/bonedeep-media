
import sys,os,shutil; sys.path.insert(0,"/home/claude/v2/jan"); sys.path.insert(0,"/home/claude/v2/mascot"); sys.path.insert(0,"/home/claude/v2")
import common as C, duomix as M
S="/home/claude/v2/jan/ep/heart"; D="/home/claude/v2/d3/a"; os.makedirs(D,exist_ok=True)
for f in("vo.wav","timeline.json"): shutil.copy(S+"/"+f,D)
TL=C.Timeline(D+"/timeline.json")
sfx=[(0,"thud",.9),(0,"whoosh",.7,.6),(.8,"heartbeat",.8,2.4),(3.35,"whoosh",.9,.75),(3.98,"thud",.8),(4.0,"heartbeat",1.0,8.6),(5.28,"pop",.4),(8.66,"whoosh",.7,.5),(8.8,"thud",.5),(10.5,"whoosh",.7,1.6),(11.67,"thud",.7),(12.78,"whoosh",.7,.5),(13.4,"whoosh",.7,2.0),(14.3,"thud",.7),(16.35,"whoosh",.5,.4),(18.52,"whoosh",.6,.4),(19.45,"thud",.6),(TL.total-1.5,"pop",.4)]
C.make_mix(TL,D,dict(bpm=112,seed=101,arp_step=1,sections=[(0,M.G,"light"),(4.0,M.Em,"tense"),(12.88,M.G,"up"),(16.42,M.G,"light"),(18.6,M.G,"up")],drops=[],sfx=sfx))
