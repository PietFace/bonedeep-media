from film import *
from k2 import bodyside, headghost
M={}
# ================================================================= nerve speed
def box3(x,z,s=.15,ry=.4): return [G([box((x,s,z),(s*1.15,s,s),.012,(.62,.40,.20),Ry(ry))],tex=6,gl=.2,dir=(1,0,0)),G([box((x,s*2+.001,z),(s*1.16,.004,s*.22),.002,(.85,.72,.48),Ry(ry))])]
def ns_a(t,e):
    h=abs(math.sin(t*7.5)); k=ss(t,0,.12); p=duo(t,e,pat=dict(yaw=.55,bob=.05*h,fly=.0,flz=.0,fry=.24+.02*math.sin(t*20),frz=.30,frp=-.35,smile=-.9,brow=.9,bang=-.1,open=max(.7*(t<1.4),e.talk(t,"pat")),lky=-.2,**Rh((.16,.46,.36)),**Lh((-.42,1.0+.06*math.sin(t*15),.15)),roll=.10*math.sin(t*7.5)),phy=dict(brow=.9),cam=punch(t,3.1,4.35),L=box3(-.02,.85,.12))
    f=v(-.40+math.cos(.55)*.12+math.sin(.55)*.42,.31+.0*h,.25-math.sin(.55)*.12+math.cos(.55)*.42); g=.7+.3*math.sin(t*16); p["L"].append(G([ell(f,(.10*g,.085*g,.10*g),(1,.10,.05))],ghost=1,em=.35)); return p
def car(col=(.05,.25,.85)):
    K_=(.03,.03,.035); b=[box((0,.10,0),(.34,.045,.085),.03,col),box((-.10,.16,0),(.16,.05,.055),.04,col),cap((.30,.10,0),(.56,.075,0),.042,.024,col),box((-.02,.095,0),(.18,.035,.17),.03,col)]
    w=[cyl((x,.095,z),.095,.050,.018,K_,Rx(math.pi/2)) for x in(.38,-.34) for z in(-.20,.20)]+[cap((x,.10,-.2),(x,.10,.2),.010,.010,K_) for x in(.38,-.34)]
    h=[cyl((x,.095,z+(.052 if z>0 else -.052)),.042,.006,.003,(.8,.8,.85),Rx(math.pi/2)) for x in(.38,-.34) for z in(-.20,.20)]
    return [G(b,k=.03,gl=1.),G(w,gl=.3),G(h,gl=.9),G([box((.58,.055,0),(.055,.008,.23),.005,(.95,.75,.05)),box((-.46,.25,0),(.055,.010,.17),.005,(.95,.75,.05)),box((-.46,.18,.15),(.03,.07,.006),.003,(.95,.75,.05)),box((-.46,.18,-.15),(.03,.07,.006),.003,(.95,.75,.05))],gl=.8),G([ell((.04,.20,0),(.055,.055,.05),(.95,.95,.95)),ell((.075,.205,0),(.035,.025,.043),(.05,.05,.08))],gl=1.),G([tor((.03,.215,0),.085,.010,K_)],gl=.6)]
def ns_b(t,e):
    s0,s1,s2=e.w("phy1"),e.w("phy2:up"),e.w("phy3"); sp=kf(t,(s0,0.),(s1,4.),(s1+2.,9.),(20,9.)); D=0
    D=9*max(0,t-s1-1)+4.5*max(0,min(t-s1,1))**2 if t>s1 else 0; D+=.8*max(0,t-s0); nx=kf(t,(s0,-.62),(s1,-.50),(s1+1.5,-.05),(s2,.0),(s2+1.9,1.15)); cx_=kf(t,(s0,-.35),(s1,-.10),(s1+1.5,.15),(s2,.12),(s2+1.6,-.70)); L=[]
    dash=[]
    for i in range(-5,8): x=((i*.55-D)%7.15)-3.0; dash.append(box((x,.004,-.36),(.13,.004,.018),.002,(.95,.95,.95))) 
    L.append(G(dash)); L.append(G([box((((i*.3-D)%4.2)-2.1,.02,-1.05),(.075,.02,.035),.006,(.9,.1,.1) if i%2 else (.95,.95,.95)) for i in range(14)]))
    q=[v(-3.2+.28*i,.17+.022*math.sin(i*1.3+D*1.2),.30) for i in range(24)]; L.append(G(chain(q,.028,col=NRV,n=1),k=.006,gl=.5,em=.12)); pos=v(nx,.17,.30); j=.01*math.sin(t*60)
    L.append(G([ell(pos,(.085+j,.075,.075),(1,.95,.55))],em=2.)); L+=[G([ell(pos-v(.10+.09*i,0,0),(.09-.008*i,.055-.006*i,.055-.006*i),(1,.80,.2))],em=1.6-.22*i) for i in range(6)] if sp>1 else []
    L+=TF(car(),I3,(cx_,.0+.003*math.sin(t*50)*(sp>1),-.70),1.05)
    if sp>3: L.append(G([cap(((-((D*1.7+i*.77)%4.4)+2.2),.25+.16*(i%4),-.9-.25*(i%3)),((-((D*1.7+i*.77)%4.4)+2.2)-.45,.25+.16*(i%4),-.9-.25*(i%3)),.004,.002,(.8,.9,1.)) for i in range(12)],em=.7))
    return studio(t,L,(.10,.11,.16),floorn=1,cx=.55-.35*ss(t,s1,s1+2),cy=.95-.1*ss(t,s1,s2),cz=2.55,ax=.02,ay=.20,az=-.2,fov=2.05,croll=.03*math.sin(t*1.1))
