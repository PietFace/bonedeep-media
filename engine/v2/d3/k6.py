from h import *
M={}
FK=lambda t:tuple(max(0.,.35+.35*math.sin(t*4+i*.9)) for i in range(4))
# ---------------------------------------------------------------- halfbones
def hb_a(t,e): w=.05*math.sin(t*6); return patA(t,e,pat=dict(lky=-.1,hpitch=.06,hyaw=.24*math.sin(t*2.2),**Lh((-.30,1.10+w,.24)),**Rh((.26,1.10-w,.26))),phy=dict(point=e.on(t,"phy1",.2),lky=-.3*e.on(t,"phy1:feet",.2),hpitch=.18*e.on(t,"phy1:feet",.2),**Lh(seq(t,e,LD,("phy1",PT_),("phy1:feet",(-.34,.62,.42))))))
def handB(t,cu=None,col=None): J=handpose(FK(t) if cu is None else cu,opp=.2+.1*math.sin(t*3)); return [hand_skin(J,ghost=1,em=.10,forearm=.10)]+[recol(g,col,.0) if col else g for g in hand_bones(J,forearm=.09)]
def hb_b(t,e):
    f=ss(t,e.w("phy2:foot")-.45,e.w("phy2:foot")+.1); L=[]
    if f<.99: L+=TF(handB(t),Ry(.6*math.sin(t*1.1)),(-.55*f,.03,0),1.25*(1-.5*f))
    if f>.01: L+=TF(foot26(arch=1+.25*math.sin(t*3)),Ry(.35*math.sin(t*1.1)-.2),(.6*(1-f)-.02,-.10,0),1.20*(.5+.5*f))
    return studio(t,L,(.05,.13,.28),cx=.10*math.sin(t*.6),cy=.11,cz=1.02,ay=.055,fov=2.45)
def hb_c(t,e):
    k=e.on(t,"phy3",.4); g=.7+.3*math.sin(t*7); L=skeleton(); Y=(1.,.62,.05)
    if k>0: Q=[paint((s*.245,.785,.035),(.05,.095,.06),Y,k,.55*k*g) for s in(-1,1)]+[paint((s*.09,.03,.04),(.07,.055,.15),Y,k,.55*k*g) for s in(-1,1)]; [h.p.extend(Q) for h in L]
    return studio(t,TF(L,Ry(.35*math.sin(t*.8))),(.05,.13,.27),floorn=1,floory=0,cx=.2*math.sin(t*.5),cy=1.10,cz=3.6,ay=1.0,fov=2.45)
def hb_d(t,e):
    f=ss(t,e.w("phy4:feet")-.5,e.w("phy4:feet")); L=[]; q=.5+.5*math.sin(t*5)
    if f<.99: cu=(.55+.25*q,.15+.1*q,.12,.10); J=handpose(cu,thumb=.3*q,opp=.55+.12*q); L+=TF([hand_skin(J,ghost=1,em=.10,forearm=.10)]+hand_bones(J,forearm=.09)+[G([ell(J[1][-1]*.5+J[0][-1]*.5,(.010,)*3,(.95,.15,.25))],gl=.9,em=.2)],Ry(-.55),(-.7*f,.03,0),1.3)
    if f>.01:
        b=abs(math.sin((t-e.w("phy4:feet"))*4.5)); L+=TF(foot26(arch=.55+.75*b,col=BONE),I3,(.7*(1-f)-.02,-.04+.03*b,0),1.35); L.append(G([box((0,-.115,0),(.5,.02,.2),.01,(.20,.35,.55))],gl=.4)) if f>.9 else 0
    return studio(t,L,(.05,.18,.19),cx=.10*math.sin(t*.6)+.0,cy=.13,cz=1.05,ay=.055,fov=2.45)
