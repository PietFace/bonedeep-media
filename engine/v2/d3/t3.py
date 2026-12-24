import sys,cv2,numpy as np,time,rr; rr.build()
from ana import *
J=handpose((0,.03,.05,.0),opp=0); J2=handpose((.05,.1,.12,.75),opp=1.)
S=[dict(scene=4,cz=3.4,cy=1.0,ay=.9,fov=2.6,floorn=1,bgr=.06,bgg=.22,bgb=.28,L=skeleton()),
 dict(scene=4,cz=1.05,cy=.0,ay=-.02,fov=2.6,L=[hand_skin(J,ghost=1,em=.12)]+hand_bones(J)),
 dict(scene=4,cz=1.05,cy=.0,ay=-.02,fov=2.6,bgr=.10,bgg=.08,bgb=.22,L=[hand_skin(J2),nails(J2)]),
 dict(scene=4,cz=3.0,cx=1.3,cy=.3,ay=-.05,fov=2.6,L=brain()+[muscle([(-.6,-.9,0),(0,-.85,.1),(.6,-.9,0)],.14)]),
 dict(scene=0,cz=5,ax=0,ay=1,fov=2.4,C2=dict(x=0,z=.6,sc=.55,bob=-.42,flz=.42,frz=.42,fly=.0,fry=.0,flp=-1.2,frp=-1.2,kout=.6,open=.6,brow=.5),C0=dict(x=-.55,bend=1.5,hz=-.15,hup=0,lx=-.12,ly=.12,lz=.30,rx=.12,ry=.12,rz=.30),C1=dict(x=.62,bob=-.22,hz=-.25,bend=.3,hup=1)),
 dict(scene=5,cz=5,cy=1.2,ay=1,fov=2.2,C0=dict(x=0,yaw=1.2,lean=.1))]
im=[]
for s in S:
    t=time.time(); o,d=rr.render(s,540,960,1); print(round(time.time()-t,2)); im.append(o)
cv2.imwrite("/tmp/t3.jpg",np.clip(np.hstack(im)*255,0,255).astype(np.uint8)[...,::-1])