def ns_c(t,e):
    L,hm,pts,hand,hd=bodyside(.0,.0,t,(.55,.20,.18)); N=[v(.17,.03,.02),v(.05,.04,.02),v(-.01,.10,.02),v(-.03,.45,.02),v(-.04,.75,.02),v(-.02,.95,.02)]+[q+v(-.03,0,.02) for q in pts[2::2]]+[hd]; t0=e.w("phy4"); L.append(nerve(N,.0085,n=4)); s=e.w("phy4:slow")
    for i in range(2): L.append(pulse(N,((t-t0)*1.15+i*.5)%1,.026,(1,.95,.5),em=1.8,n=4))
    u=.03+.36*max(0,t-s)/5.; q=pathpt(N,u,4); L.append(G([ell(q,(.036,.036,.036),(1,.10,.05))],em=1.7)); L.append(G([ell((.16,.04,.0),(.08,.06,.07),(1,.12,.05))],ghost=1,em=.4+.15*math.sin(t*9))); L.append(G([ell(hd+v(-.0,.02,0),(.055,.05,.05),BRAIN)],tex=3,fr=90,amp=.004,em=.2)) if 0 else None
    return studio(t,L,(.06,.10,.24),floorn=1,cx=.6*math.sin(t*.35-4.6),cy=.95,cz=3.75,ax=.02,ay=.95,fov=2.45)
def ns_d(t,e): return duo(t,e,pat=dict(brow=.9,smile=1.,point=1,**Rh(kf(t,(18.6,RD),(19,(.26,1.06,.34)),(20.4,(.26,1.06,.34)),(20.8,RD)))),phy=dict(smile=1.3,**Lh(kf(t,(20.6,LD),(21,(-.34,.93,.38)),(24.5,(-.34,.93,.38))))),cam=dict(cz=4.4),L=box3(-.02,.85,.12))
def ns_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy4")-.12:
        s=e.w("phy2:hundred"); k=e.w("phy2:that's")
        if t<k: 
            if t>s: words(c,["120","M/S"],340,150,hi=0,pop=pop(t,s))
        elif t<e.w("phy3"): words(c,[str(int(430*eo(t,k,e.w("phy2:thirty")))),"KM/H"],340,150,hi=0)
        else: txt(c,t,"NERVE: 430 KM/H",330,100,e.w("phy3"),hi=1); txt(c,t,"RACE CAR: ~370 KM/H",440,76,e.w("phy3:formula"),hi=2,hc=LB)
        X,Y=proj(p,(p["L"][3].p[0].a[0],.17,.3)); words(c,["NERVE","SIGNAL"],1270,54,cx=330,col=YEL) if t<e.w("phy3") else None; words(c,["RACE","CAR"],720,54,cx=760,col=LB) if t<e.w("phy3") else None
    else: txt(c,t,"TOUCH: FAST",330,84,e.w("phy4")+.1,hi=1); txt(c,t,"ACHE: ~1 M/S",440,100,e.w("phy4:one"),hi=1,hc=LR); label(c,t,p,"SLOW PAIN",(p["L"][-2].p[0].a),800,1330,e.w("phy4:slow"),size=58,col=LR)