def hb_z(t,e): return endduo(t,e,pat=dict(brow=1.,**Lh((-.34,1.08+.03*math.sin(t*7),.24)),**Rh((.28,1.08+.03*math.sin(t*7+1),.26))),pt="phy5")
def hb_o(c,t,e,p):
    x=e.w("phy3")-.12; f=e.w("phy2:foot")-.2; txt(c,t,"27",420,250,e.w("phy2:twenty-seven"),f,col=YEL); txt(c,t,"IN EACH HAND",520,74,e.w("phy2:twenty-seven"),f); txt(c,t,"26",420,250,e.w("phy2:twenty-six"),x,col=YEL); txt(c,t,"IN EACH FOOT",520,74,e.w("phy2:twenty-six"),x)
    txt(c,t,"106",360,220,e.w("phy3:one"),e.w("phy4")-.12,col=YEL); txt(c,t,"OUT OF 206",450,78,e.w("phy3:out"),e.w("phy4")-.12)
    txt(c,t,"PRECISE",360,120,e.w("phy4:precise")-.1,e.w("phy4:feet")-.3,col=LG); txt(c,t,"SPRINGY",360,120,e.w("phy4:springy")-.1,e.w("pat2")-.15,col=LG)
S5(M,"halfbones",hb_a,hb_b,hb_c,hb_d,hb_z,hb_o,y=(1500,1600,1700,1600,1500))
# ---------------------------------------------------------------- disc
def di_a(t,e): return patA(t,e,pat=dict(yaw=.55,hyaw=-.05,bend=.32+.02*math.sin(t*9),hup=.8,bang=-.45,smile=-.9,**Lh((-.16,.92,-.12)),**Rh((.24,.92+.03*math.sin(t*8),.32))),phy=dict(brow=.8,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))),L=[G([ell(hw(-.40,.25,.55,(-.02,.93,-.15)),(.08,.09,.07),(1,.10,.05))],ghost=1,em=.35+.15*math.sin(t*9))])
def di_b(t,e):
    f=e.on(t,"phy2:firmly",.3); tug=(1-f)*math.sin(t*3)*.0+.008*math.sin(t*26)*f*(t<e.w("phy2:firmly")+1.); L=[vertebra(.036,1.15),vertebra(-.036,1.15),vertebra(.108,1.15),vertebra(-.108,1.15)]; L+=[G([cyl((tug*(i==0),y,0),.0345,.0155,.007,CART)],gl=.6,ss=.5,em=.12*(i==0)) for i,y in enumerate((0,.072,-.072))]
    if f>0: L+=[G([tor((0,y,0),.0345,.0045,(.20,1.,.45))],em=.8*f) for y in(.0145,-.0145)]
    L+=[arrow3((.075+.02*math.sin(t*6),0,.02),(.125+.02*math.sin(t*6),0,.02),.0055,(1.,.2,.1),em=.5)] if t>e.w("phy2:attached") else []
    return studio(t,TF(L,Ry(-.75+.25*math.sin(t*.8)),(0,0,0),3.0),(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.18,cz=1.60,ay=.03,fov=2.45)
def dtop(t,b=0.,s=0.,irr=0.):
    """disc from above/behind: b bulge/leak 0..1, s shrink 0..1"""
    L=[]; sx=v(1.,1.,.80); 
    for i,(r,c) in enumerate(((.250,(.55,.72,.86)),(.205,(.66,.82,.93)),(.160,(.55,.72,.86)),(.118,(.66,.82,.93)))): L.append(G([ell((0,.0,0),(r,.052+.006*i,r*.80),c)],gl=.6,ss=.4))
    q=1-.88*s; L.append(G([ell((0,.030,0),(.092-.012*b,.052,.068),(.98,.45,.42))],gl=.9,ss=.6,em=.12))
    if b>.02:
        pr=[ell((.030*u*b,.036,(.05+.20*u*b*(1-.7*s))),(.040+.012*u*q,.036,.036+.008*u),(.98,.45,.42)) for u in np.linspace(0,1,6)]+[ell((.030*b+.012*ss(b,.6,1),.032,.05+.20*b*(1-.7*s)+.01),(.030+.034*ss(b,.6,1)*q,.030+.016*ss(b,.6,1)*q,.030+.020*ss(b,.6,1)*q),(.98,.40,.38))]; L.append(G(pr[:6],k=.03,gl=.9,ss=.6,em=.12)); L.append(G(pr[6:],k=.03,gl=.9,ss=.6,em=.12))
    c=lerpc(NRV,(1.,.12,.05),irr); g=irr*(.6+.4*math.sin(t*10))
    L.append(G([cap((0,.02,.42),(0,.02,.52),.085,.085,(.95,.80,.45))],gl=.5)); L.append(nerve([v(.03,.03,.42),v(.10,.03,.345),v(.24,.03,.33),v(.46,.0,.42)],.030,c,em=.15+.6*g)); L.append(nerve([v(-.03,.03,.42),v(-.10,.03,.345),v(-.24,.03,.33),v(-.46,.0,.42)],.030))
    return L
DV=dict(cy=1.0,cz=1.25,ay=-.0,az=.12,fov=2.35)
def di_c(t,e): b=ss(t,e.w("phy3:bulge")-.2,e.w("phy3:out")+.2); i=e.on(t,"phy3:irritate",.3); return studio(t,dtop(t,b,0,i),(.12,.06,.16),cx=.12*math.sin(t*.7),**DV)
def di_d(t,e): s=ss(t,e.w("phy4:shrink")-.2,e.w("phy4$")); return studio(t,dtop(t,1,s,(1-ss(s,.2,.7))*.8),(.05,.17,.18),cx=.12*math.sin(t*.7),**DV)
def di_z(t,e): s=e.on(t,"phy5:numb",.3); return endduo(t,e,pt="phy5:numb",phy=dict(smile=1.-1.*s,bang=.12*s),pat=dict(smile=.8-1.*s,bang=-.35*s))
def di_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"DISC",(.09,0,.06),840,760,e.w("phy2:disc"),e.w("phy2:firmly"),76,LB)
    y=e.w("phy4")-.12; label(c,t,p,"SOFT CENTER",(0,.08,0),290,420,e.w("phy3:soft"),y,68,maxw=430); label(c,t,p,"NERVE",(.30,.05,.345),850,1330,e.w("phy3:nerve")-.1,y,76,YEL)
    txt(c,t,"MANY SHRINK",330,110,e.w("phy4:many"),e.w("pat2")-.15,col=LG); txt(c,t,"BY THEMSELVES",440,96,e.w("phy4:themselves")-.2,e.w("pat2")-.15)