M["nervespeed"]=dict(shots=[(0,ns_a,1190),("phy1-0.05",ns_b,1560),("phy4-0.12",ns_c,1600),("pat2-0.15",ns_d,1190)],over=ns_o)
# ================================================================= bust: head, neck, shoulders (front = +z)
def bust(pitch=0.,roll=0.,yaw=0.,cl_=(.72,.22,.18),cr_=(.72,.22,.18),el=0.,er=0.,ext=(.72,.22,.18),ee=0.,jit=0.,arms=True,em=.10):
    """roll>0 tilts head to +x. returns groups, frame fn"""
    R=lambda u:Ry(yaw*u)@Rz(-roll*u)@Rx(pitch*u); P_=[v(0,0,-.012)]
    for i in range(8): P_.append(P_[-1]+R((i+.5)/8)@v(0,.0175,.0035))
    H=R(1.); hc=P_[-1]+H@v(0,.070,.022); hp=lambda x,y,z:hc+H@v(x,y,z); L=[]; c=SKIN
    L.append(G([ell(hc,(.082,.108,.100),c,H),ell(hp(0,-.062,.035),(.058,.052,.058),c,H),ell(hp(0,-.022,.105),(.013,.017,.017),c,H),ell(hp(.084,-.015,-.005),(.012,.028,.018),c,H),ell(hp(-.084,-.015,-.005),(.012,.028,.018),c,H),cap(P_[0]+v(0,-.02,.01),hp(0,-.05,.0),.058,.055,c),cap((0,-.035,0),(.17,-.075,-.005),.062,.055,c),cap((0,-.035,0),(-.17,-.075,-.005),.062,.055,c),box((0,-.20,.0),(.155,.13,.070),.065,c),cap((.19,-.085,0),(.215,-.40,.0),.052,.045,c),cap((-.19,-.085,0),(-.215,-.40,.0),.052,.045,c)],k=.045,ghost=1,em=em,gl=.3))
    L.append(bones([ell(hp(0,.012,-.008),(.068,.080,.084),BONE,H),box(hp(0,-.055,.040),(.034,.030,.034),.018,BONE,H),box(hp(0,-.082,.040),(.032,.012,.034),.010,BONE,H),ell(hp(.028,-.010,.078),(.018,.017,.025),BONE,H,sub=1),ell(hp(-.028,-.010,.078),(.018,.017,.025),BONE,H,sub=1)],k=.022,ks=.006,fr=60,amp=.0005))
    for i in range(8): L.append(vertebra(0,.52).tf(R((i+.5)/8),(P_[i]+P_[i+1])/2))
    for i in range(6): L.append(vertebra(0,.60).tf(I3,(0,-.020-.026*i,-.018-.004*i)))
    L.append(bones([cap((s*.012,-.045,.045),(s*.165,-.040,-.005),.0075,.008,BONE) for s in(-1,1)]+[ell((s*.115,-.115,-.062),(.045,.058,.008),BONE,Rz(s*.25)) for s in(-1,1)]+[ell((s*.19,-.075,0),(.024,.026,.024),BONE) for s in(-1,1)]+[cap((s*.19,-.09,0),(s*.214,-.38,0),.012,.012,BONE) for s in(-1,1)],k=.006,fr=60,amp=.0005))
    for s,cc,em_ in((1,cr_,er),(-1,cl_,el)):
        j=jit*math.sin(s*3+jit*900)*0; L.append(muscle([hp(s*.026,-.045,-.070),P_[4]+R(.5)@v(s*.040,0,-.040),v(s*.085,.002,-.040),v(s*.165,-.040,-.022)],.0215+.007*em_,cc,peak=.55,tend=.45,em=.45*em_)); L.append(muscle([hp(s*.050,-.040,-.050),P_[4]+R(.5)@v(s*.050,0,-.016),v(s*.062,-.030,-.030)],.0125+.004*em_,cc,tend=.5,em=.4*em_))
    if ext is not None: L+= [muscle([hp(s*.016,-.040,-.078),P_[4]+R(.5)@v(s*.018,0,-.052),v(s*.020,-.045,-.058),v(s*.022,-.15,-.060)],.0125+.006*ee,ext,tend=.55,em=.5*ee) for s in(-1,1)]
    return L,hp
PHONE=lambda c,R:[G([box(c,(.036,.072,.005),.005,(.05,.05,.07),R)],gl=.9),G([box(np.asarray(c)+R@v(0,0,.0052),(.032,.066,.0012),.001,(.45,.80,1.),R)],em=1.3)]
def armph(t): return Rx(-.9)
def patphone(t,e,**k):
    r=(.10,.90,.36); return dict(point=0,**{**dict(hpitch=.42,lky=.05,lkx=0,hyaw=-.05,**Rh((.17,.86,.34)),**Lh((-.10,.86,.36))),**k})
def phL(x=-.40,z=.25,yaw=.18,dy=0.):
    c=v(x+math.cos(yaw)*.035+math.sin(yaw)*.41,.93+dy,z-math.sin(yaw)*.035+math.cos(yaw)*.41); R=Ry(yaw)@Rx(-.75); return [G([box(c,(.060,.11,.009),.009,(.04,.04,.06),R)],gl=.9),G([box(c-R@v(0,0,.010),(.052,.098,.0015),.001,(.45,.80,1.),R)],em=1.2)]
def tn_a(t,e): return duo(t,e,pat=patphone(t,e,smile=-.8,bang=-.45,brow=.7,hroll=.10*math.sin(t*9)*(t<1.5),yaw=.18,**({} )),phy=dict(brow=.5,smile=.7),cam=punch(t,3.2,4.3),L=phL())
def tn_b(t,e):
    k=.62*(.5+.5*math.sin((t-3.4)*2.2-1.2)); w=e.on(t,"phy2:muscles",.4); L,hp=bust(pitch=.10+k,ext=(.95-.2*(1-w),.10,.06),ee=.3+.9*w*k/.62,cr_=(.80,.16,.12),cl_=(.80,.16,.12)); L+=PHONE((0,-.07,.27),Rx(-.9)); L+= [G([cap((.03,-.17,.30),(.012,-.15,.32),.012,.010,SKIN)])] if 0 else []
    return studio(t,TF(L,Ry(-1.15+.15*math.sin(t*.7))),(.05,.14,.25),cx=0,cy=.0,cz=1.42,ax=-.10,ay=-.045,fov=2.5)
def pawn(x,z,c,s=1.,dn=0.): return [cap((x,.07*s,z),(x,.155*s,z),.042*s,.030*s,c),ell((x,.225*s-.01*dn,z+.018*dn),(.036*s,)*3,c)]
def tn_c(t,e):
    L=[]; a=e.w("phy3:over")-.3
    for r in range(12):
        p=[]
        for q in range(9):
            i=r*9+q; k=spring(t,a+.012*i,14,7); h=(i*7)%10; c=(.12,.62,.80) if h>2 else (.95,.62,.12); x,z=(q-4)*.135+(.06 if r%2 else 0),1.0-r*.19; hop=.012*abs(math.sin(t*3+i)); p+=[P(0,b.a+v(0,-.6*(1-k)+hop,0),b.b+v(0,-.6*(1-k)+hop,0),b.r0,b.r1,b.col) if b.ty==0 else ell(b.a+v(0,-.6*(1-k)+hop,0),b.b,b.col) for b in pawn(x,z,c,1.,dn=1. if i%2 else 0)]
        L+=[G(p[z:z+6],k=.012,gl=.5) for z in(0,6,12)]
    return studio(t,L,(.06,.10,.26),floorn=1,floory=0,cx=.35*math.sin(t*.35),cy=1.55-.15*ss(t,7,13),cz=2.75,ay=.02,az=-.15,fov=2.35)
def bed3(c=(0,0,0),k=1.): return TF([G([box((0,.10,0),(.36,.06,.19),.02,(.42,.26,.14))],gl=.3),G([box((0,.19,0),(.35,.05,.18),.035,(.92,.93,.97))],gl=.1),G([box((-.25,.255,0),(.075,.03,.13),.028,(.97,.97,1.))],gl=.1),G([box((.09,.23,0),(.265,.055,.19),.04,(.15,.30,.75))],gl=.1),G([box((-.375,.20,0),(.02,.17,.19),.015,(.42,.26,.14))],gl=.3),G([ell((-.24,.315,0),(.055,.05,.05),SKIN),ell((-.265,.33,0),(.045,.045,.05),(.20,.085,.032))],k=.004)],Ry(.5),c,k)
def dumb(c,R,k=1.): return TF([G([cap((-.16,0,0),(.16,0,0),.018,.018,(.8,.82,.86))],gl=1.),G([cyl((s*x,0,0),r,.022,.010,(.9,.15,.12),Rz(math.pi/2)) for s in(-1,1) for x,r in((.125,.085),(.172,.068))],gl=.6)],R,c,k)
def tn_d(t,e):
    a=spring(t,e.w("phy4:poor")-.05,12,6); b=spring(t,e.w("phy4:too")-.05,12,6); L=bed3((.0,.04-1.4*(1-a),0),1.05)+dumb((0,-.42-1.2*(1-b)+.03*math.sin(t*4),.05),Ry(.5)@Rz(.18*math.sin(t*3)),1.7); L+=[G([ell((.24,.44-1.4*(1-a),0),(.07,.07,.025),(1,.9,.5)),ell((.27,.46-1.4*(1-a),.0),(.06,.06,.05),(1,.9,.5),sub=1)],em=.9)]
    return studio(t,L,(.07,.17,.20),cy=.0,cz=2.2,ay=.0,fov=2.4)
def tn_e(t,e):
    s=e.on(t,"phy5",.3); return duo(t,e,pat=patphone(t,e,smile=1.2,brow=.9,hpitch=.38-.3*ss(t,17.4,17.9),lkx=.25*ss(t,17.4,17.9),hyaw=.22*ss(t,17.4,17.9)),phy=dict(smile=1.3,point=e.on(t,"phy5:bed-0.6",.2),**Lh(kf(t,(20.6,LD),(21,(-.34,.93,.38)),(24,(-.34,.93,.38))))),cam=dict(cz=4.35),L=phL())
def tn_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12: txt(c,t,"MUSCLES WORK HARDER",330,96,e.w("phy2:muscles"),hi=2,hc=(1,.6,.2))
    elif t<e.w("phy4")-.12:
        txt(c,t,"400+ ADULTS",300,120,e.w("phy3:over"),e.w("phy3:didn't"),hi=0); txt(c,t,"FOLLOWED FOR 1 YEAR",400,64,e.w("phy3:year")-.2,e.w("phy3:didn't")); txt(c,t,"NECK ANGLE ≠ NECK PAIN",520,72,e.w("phy3:predict"),col=LG) if 0 else txt(c,t,"NECK ANGLE: NOT A RISK FACTOR",520,64,e.w("phy3:predict"),hi=2,hc=LG); txt(c,t,"Correia et al. · 457 adults",1690,36,e.w("phy3:researchers"))
    else: txt(c,t,"WHAT DID MATTER",300,92,e.w("phy4")); txt(c,t,"POOR SLEEP",1000,80,e.w("phy4:poor"),hi=0,hc=LR); txt(c,t,"TOO LITTLE EXERCISE",1235,74,e.w("phy4:too"),hi=2,hc=LR)
M["textneck"]=dict(shots=[(0,tn_a),("phy2-0.12",tn_b,1580),("phy3-0.12",tn_c,1580),("phy4-0.12",tn_d,1610),("pat2-0.15",tn_e)],over=tn_o,stampy=370)
# ================================================================= chair stand
def chair(x,z,yaw): 
    W_=(.62,.40,.20); return TF([G([box((0,.365,0),(.20,.022,.19),.012,W_),box((0,.66,-.185),(.19,.10,.014),.012,W_)]+[cap((s*.17,0,q*.16),(s*.17,.36,q*.16),.016,.018,W_) for s in(-1,1) for q in(-1,1)]+[cap((s*.17,.36,-.18),(s*.17,.74,-.19),.016,.015,W_) for s in(-1,1)],tex=6,gl=.4,dir=(1,0,0))],Ry(yaw),(x,0,z))