S5(M,"disc",di_a,di_b,di_c,di_d,di_z,di_o,stampy=370)
# ---------------------------------------------------------------- backscratch
def bspose(k,t=0.,m=1,gap=.10):
    """seen from behind. k 0..1 into pose; m=1 left hand on top"""
    T_=(.0-.01*m,1.02+gap/2,-.175); B_=(.0+.01*m,1.0-.08-gap/2,-.185); f=lambda a,b:tuple(x+(y-x)*k for x,y in zip(a,b)); up,dn=("l","r") if m>0 else ("r","l"); d={}
    for s,q,o,eh in((up,T_,LD if up=="l" else RD,1.6),(dn,B_,LD if dn=="l" else RD,-.6)): w=f(o,q); d.update({s+"x":w[0]+(.16*math.sin(math.pi*k)*(-1 if s=="l" else 1)),s+"y":w[1]+.15*math.sin(math.pi*k)*(s==up),s+"z":w[2],s+"eh":-.5+(eh+.5)*k})
    return d
def bk_a(t,e):
    r=ss(t,.5,1.1); k=max(.0,ss(t,1.0,1.8)); s=e.talk(t,"pat"); g=.11+.03*math.sin(t*9)*(t>e.w("pat1")); q=e.on(t,"pat1",.3); return duo(t,e,pat=dict(x=-.34,yaw=.2+(math.pi-.2)*r,hyaw=-.5*q,roll=.05*math.sin(t*7)*q,**bspose(k,t,1,g)),phy=dict(point=1,x=.50,brow=.6,**Lh((-.32,1.00,.36))),cam=punch(t,3.3,4.3))