XARM=dict(**Lh((.115,.955,.215)),**Rh((-.115,.925,.235)))
def sit(k): return dict(bob=-.185*(1-k),hz=-.20*(1-k),bend=.30*4*k*(1-k)+.0,hup=1,flz=.06*(1-k),frz=.06*(1-k))
def cs_rep(t,e):
    q=(t-e.w("gap1")-.14)/.277; 
    if q<-.6: return 0.
    if q>13.2: return max(0.,1-ss(t,e.w("gap1")+.14+13*.277+.15,e.w("gap1")+.14+13*.277+.5))
    return .5+.5*math.cos(2*math.pi*q)
def cs_a(t,e):
    k=cs_rep(t,e) if t>e.w("gap1")-.05 else .85*math.sin(math.pi*cl((t-.0)/.9))**2*(t<.9)+.9*math.sin(math.pi*cl((t-2.6)/1.0))**2; hot=ss(t,5,7.4); return duo(t,e,pat=dict(x=-.36,yaw=.32,lkx=.1,hyaw=-.05 if t<7.7 else .2,brow=.6,bang=-.3*hot,smile=.8-1.1*hot,open=max(e.talk(t,"pat"),.45*hot*(t<9.5)),**sit(k),**XARM),phy=dict(brow=.7,smile=1.2,**Lh((-.24,.86,.32)),point=0),cam=punch(t,3.3,4.5),L=chair(-.36-.32*.13,.25-.17,.32))
def cs_b(t,e): return studio(t,[],(.06,.16,.26),floorn=1,cx=0,cy=1.55,cz=5.3,ax=0,ay=1.50,fov=2.35,C1=dict(x=0,z=.35,yaw=.0,open=e.talk(t,"phy")*.9,smile=1.1,brow=.5,point=1,blink=blink(t,1),hpitch=.05*math.sin(t*9)*e.talk(t,"phy"),**Lh((-.34,1.10+.02*math.sin(t*5),.30)),**Rh((.31,.62,.07))))
def cs_c(t,e):
    k=.5-.5*math.cos((t-15.3)*2.6); A=v(0,.065,0); K=v(.06*(1-k)+.012,.47,0); H=v(-.36*(1-k),.52+.36*k,0) if 0 else None
    H=K+ (Rz(-(-math.pi/2)*(1-k)*.98)@v(0,.41,0)); K=np.asarray(K); th=.62*4*k*(1-k)*.8+.08; q0=H-v(0,.88,0); L,hm,pts,hand,hd=bodyside(th,0,t,(.80,.20,.16)); L=[g.tf(I3,q0) for g in L[5+1:]] if 0 else None
    S,hm,pts,hand,hd=bodyside(th,.0,t,(.80,.20,.16),H=H,K=K); g=.5+.5*math.sin(t*2.6); d=(K-H)/np.linalg.norm(K-H); n=v(-d[1],d[0],0); n=n if n[0]+n[1]>0 else -n
    S.append(muscle([H+n*.045+d*.02,H+d*.13+n*.066,H+d*.27+n*.060,K+n*.050-d*.02,K+v(.05,-.05,0)],.047,(.98,.10,.05),tend=.30,em=.15+.25*4*k*(1-k))); S.append(muscle([H-d*.02+v(-.05,.09,0),H+v(-.095,.0,0),H+d*.10-n*.05],.050,(.90,.14,.08),tend=.4,em=.1+.2*4*k*(1-k))); S+=chair(-.40,0,math.pi/2)
    return studio(t,S,(.06,.18,.17),floorn=1,cx=.2*math.sin(t*.5),cy=.9,cz=3.3,ax=-.12,ay=.78,fov=2.4)
def cs_d(t,e):
    o=e.on(t,"phy4",.2); return duo(t,e,pat=dict(x=-.36,yaw=.32,brow=1,bang=-.3,smile=.2,hyaw=.15,**sit(0.),**XARM),phy=dict(smile=1.4,point=1,**Lh(kf(t,(21.1,LD),(21.4,(-.34,.90,.38)),(25,(-.34,.90,.38))))),cam=dict(cz=4.4),L=chair(-.36-.32*.13,.25-.17,.32))
def cs_o(c,t,e,p):
    g=e.w("gap1")
    if g-.1<t<e.w("phy2")-.12:
        n=max(0,min(14,int((t-g-.14+.03)/.277)+1)); 
        if t<e.w("pat2")+.0: r=min(1,(t-g)/4.0); c.set_line_width(20); c.set_line_cap(1); c.arc(W/2,290,125,0,6.29); c.set_source_rgba(*INK,.85); c.fill(); c.arc(W/2,290,125,-1.571,-1.571+6.283*max(.001,r)); c.set_source_rgb(*YEL); c.stroke()
        else: txt(c,t,"14",380,0+190,e.w("pat2"),hi=0); return
        words(c,[str(n)],336,130,pop=1+.18*math.exp(-((t-g-.14)%.277)*18)); words(c,["30","SEC","·","FAST-FORWARD"],478,40)
    elif p["scene"]==4 and t<e.w("phy3")-.12:
        a=ss(t,e.w("phy2")-.1,e.w("phy2")+.2); X0,X1=90,990; c.set_source_rgba(.03,.07,.13,.88*a); c.rectangle(X0,215,X1-X0,560); c.fill(); words(c,["BELOW","AVERAGE","IF","UNDER"],300,60,hi=1,hc=LR,al=a); [words(c,[s],375,42,cx=x,col=cc,al=a) for s,x,cc in(("AGE",250,WH),("MEN",560,LB),("WOMEN",830,(1,.6,.7)))]
        for i,(q,m,w) in enumerate((("60–64","14","12"),("70–74","12","10"),("80–84","10","9"))):
            y=470+i*110; b=t>e.w("phy2")+.5+.25*i or i==0
            if not b: continue
            c.set_source_rgba(.15,.40,.75,.75 if i==0 else .28); c.rectangle(X0+20,y-72,X1-X0-40,98); c.fill(); words(c,[q],y,62,cx=250); words(c,[m],y,80,cx=560,col=LB,pop=1+.25*(i==0)*math.exp(-max(0,t-e.w("phy2:fourteen"))*4)*(t>e.w("phy2:fourteen"))); words(c,[w],y,80,cx=830,col=(1,.6,.7),pop=1+.25*(i==0)*math.exp(-max(0,t-e.w("phy2:twelve"))*4)*(t>e.w("phy2:twelve")))
        words(c,["CDC","STEADI","·","30-second","chair","stand"],755,30,al=a)
    elif p["scene"]==4: txt(c,t,"LEG STRENGTH",330,120,e.w("phy3:leg"),hi=1,hc=LG); txt(c,t,"HELPS PREVENT FALLS",440,76,e.w("phy3:help"))
M["chairstand"]=dict(shots=[(0,cs_a,1690),("phy2-0.12",cs_b,1500),("phy3-0.12",cs_c,1600),("pat3-0.15",cs_d,1690)],over=cs_o,hook_end="gap1-0.15")
# ================================================================= funny bone
def zap(c,t,r0=.07,r1=.15,n=9,col=(1,.9,.2),s=0):
    r=np.random.default_rng(int(t*14)*7+s); o=[]
    for i in range(n): d=r.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2]); m=c+d*(r0+r1)/2+r.normal(size=3)*.012; o+=[cap(c+d*r0,m,.0055,.004,col),cap(m,c+d*r1,.004,.001,col)]
    return G(o,em=1.7)
def fb_a(t,e):
    p=duo(t,e,pat=dict(yaw=.35,smile=-.9,brow=.9,bang=-.3,open=max(.7*(t<1.2),e.talk(t,"pat")),lkx=-.2 if t<1.6 else .2,hyaw=.1,lky=-.2,roll=.06*math.sin(t*13)*(t<2),**Rh((.13,1.02,.32)),**Lh((.12,.84,.34))),phy=dict(brow=.8,point=e.on(t,"phy1",.2),smile=1.1,**Lh(kf(t,(1.2,LD),(1.5,(-.34,.95,.38)),(2.6,(-.34,.95,.38))))),cam=punch(t,3.1,4.35)); q=v(-.40+math.cos(.35)*.36+.02,.80,.25-math.sin(.35)*.36+.10); p["L"]=[zap(q,t,.06,.17,8)] if t<1.4 else []; return p
def elbow(hit=0.,sq=0.,fing=0.,t=0.):
    """bent arm: shoulder up, elbow at 0, forearm along +x, hand; ulnar side down"""
    S_=v(-.02,.36,0); Q=v(.265,.02,0); d=(Q-0*Q); L=[]; Rh_=Rz(-math.pi/2+.075)@Ry(math.pi); J=handpose((.12,.12,.12,.12),opp=.1); hd=hand_skin(J,ghost=1,em=.12); hd.p=[q for q in hd.p][:-3]
    if fing>0: hd.p+=[paint(J[i][2]*.5+J[i][1]*.5,(.020,.055,.022),(1,.85,.1),.95,0) for i in(3,4)]
    h=TF([hd]+hand_bones(J)[:2],Rh_,Q); hb=lambda x:Rh_@x+Q
    arm=G([cap(S_,(-.012,.12,0),.056,.050,SKIN),cap((-.012,.12,0),(0,.01,0),.050,.040,SKIN),cap((0,.004,0),(.10,.008,0),.041,.043,SKIN),cap((.10,.008,0),Q,.043,.024,SKIN),ell((-.022,-.014,0),(.030,.026,.030),SKIN)],k=.02,ghost=1,em=.12,gl=.25)
    L+=[arm]+h; L.append(bones([cap(S_,(-.006,.05,0),.0135,.0125,BONE),ell((-.02,.375,0),(.028,.028,.028),BONE),cap((-.002,.016,-.028),(-.002,.016,.028),.015,.015,BONE),ell((-.008,.018,.034),(.014,.014,.011),BONE)],k=.02,fr=80,amp=.0005)); L.append(bones([cap((-.018,-.008,0),(.255,.006,.004),.012,.007,BONE),ell((-.024,-.004,0),(.015,.018,.014),BONE)],k=.012,fr=80,amp=.0005)); L.append(bones([cap((.030,.022,-.006),(.255,.032,-.004),.009,.011,BONE)],k=.01,fr=80,amp=.0005))
    y=-.0; N=[v(.0,.34,.030),v(-.012,.20,.034),v(-.024,.08,.040),v(-.028+.006*sq,.012+.003*sq,.040),v(.004,-.014,.036),v(.08,-.020,.026),v(.19,-.014,.018),hb(v(-.020,.0,-.012)),hb(v(-.024,.055,-.010))]
    B1=N[-3:]+[hb(J[3][0]+v(0,0,-.006)),hb(J[3][2]+v(0,0,-.005)),hb(J[3][3])]; B2=N[-3:]+[hb(J[4][0]+v(0,0,-.006)),hb(J[4][2]+v(0,0,-.005)),hb(J[4][3])]; L.append(nerve(N,.0062)); L.append(nerve(B1,.0038)); L.append(nerve(B2,.0038)); return L,N,B1,B2