def bk_b(t,e):
    a=e.on(t,"phy2:outward",.5); b=e.on(t,"phy2:inward",.5); w=.12*math.sin(t*4); s=ss(t,e.w("phy2:bottom")-.4,e.w("phy2:bottom")); L=TF(shoulder(el=2.5,rot=-.2+1.2*a+w*a,upr=.75),I3,(.04-1.2*s,-.02,0),1.0)+TF(shoulder(el=-.10,rot=.3-1.4*b-w*b,upr=-.12),I3,(.04+1.2*(1-s),.18,0),1.0)
    def curl(c,ax,r,s0,col,k): 
        q=[c+(Rz(ax)@v(r*math.cos(u),0,r*math.sin(u))) for u in np.linspace(.2,.2+s0*4.2*max(.05,k),9)]; return [G([cap(x,y,.011,.011,col) for x,y in zip(q[:-2],q[1:-1])]+[cap(q[-2],q[-1]+(q[-1]-q[-2])*.6,.028,.003,col)],em=.8)]
    if a>.05 and s<.6: L+=curl(v(.04-1.2*s,-.02,0)+Rz(2.5)@v(.02,-.24,0),2.5,.085,-1,(.2,1.,.45),a)
    if b>.05: L+=curl(v(.04,.18,0)+v(.0,-.26,0),0,.085,1,(1.,.70,.1),b)
    return studio(t,L,(.05,.13,.27),cx=.08*math.sin(t*.8),cy=.06,cz=1.65,ay=.02,fov=2.45)
def bk_c(t,e):
    u=e.on(t,"phy3:upper",.4); L,_=bust(yaw=.10*math.sin(t*2)); g=.6+.4*math.sin(t*7); L=L+[G([ell((s*.185,-.075,-.01),(.075*(1+.06*g),)*3,(.20,1.,.45))],ghost=1,em=.55*e.on(t,"phy3:both",.3)) for s in(-1,1)]+[G([ell((0,-.17,-.05),(.055,.13,.06),(1.,.75,.1))],ghost=1,em=.55*u*g)]; return studio(t,TF(L,Ry(math.pi+.30*math.sin(t*.7))),(.05,.17,.20),cx=0,cy=.08,cz=1.55,ay=.02,fov=2.45)
def bk_d(t,e):
    w=e.w("phy4:swap"); k=1-ss(t,w-.1,w+.35)+ss(t,w+.45,w+.95); m=1 if t<w+.4 else -1; return duo(t,e,pat=dict(x=-.34,yaw=math.pi,hyaw=.0,**bspose(k,t,m,.10 if m>0 else .24+.02*math.sin(t*9))),phy=dict(x=.50,smile=1.2),cam=dict(cz=4.0,cy=1.35,ay=1.12))
def bk_z(t,e): r=1-ss(t,e.w("pat2$"),e.w("pat2$")+.5); return endduo(t,e,pt="phy5",pat=dict(yaw=.18+(math.pi-.18)*r,hyaw=.24-.9*r,hroll=.1*r,**bspose(r,t,-1,.24)))
def bk_o(c,t,e,p):
    x=e.w("phy3")-.12; m=e.w("phy2:bottom")-.2; txt(c,t,"TOP ARM",330,100,e.w("phy2:top"),m); txt(c,t,"TURNS OUT",440,104,e.w("phy2:outward")-.2,m,col=LG); txt(c,t,"BOTTOM ARM",330,100,m,x); txt(c,t,"TURNS IN",440,104,e.w("phy2:inward")-.2,x,col=YEL)
    y=e.w("phy4")-.12; txt(c,t,"BOTH SHOULDERS",330,100,e.w("phy3:both"),y,col=LG); txt(c,t,"+ UPPER BACK",440,94,e.w("phy3:upper"),y,col=YEL)
    txt(c,t,"NOW SWAP",330,112,e.w("phy4"),e.w("phy4:one"),col=YEL); txt(c,t,"NORMAL!",330,112,e.w("phy4:normal")-.1,e.w("pat2")-.15,col=LG)
S5(M,"backscratch",bk_a,bk_b,bk_c,bk_d,bk_z,bk_o,hook_end="phy1:one+0.6",y=(1560,1580,1580,1620,1500))
# ---------------------------------------------------------------- hiccups
def hic(t,ts): return sum(max(0,math.sin((t-a)/.30*math.pi))*(a<=t<a+.30) for a in ts)
HT=lambda e:[.02,e.S["pat1"]["words"][-2]["t0"]-.05,e.S["pat1"]["t1"]+.1]
def hi_a(t,e): h=hic(t,HT(e)); return patA(t,e,pat=dict(bob=.10*h,open=max(e.talk(t,"pat"),.7*h),brow=.6+.6*h,bang=-.3,smile=-.2,wide=.05,**Lh((-.06,1.02+.08*h,.22))),phy=dict(brow=.6+.3*h,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))))
def hi_b(t,e):
    w=e.w("phy2:suddenly"); q=max(0,math.sin((t-w)*2.6))**.6 if t>w else .12*math.sin(t*2); L=[]; g=torso(t,br=0); y=.055-.085*q
    for i,G_ in enumerate(g[:5]): L.append(G_)
    L.append(G([ell((s*.062,.185-.03*q,.0),(.052*(1+.12*q),.100*(1+.35*q),.056),(.95,.56,.57)) for s in(-1,1)],k=.01,gl=.5,ss=.5)); L.append(G([ell((0,y-.01,0),(.140,.052*(1-.75*q)+.010,.085),(1.,.12,.08)),ell((0,y-.045,0),(.136,.048*(1-.75*q)+.008,.081),(1.,.12,.08),sub=1)],gl=.6,ks=.006,em=.25+.35*q)); L.append(g[-1])
    if q>.05 and t>w: L+=[G([ell((.0,.62-((t*1.3+i*.2)%1)*.42,.03),(.012,)*3,(.45,.95,1.))],em=1.4) for i in range(5)]+[arrow3((.215,.16,.12),(.215,.02,.12),.012,(1.,.85,.1),em=.7)]
    return studio(t,TF(L,Ry(.25*math.sin(t*.8))),(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.16,cz=1.62,ay=.15,fov=2.45)
def hi_c(t,e):
    w=e.w("phy3:snap"); h2=e.w("phy3:hic"); op=1-ss(t,w-.04,w+.06)+ss(t,w+.45,w+.7)*(t<h2)*(1-ss(t,h2-.08,h2-.02)); op=max(0,min(1,op)); L=[G([tor((0,0,0),.30,.075,(.92,.52,.50),Rx(math.pi/2)),tor((0,0,-.06),.30,.09,(.80,.36,.36),Rx(math.pi/2))],k=.04,gl=.7,ss=.6),G([ell((0,.40,.02),(.20,.10,.06),(.95,.66,.60))],gl=.7,ss=.6),G([cyl((0,0,-.30),.28,.02,.01,(.10,.02,.03),Rx(math.pi/2))])]
    for i in range(3): L.append(G([tor((0,0,-.10-.06*i),.25,.022,(.70,.30,.30),Rx(math.pi/2))],gl=.5))
    a=.42*op+.015
    for s in(-1,1): d=v(s*math.sin(a),-math.cos(a),0); p0=v(0,.24,0); L.append(G([cap(p0,p0+d*.50,.030,.040,(.98,.93,.86)),cap(p0+v(s*.09,-.02,-.02),p0+v(s*(.10+.17*op),-.46,-.02),.075,.085,(.95,.62,.58))],k=.02,gl=.9,ss=.5))
    if op>.4: L+=[G([ell((.05*math.sin(i*2.),.02-.04*i%.2,.45-((t*1.8+i*.2)%1)*.7),(.014,)*3,(.45,.95,1.))],em=1.3) for i in range(5)]
    sh=.02*math.sin(t*50)*math.exp(-max(0,t-w)*8)*(t>w); return studio(t,L,(.15,.05,.09),cx=.10*math.sin(t)+sh,cy=.16,cz=1.85,ay=.09+sh,fov=2.45)
def hi_d(t,e): w=e.w("phy4:one"); ts=[w+.1+.62*i for i in range(8)]; h=hic(t,ts); return duo(t,e,pat=dict(bob=.09*h,open=.7*h,brow=.5+.6*h,smile=-.2 if t>w else .3,wide=.05,**Lh((-.06,1.02+.08*h,.22))),phy=dict(brow=.9,**(dict(Lh((-.36,.90,.30)),**Rh((.38,.90,.30))) if t<w-.1 else {})),cam=dict(cz=4.3),L=clock3((-.42,2.13,-.30),(t-w)*4 if t>w else 0,1.25))
def hi_z(t,e): h=hic(t,[e.S["pat2"]["words"][-1]["t0"]-.02,e.w("phy5:soon")]); return endduo(t,e,pat=dict(bob=.10*h,open=max(e.talk(t,"pat"),.7*h),brow=.8+.5*h,smile=.2),pt="phy5:more")
def hi_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"DIAPHRAGM",(.10,.03,.08),800,1370,e.w("phy2:muscle"),x,70,LR,maxw=470); txt(c,t,"AIR RUSHES IN",330,100,e.w("phy2:air"),x,col=LB)
    y=e.w("phy4")-.12; txt(c,t,"VOCAL CORDS",330,104,e.w("phy3:vocal"),e.w("phy3:hic")-.05); txt(c,t,"SNAP SHUT",440,96,e.w("phy3:snap")-.05,e.w("phy3:hic")-.05,col=LR); txt(c,t,"HIC!",430,200,e.w("phy3:hic")-.03,y,col=YEL)
    w=e.w("phy4:one"); z=e.w("pat2")-.15
    if w<=t<z: n=int(68*ss(t,w+.2,e.w("phy4:years"))); txt(c,t,f"{n} YEARS",340,130,w,z,col=YEL,cx=640,maxw=560)