CAMF=dict(cz=1.30,fov=2.2)
def fb_b(t,e):
    L,N,*_=elbow(t=t); L+=[pulse(N,(t*.5+i/3)%1,.0105) for i in range(3)]; g=e.on(t,"phy2:ulnar",.3); L.append(G([ell(v(-.028,.012,.040),(.030,.030,.022),(1,.85,.1))],ghost=1,em=.25*(1+math.sin(t*8))*e.on(t,"phy2:elbow",.2)))
    return studio(t,TF(L,Ry(.25*math.sin(t*.7))),(.05,.13,.27),cx=.03,cy=.12,ax=.15,ay=.09,**CAMF)
def fb_c(t,e):
    b=e.w("phy3:bump"); k=ss(t,b-.35,b)-.0*ss(t,b+.2,b+.8); sq=k; L,N,*_=elbow(sq=sq,t=t); sh=.006*math.exp(-max(0,t-b)*6)*math.sin(t*80)*(t>b); L=TF(L,I3,(sh,sh,0)); c=v(-.034,-.085-.10*(1-k),.03)
    L.append(G([box(c,(.10,.05,.07),.006,(.55,.34,.17),Rz(.12))],tex=6,gl=.4,dir=(1,0,0)))
    if t>b: L.append(zap(v(-.028,.0,.045),t,.03,.085,8)); L.append(G([ell(v(-.028,.008,.045),(.034,.030,.02),(1,.1,.05))],ghost=1,em=.6))
    return studio(t,L,(.15,.08,.14),cx=.02,cy=.10,ax=.07,ay=.045,cz=1.08-.18*ss(t,b-.4,b+.5),fov=2.2)
def fb_d(t,e):
    f=e.on(t,"phy4:ring",.3); L,N,B1,B2=elbow(fing=f*(.6+.4*math.sin(t*15)) if f>.3 else 0,t=t); s=t-e.w("phy4:zaps")
    if s>0: L+=[pulse(N[3:],(s*1.6+i/4)%1,.0125,em=1.9) for i in range(4)]+[pulse(b,(s*1.6+i/2)%1,.0090,em=1.9) for i in range(2) for b in(B1,B2)]
    if f>.2: L+=[zap(b[-1],t,.018,.045,5,s=j) for j,b in enumerate((B1,B2))]
    return studio(t,L,(.05,.13,.27),cx=.08,cy=.12,ax=.16+.09*f,ay=.10-.05*f,cz=1.28-.22*f,fov=2.2)
def fb_e(t,e):
    k=ss(t,e.w("phy5:upper")-.3,e.w("phy5:upper")+.2); L=[]
    if k>0: c=v(.16,.98-.5*(1-k),.62); L=TF([bones(longbone((0,-.16,0),(0,.16,0),.022,.024,.045)+[cap((-.035,-.17,0),(.035,-.17,0),.026,.026,BONE)],k=.03,fr=50,amp=.001)],Rz(.35+.08*math.sin(t*5)),c,1.15)
    return duo(t,e,pat=dict(bang=.3 if t<18 else 0,brow=.2,smile=-.5 if t<20.6 else 1.3,**Rh((.10,.86,.32)),**Lh((.12,.80,.34))),phy=dict(smile=1.6,**Lh(tuple(a+(b-a)*k for a,b in zip(LD,(-.26,.90,.40))))),cam=dict(cz=4.35),L=L)
def fb_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12: txt(c,t,"ULNAR NERVE",330,120,e.w("phy2:ulnar"),hi=0); label(c,t,p,"RIGHT UNDER THE SKIN",(-.03,.01,.045),470,1420,e.w("phy2:right"),size=58,maxw=640,col=YEL)
    elif t<e.w("phy4")-.12: txt(c,t,"NO PADDING HERE",330,104,e.w("phy3:padding"),hi=0,hc=LR); label(c,t,p,"NERVE",(-.028,.012,.045),800,560,e.w("phy3:nerve"),size=64,col=YEL)
    else: txt(c,t,"RING FINGER + PINKY",330,96,e.w("phy4:ring"),hi=0)