S5(M,"hiccups",hi_a,hi_b,hi_c,hi_d,hi_z,hi_o,sfx=[("phy3:snap","pop",.5)])
# ---------------------------------------------------------------- tennis elbow
def te_a(t,e): h=v(-.27,1.0+.02*math.sin(t*5),.30); return patA(t,e,pat=dict(yaw=.10,brow=1,bang=-.3,smile=-.3,lkx=-.1,hyaw=-.10+.34*ss(t,1.6,2.),hroll=.10,**Lh(tuple(h)),**Rh((.36,.92,.22))),phy=dict(brow=.8,point=0),L=racket(hw(-.40,.25,.10,h)+v(0,.13,.03),Rz(.12+.10*math.sin(t*4))@Rx(-.1),1.1))
def exarm(t,k=0.,grip=0.,hot=0.,act=0.,tw=0.):
    """back view of a right forearm, fingers up; k wrist lift (towards viewer = extension)"""
    J=handpose((1.25*grip,)*4 if grip>0 else (.12,)*4,opp=.35*(grip>0)+.15,thumb=.4*grip); W=Rx(k); h=TF([hand_skin(J,ghost=1,em=.10,W=W.T)],W); b=TF(hand_bones(J,W=W.T),W); L=h+b
    el=v(.035,-.275,.0); L.append(bones([cap((0,-.31,0),(0,-.62,0),.017,.019,BONE),ell((.026,-.285,0),(.022,.022,.020),BONE),ell((-.026,-.285,0),(.024,.022,.020),BONE)],k=.02,fr=80,amp=.0005)); L.append(G([cap((0,-.28,0),(0,-.62,0),.044,.056,SKIN)],ghost=1,em=.10))
    for x,z,r in((.018,-.016,.0135),(.004,-.021,.0145),(-.010,-.018,.0125)): m=W@v(x*1.1,.03,-.013); L.append(muscle([el+v(-.004,0,-.012),v(.030+x*.35,-.235,z-.006),v(.018+x*.6,-.165,z-.010-.004*act),v(x*1.05,-.07,-.017),v(x,-.005,-.017),m],r+.003*act,(.92,.12,.08),peak=.36,tend=.22,em=.12+.35*act))
    for g in L: 
        if hot>0 and not g.a[5]: g.p.append(paint(el+v(0,0,-.012),(.032,.036,.034),(1.,.75,.05),.9*hot,1.1*hot*(.7+.3*math.sin(t*10))))
    return TF(L,Ry(math.pi+tw),(0,.14,0)),(lambda q:Ry(math.pi+tw)@v(*q)+v(0,.14,0))
def te_b(t,e): q=.5+.5*math.sin(t*3.4); L,_=exarm(t,-.55*q,0,e.on(t,"phy2:spot",.3),q); return studio(t,L,(.05,.13,.27),cx=.22*math.sin(t*.8),cy=.03,cz=1.40-.25*e.on(t,"phy2:pull",.8),ax=0,ay=-.02-.06*e.on(t,"phy2:pull",.8),fov=2.45)
def te_c(t,e): q=.5+.5*math.sin(t*5); L,f=exarm(t,-.12,1.,.5+.5*e.on(t,"phy3:overload",.3),.5+.5*q,.35*math.sin(t*5)); s=TF(screwdriver((0,.0,0),I3,1.15),Rz(1.45),(0,0,0),1.); L+=TF(s,Ry(math.pi+.35*math.sin(t*5)),(0,.225,.035)); return studio(t,L,(.14,.07,.08),cx=.12*math.sin(t*.8),cy=.03,cz=1.45,ax=0,ay=.045,fov=2.45)
def te_d(t,e):
    q=e.w("phy4:slowly")-.12
    if t<q: n=e.w("phy4:nine"); L=[g for i in range(10) for g in [G(pawn((i%5-2)*.26,(.20 if i<5 else -.20),lerpc((.90,.20,.12),(.12,.82,.42),ss(t,n+.06*i,n+.06*i+.15) if i!=7 else 0.),1.7),k=.012,gl=.5)]]; return studio(t,L,(.05,.15,.24),floorn=1,floory=0,cx=.3*math.sin(t*.5),cy=.95,cz=2.6,ay=.20,fov=2.4)
    k=.5+.5*math.sin((t-q)*3.2); L,f=exarm(t,.25-.75*k,1.,0,k); L=TF(L,Rz(math.pi/2-.0),(0,0,0)); H_=Rz(math.pi/2)@f(Rx(.25-.75*k)@v(0,.075,.030)); L+=dumb(H_,Ry(math.pi/2),.62); L=TF(L,Ry(.75)); return studio(t,L,(.05,.18,.18),cx=-.05,cy=.16,cz=1.55,ax=.03,ay=.0,fov=2.45)
def te_z(t,e): h=seq(t,e,LD,("phy5",(-.30,1.04,.34))); L=screwdriver(hw(.44,.12,-.22,h)+v(0,.03,.03),Rz(.25+.15*math.sin(t*6)),1.25) if t>e.w("phy5")+.2 else []; return duo(t,e,pat=dict(brow=.9,smile=.9),phy=dict(smile=1.4,**Lh(h)),cam=dict(cz=4.35),L=L)
def te_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"LIFT YOUR WRIST",(-.03,.0,.03),215,420,e.w("phy2:lift"),e.w("phy2:they"),60,LR,maxw=350); label(c,t,p,"HERE",(-.035,-.135,.02),200,1270,e.w("phy2:one"),x,84,YEL)
    y=e.w("phy4")-.12; q=e.w("phy4:slowly")-.12
    for s,r,yy_ in(("GRIPPING","phy3:gripping",330),("TWISTING","phy3:twisting",426),("LIFTING","phy3:lifting",522)): txt(c,t,s,yy_,84,e.w(r),y)
    txt(c,t,"9 OUT OF 10",340,120,e.w("phy4:nine"),q,col=LG); txt(c,t,"BETTER WITHIN A YEAR",450,78,e.w("phy4:recover"),q); txt(c,t,"SLOWLY BUILD UP",350,100,q+.12,e.w("pat2")-.15,col=LG)
S5(M,"tenniselbow",te_a,te_b,te_c,te_d,te_z,te_o)