M["funnybone"]=dict(shots=[(0,fb_a),("phy2-0.12",fb_b,1580),("phy3-0.12",fb_c,1580),("phy4-0.12",fb_d,1580),("pat2-0.15",fb_e)],over=fb_o)
# ================================================================= stiff neck
def sn_a(t,e):
    tr=.05*math.sin(t*24)*(t<1.6); p=duo(t,e,pat=dict(yaw=.10,hyaw=-.30+tr,hroll=-.34,lkx=.30,smile=-.9,brow=.9,bang=-.2,open=max(.55*(t<1.4),e.talk(t,"pat")),**Rh((.13,1.10,.10)),**Lh((-.36,.80+.04*math.sin(t*12),.20))),phy=dict(brow=.6),cam=punch(t,3.1,4.3)); return p
TG=(1.,.05,.03); RL=(.72,.24,.20)
def lerpc(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def sn_b(t,e):
    k=e.on(t,"phy2:tighten",.5); g=.25+.75*k; L,_=bust(roll=.42*g,yaw=.10*g,cr_=lerpc(RL,TG,k),er=k*(.85+.15*math.sin(t*10)),ext=RL); return studio(t,TF(L,Ry(math.pi+.35*math.sin(t*.5))),(.05,.13,.24),cy=.02,cz=1.68,ay=-.03,fov=2.5)
def sn_c(t,e): L,_=bust(roll=.42,yaw=.10+.04*math.sin(t*3),cr_=TG,er=.8+.2*math.sin(t*6),ext=RL); return studio(t,TF(L,Ry(math.pi+.55+.25*math.sin(t*.6))),(.11,.09,.24),cy=.02,cz=1.68-.1*ss(t,8.6,13),ay=-.03,fov=2.5)
def sn_d(t,e):
    k=ss(t,e.w("phy4:settles")-.3,e.w("phy4:two")+.4); m=e.on(t,"phy4:keep",.6); h=e.on(t,"phy4:heat-0.3",.4); L,_=bust(roll=.42*(1-k),yaw=.10*(1-k)+.55*m*math.sin((t-e.w("phy4:keep"))*2.4),cr_=lerpc(TG,RL,k),er=1-k,ext=RL); B=TF(L,Ry(math.pi+.2*math.sin(t*.6)))
    if h>0: c=v(-.085,-.02-.0,.10+.25*(1-h)); B+=[G([box(c,(.085,.048,.016),.016,(1.,.42,.10),Rz(-.35)@Rx(.15))],em=.45+.15*math.sin(t*5),gl=.2)]
    return studio(t,B,(.05,.18,.19),cy=.02,cz=1.68,ay=-.03,fov=2.5)
def sn_e(t,e):
    ck=e.w("phy5:arm")-.1; c=v(.12,.90,.62); o=1-ss(t,ck,ck+.3); L=[G([tor(c+v(0,.03*i,0),.145,.030,(.95,.94,.90)) for i in range(4)],k=.02,gl=.1)] if t<ck+.25 and t>19.5 else []; wag=.05*math.sin(t*18)
    L=[g.tf(I3,(0,-.6*(1-o),0)) for g in L]; return duo(t,e,pat=dict(brow=.8,smile=.5,hroll=-.10,hyaw=.12,**Rh((.13,1.08,.10))),phy=dict(brow=.5,smile=.6,**(Lh((-.25,.86,.40)) if t<ck else Lh(kf(t,(ck,(-.25,.86,.40)),(ck+.4,(-.34,.93,.38)),(26,(-.34,.93,.38))))),point=0 if t<ck else 1),cam=dict(cz=4.35),L=L)
def sn_o(c,t,e,p):
    if p["scene"]!=4:
        if t>19.5:
            a=e.w("phy5"); 
            if a<t<e.w("phy5:arm")-.1: X,Y=proj(p,(.12,.93,.7)); mark(c,0,X+20,Y-10,62,pp=pop(t,a))
            for i,(s,r) in enumerate((("ARM PAIN","phy5:arm"),("NUMBNESS","phy5:numbness"),("FEVER","phy5:fever"))): txt(c,t,s,300+i*88,72,e.w(r),e.w("phy5:checked"),col=LR)
        return
    if t<e.w("phy3")-.12: txt(c,t,"MUSCLES TIGHTEN",330,104,e.w("phy2:tighten"),hi=1,hc=LR); label(c,t,p,"SORE SPOT",(.085*-1,.01,.03),240,1390,e.w("phy2:sore"),size=58,col=LR) if 0 else txt(c,t,"GUARDING A SORE SPOT",440,68,e.w("phy2:guard"))
    elif t<e.w("phy4")-.12: txt(c,t,"CAUSE: OFTEN UNCLEAR",330,92,e.w("phy3:cause"),hi=2); txt(c,t,"LOOKS WORSE THAN IT IS",440,72,e.w("phy3:looks"),col=LG)
    else: txt(c,t,"1–2 DAYS",330,130,e.w("phy4:day"),hi=0,hc=LG); txt(c,t,"sometimes a week",420,56,e.w("phy4:sometimes")); txt(c,t,"MOVE GENTLY",1690,0+66,e.w("phy4:moving"),e.w("phy4:heat")-.1,col=LG) if 0 else None
M["stiffneck"]=dict(shots=[(0,sn_a),("phy2-0.12",sn_b,1580),("phy3-0.12",sn_c,1580),("phy4-0.12",sn_d,1580),("pat2-0.15",sn_e)],over=sn_o)
