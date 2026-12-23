from film import *
M={}
def femurbone(L=.9,col=BONE,bend=0.,gap=0.,tilt=0.):
    """upright femur, length ~L, centre at 0; optional snap gap/tilt"""
    s=L/.9; f=lambda y:bend*(1-(y/.36)**2)
    lo=[cap((f(y0),y0,0),(f(y1),y1,0),.036+.012*abs(y0/.36)**3,.036+.012*abs(y1/.36)**3,col) for y0,y1 in zip(np.linspace(-.36,0,7)[:-1],np.linspace(-.36,0,7)[1:])]+[ell((-.045,-.40,.0),(.052,.052,.058),col),ell((.045,-.40,.0),(.052,.052,.058),col)]
    up=[cap((f(y0),y0,0),(f(y1),y1,0),.036+.010*abs(y0/.36)**3,.036+.010*abs(y1/.36)**3,col) for y0,y1 in zip(np.linspace(0,.36,7)[:-1],np.linspace(0,.36,7)[1:])]+[cap((0,.34,0),(-.10,.42,0),.040,.034,col),ell((-.125,.435,0),(.062,.062,.062),col),ell((.030,.385,-.005),(.044,.052,.044),col)]
    k=dict(k=.035,fr=24,amp=.0015)
    if gap<=0: return TF([bones(lo+up,**k)],I3,(0,0,0),s)
    jag=lambda sg:[box((x,sg*.012*(1 if i%2 else -1),0),(.012,.02,.08),.001,(.75,.45,.35),Rz(.6*(1 if i%2 else -1)),sub=1) for i,x in enumerate((-.03,-.01,.01,.03))]
    return TF(TF([bones(lo,**k)],Rz(-tilt),(0,-gap,0))+TF([bones(up,**k)],Rz(tilt),(0,gap,0)),I3,(0,0,0),s)
CON=(.56,.55,.53)
# ================================================================= femur vs concrete
def block(c,h=(.16,.16,.16),R=I3): return G([box(c,h,.012,CON,R)],tex=4,gl=.12,fr=26,amp=.010)
def fm_a(t,e): return duo(t,e,pat=dict(brow=.2,bang=.3,smile=.2,point=1,**Rh((.20,.80,.38)),**Lh((-.30,.80,.30))),phy=dict(smile=1.3,**Lh((-.22,.78,.36))),cam=punch(t,3.3,4.4),L=TF(femurbone(.78),Rz(.18+.05*math.sin(t*5))@Ry(.4),(.20,.80,.62))+[block((-.18,.16,.95),R=Ry(.5+.0*t))])
def press(x,y,top=1.35,col=(.55,.60,.66)): return [G([box((x,y+.035,0),(.24,.035,.24),.012,col)],gl=.9),G([cyl((x,(y+.07+top)/2,0),.055,(top-y-.07)/2,.01,(.75,.79,.84))],gl=1.),G([cyl((x,y+.085,0),.10,.018,.006,(.90,.62,.10))],gl=.8)]
def anvil(x): return G([box((x,-.03,0),(.26,.03,.26),.012,(.30,.34,.40))],gl=.8)
_r=np.random.default_rng(5); CH=[(_r.uniform(-.13,.13),_r.uniform(.05,.62),_r.uniform(-.13,.13),_r.uniform(.035,.075),_r.normal(size=3)*1.8,_r.normal(size=3)) for _ in range(26)]
def concrete(x,t,tb):
    if t<tb: return [G([cyl((x,.33,0),.15,.33,.012,CON)]+([box((x+.03*math.sin(i*2.),.12+.13*i,.12),(.004,.09,.08),.001,(.2,.2,.2),Rz(.5*(-1)**i),sub=1) for i in range(4)] if t>tb-.35 else []),tex=4,gl=.12,fr=26,amp=.010)]
    d=t-tb; o=[]
    for a,y,z,s,vl,sp in CH: yy=max(s*.7,y+abs(vl[1])*.25*d-3.2*d*d); q=min(d,math.sqrt(max(.05,y)/3.2)+.12); o.append(box((x+a+a*7*q*.55+vl[0]*.05,yy,z+z*5*q*.6+.03),(s,s*.75,s*.85),s*.18,CON,Rz(sp[0]*3*q)@Rx(sp[1]*3*q)))
    return [G(o[i::3],tex=4,gl=.1,fr=26,amp=.006) for i in range(3)]
def fm_b(t,e):
    tb=e.w("phy2:thirty"); y=.665+.45*(1-ss(t,2.4,3.6))-.012*ss(t,3.6,tb)-.40*(1-math.exp(-max(0,t-tb)*9)) ; sh=.012*math.exp(-abs(t-tb)*7)*math.sin(t*90)
    return studio(t,[anvil(0)]+concrete(0,t,tb)+press(0,y),(.20,.10,.07),floorn=1,floory=-.06,cx=.35-.25*ss(t,2.4,7),cy=.75+sh,cz=2.9-.3*ss(t,2.4,7),ay=.42+sh,fov=2.35)
def fm_c(t,e):
    a=spring(t,e.w("phy3")-.1,10,6); tb=e.w("phy2:thirty"); q=ss(t,e.w("phy3:up")-1.2,e.w("phy3:two")+.2); sh=.004*math.sin(t*70)*q; x=.30; L=[anvil(-.36),anvil(x)]+concrete(-.36,tb+4,tb)+TF(femurbone(.86,bend=.012*q),Ry(.5),(x+sh,.435,0))+press(x,.885+.5*(1-a),1.7)
    if q>0: L+=[arrow3((x+s*.33,1.22-.03*math.sin(t*9),.1),(x+s*.33,1.02-.03*math.sin(t*9),.1),.018,(1,.18,.12)) for s in(-1,1)]
    return studio(t,L,(.06,.18,.16),floorn=1,floory=-.06,cx=.15*math.sin(t*.6),cy=.78+sh,cz=4.0,ay=.60,fov=2.35)
def fm_d(t,e):
    b=e.io(t,"phy4:bends","phy4:repairs",.4); r=e.on(t,"phy4:repairs",.2); h=ss(t,e.w("phy4:repairs")+.25,e.w("phy4$")+.1); L=femurbone(.9,bend=.045*b*math.sin((t-e.w("phy4:bends"))*7)**2)
    if r>0: L[0].p.append(box((0,-.02,.03),(.07,.007*(1-h)+.0001,.05),.0005,(.4,.1,.05),Rz(.5),sub=1)) if h<.98 else None; L.append(G([ell((0,-.02,0),(.062,.05,.062),(.35,1.,.5))],ghost=1,em=.65*r*(1-ss(t,15.7,16.1))))
    return studio(t,TF(L,Rz(.25)@Ry(t*1.0),(-.02,.02+.02*math.sin(t*2),0)),(.05,.14,.26),cy=.08,cz=2.45,ay=.13,fov=2.5)
def fm_e(t,e):
    sn=e.w("phy5:snap"); k=t-sn; no=e.on(t,"phy5",.2); up=e.io(t,"pat2","phy5:hard",.35); w=.05*math.sin(t*20)*no*(1-e.on(t,"phy5:twist",.2)); tw=e.io(t,"phy5:twist","phy5:snap",.3)
    L=TF(femurbone(.62,gap=.0 if k<0 else .025+.05*min(1,k*4),tilt=0 if k<0 else .5*spring(t,sn,14,5)),Rz(1.57+.10*math.sin(t*40)*tw)@Ry(.4+1.2*tw),(.02,.86,.72))
    return duo(t,e,pat=dict(brow=.9 if t>sn else .4,bang=-.4 if t>sn else .1,smile=-.5 if t>sn else 1.2,**Lh(tuple(a+(b-a)*up for a,b in zip(LD,(-.44,1.14,.05)))),**Rh(tuple(a+(b-a)*up for a,b in zip(RD,(.40,1.10,.10))))),phy=dict(smile=.4,**Lh((-.20+w,.82,.42)),**Rh((.16+w,.84,.42))),cam=dict(cz=4.35),L=L)
def fm_o(c,t,e,p):
    if p["scene"]!=4: return
    tb=e.w("phy2:thirty")
    if t<e.w("phy3")-.12: txt(c,t,"CONCRETE",330,120,2.6); n=int(30*ss(t,3.6,tb)); words(c,["~"+str(n),"MPa"],460,100,hi=0,hc=LR if t>tb else YEL) if t>3.6 else None
    elif t<e.w("phy4")-.12:
        n=int(200*ss(t,e.w("phy3:up")-1.2,e.w("phy3:two")+.2)); words(c,["CONCRETE"],1385,48,cx=300); words(c,["~30","MPa"],1445,54,cx=300); words(c,["THIGH","BONE"],1385,48,cx=775); words(c,["UP","TO","~200","MPa"] if n>=200 else [str(n),"MPa"],330,130 if n<200 else 116,hi=2 if n>=200 else 0,hc=LG); txt(c,t,"crushing strength, hard outer bone",410,42,e.w("phy3:outer"))
    else:
        for i,(s,r) in enumerate((("LIGHTER","phy4:lighter"),("BENDS A LITTLE","phy4:bends"),("REPAIRS ITSELF","phy4:repairs"))):
            if t>e.w(r): mark(c,1,190,300+i*105,36,pp=pop(t,e.w(r))); words(c,s.split(),322+i*105,72,cx=580,pop=pop(t,e.w(r)))
M["femur"]=dict(shots=[(0,fm_a),("phy1$-0.75",fm_b,1580),("phy3-0.12",fm_c,1580),("phy4-0.12",fm_d,1580),("pat2-0.15",fm_e)],over=fm_o)
# ================================================================= ten percent
def headghost(col=SKIN,em=.10):
    """profile head facing +x around a brain of scale .8 (brain front +x)"""
    return G([ell((.0,.06,0),(.47,.43,.34),col),ell((.13,-.20,0),(.30,.30,.25),col),cap((.33,-.38,0),(.18,-.42,0),.10,.10,col),ell((.475,-.10,0),(.065,.055,.045),col),cap((.43,.03,0),(.485,-.09,0),.035,.04,col),ell((.43,-.235,0),(.045,.030,.07),col),ell((.42,-.30,0),(.042,.030,.065),col),cap((-.10,-.35,0),(-.16,-1.8,0),.19,.22,col)],k=.07,gl=.3,ss=.5,ghost=1,em=em)
SP=[(.30,.16,.17),(.20,.30,.14),(.02,.36,.12),(-.18,.30,.16),(-.34,.12,.14),(-.30,-.06,.18),(-.05,.10,.27),(.12,.02,.27),(.30,-.02,.18),(.02,-.13,.24),(-.18,.10,.25)]
HC=[(1,.35,.05),(1,.75,.05),(.2,.95,.4),(.1,.8,1.),(1,.2,.5)]
def scan(t,n,sl=0.):
    o=[]
    for i,(x,y,z) in enumerate(SP[:n]): q=.5+.5*math.sin(t*(3.2+.5*i)+i*2.1); r=.15+.07*q; o.append(paint((x*.92,y*.88+.02,z*.92),(r,r,r),HC[i%5],.75+.2*q,(.35+.75*q)*(1-.5*sl)))
    return o
def tp_a(t,e): return duo(t,e,pat=dict(point=1,smile=1.1,brow=.9,**Rh((.40,1.24+.01*math.sin(t*9),.16)),hroll=.06),phy=dict(brow=.9,smile=.5),cam=punch(t,3.2,4.4))
BRX=Ry(math.pi/2)
def tp_b(t,e):
    a=ss(t,e.w("phy2:activity")-.2,e.w("phy2:all")+.5); n=1 if t<e.w("phy2:activity")-.2 else 1+int(round(10*a)); s=e.on(t,"phy2:even",.6); B=TF(brain(amp=.016),BRX,(0,.03,0),.80); S_=scan(t,n,s); [g.p.extend(S_) for g in B[:3]]; L=B+[headghost()]
    if t<e.w("phy2:activity")+.4: y=.55-1.2*((t*.8)%1); L.append(G([box((0,y,0),(.62,.004,.45),.002,(.2,.9,1.))],em=2.))
    return studio(t,L,tuple(x+(y-x)*s for x,y in zip((.05,.12,.26),(.02,.03,.12))),cx=.5*math.sin(t*.7),cy=.05,cz=2.5,ay=-.10,fov=2.45)
def tube(x,f,c,h=.42,r=.095): return [G([cyl((x,-h+f*h,0),r*.86,max(.006,f*h),.006,c)],gl=.7,em=.25),G([cyl((x,0,0),r,h+.01,.03,(.7,.85,1.))],ghost=1,em=.10),G([cyl((x,-h-.03,0),r*1.25,.022,.01,(.25,.3,.38))],gl=.8)]
def tp_c(t,e):
    a=.02*ss(t,e.w("phy3:two")-.1,e.w("phy3:two")+.4); b=.20*ss(t,e.w("phy3:twenty")-.1,e.w("phy3:twenty")+.7); L=TF(brain(amp=.018),Ry(t*.9),(0,.70+.015*math.sin(t*3),0),.42)+tube(-.20,a,(.15,.7,1.))+tube(.20,b,(1.,.45,.05)); L=[g for g in L]
    return studio(t,L,(.10,.10,.27),cy=.18,cz=2.55,ay=.13,fov=2.45)
def tp_d(t,e):
    n=ss(t,e.w("phy4:nothing")-.1,e.w("phy4$")+.2)*9.99; L=[]
    for i in range(10):
        on=i==0 or i<=n and t>e.w("phy4:nothing")-.1; x,y=((i%5)-2)*.145,(.10 if i<5 else -.10); c=(1.,.62,.60) if on else (.16,.18,.24); b=TF([G([ell((.0,.0,0),(.40,.36,.46),c)],k=.1,tex=3,gl=.7,ss=.5,fr=11,amp=.03,em=.35 if on else 0)],Ry(t*.8+i),(x,y+.012*math.sin(t*3+i),0),.135*(1+.15*math.exp(-abs(t-(e.w("phy4:nothing")+i*.05))*8))); L+=b
    return studio(t,L,(.10,.10,.27),cy=0,cz=1.85,ay=.0,fov=2.45)
def tp_e(t,e): return duo(t,e,pat=dict(brow=1,smile=1.2,**Rh(kf(t,(17,RD),(17.4,(.30,1.30,.22)),(24,(.30,1.30,.22)))),**Lh(kf(t,(17,LD),(17.4,(-.40,1.26,.16)),(24,(-.40,1.26,.16))))),phy=dict(smile=1.3),cam=dict(cz=4.4))
def tp_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12: txt(c,t,"10% ?",350,140,2.7,e.w("phy2:activity"),hi=0); txt(c,t,"ACTIVITY ALL OVER",350,110,e.w("phy2:all"),e.w("phy2:even"),hi=2,hc=LG); txt(c,t,"EVEN ASLEEP",350,110,e.w("phy2:even"),hi=1,hc=LB)
    elif t<e.w("phy4")-.12:
        for x,s,l,r,cc in((-.20,"~2%","WEIGHT","phy3:two",LB),(.20,"~20%","ENERGY","phy3:twenty",(1,.6,.2))):
            if t>e.w(r): X,Y=proj(p,(x,-.02,.1)); words(c,[s],Y,92,cx=X,hi=0,hc=cc,pop=pop(t,e.w(r))); words(c,[l],Y+62,46,cx=X)
    else: txt(c,t,"90% OF NOTHING?",620,88,e.w("phy4:ninety"),e.w("phy4:nothing")+.1,hi=0,hc=LR); txt(c,t,"ALL OF IT",620,100,e.w("phy4:nothing")+.1,col=LG)
M["tenpercent"]=dict(shots=[(0,tp_a),("phy1$-0.95",tp_b,1580),("phy3-0.12",tp_c,1580),("phy4-0.12",tp_d,1500),("pat2-0.15",tp_e)],over=tp_o,stampy=380)
# ================================================================= toe touch
def bendpose(k,t,strain=0.):
    th=1.75*k; hz=-.13*k; y=.62-.42*k; sh=strain*.012*math.sin(t*38); return dict(bend=th,hz=hz,hup=.25*k,**Lh((-.13+sh,y,.12+.18*k)),**Rh((.13+sh,y,.12+.18*k)))
def tt_a(t,e):
    k=kf(t,(0,.42),(1.0,.62),(2.4,.62),(3.0,.80),(4.2,.76)); return duo(t,e,pat=dict(x=-.30,yaw=1.05,lkx=0,hyaw=-.55*k,brow=.6,bang=.25,smile=-.3 if t<2.5 else -.8,open=max(e.talk(t,"pat"),.15*(t>2.4)),**bendpose(k,t,1.*(t>2.3))),phy=dict(x=.55,lky=-.15,hpitch=.12,point=1,**Lh((-.34,.86,.38))),cam=punch(t,3.4,4.5))
def bodyside(th,mus=1.,t=0.,ham=(.95,.08,.05),H=None,K=None):
    """ghost person from the side, facing +x, bending th at the hips"""
    seat_=H is not None; H_=v(0,.88,0) if H is None else H; K=v(.012,.47,0) if K is None else K; A=v(0,.065,0); L=[sk(H_,K,A,(1,0,0),ghost=1,em=.12)]+legbones(H_,K,A,(1,0,0)); d=lambda a:v(math.sin(a),math.cos(a),0); pts=[H_+v(0,.02,0)]; a=th*.62
    for i in range(10): a=th*(.62+.50*i/9); pts.append(pts[-1]+d(a)*.052)
    sh=pts[8]; hd=pts[-1]+d(a+.0)*.13; n=lambda a:v(math.cos(a),-math.sin(a),0)
    L.append(G([cap(pts[0],pts[3],.115,.105,SKIN),cap(pts[3],pts[8],.105,.115,SKIN),cap(pts[8],hd,.055,.06,SKIN),ell(hd,(.105,.125,.095),SKIN,al(d(a))),ell(hd+n(a)*.105-d(a)*.015,(.025,.025,.02),SKIN)],k=.05,ghost=1,em=.12,gl=.3))
    hand=sh+v(.03,-.60,0); L.append(G([cap(sh,sh+v(.02,-.30,.0),.045,.038,SKIN),cap(sh+v(.02,-.30,0),hand,.038,.028,SKIN),cap(hand,hand+v(.01,-.10,0),.030,.016,SKIN)],k=.02,ghost=1,em=.14))
    for i in range(1,11): R=al(d(th*(.62+.50*(i-1)/9))); L.append(bones([cyl(pts[i-1]*.5+pts[i]*.5,.028,.019,.007,BONE,R)],k=0,fr=60,amp=.0005))
    R=np.array(al(d(th*.62))); L+=[bones([ell(H_+R@v(0,.05,0) if 0 else H_+d(th*.62)*.045,(.075,.085,.06),BONE,R),ell(H_-d(th*.62)*.05-n(th*.62)*.045,(.03,.035,.03),BONE,R)],k=.03,fr=40,amp=.001),bones([ell(hd,(.080,.098,.072),BONE,al(d(a))),ell(hd+n(a)*.045-d(a)*.07,(.045,.035,.045),BONE)],k=.03,fr=40,amp=.0006)]
    O=H_-d(th*.62)*.065-n(th*.62)*.06; hm=[O,v(-.095,.74,0)*.6+O*.4,v(-.070,.60,0),v(-.055,.48,0),v(-.038,.40,0)] if not seat_ else [O,H_*.5+K*.5+(lambda d_:v(d_[1],-d_[0],0)*(-1 if d_[1]*1-0>0 else 1))((K-H_)/np.linalg.norm(K-H_))*.055,K+v(-.045,.0,0),v(-.038,.40,0)]; L.append(muscle(hm,.046,ham,tend=.35,em=.25*mus)); return L,hm,pts,hand,hd
def tt_b(t,e):
    th=1.32+.02*math.sin(t*22)*e.on(t,"phy2:hitting",.3)+.06*math.sin(t*2); L,hm,pts,hand,hd=bodyside(th,1.+.6*math.sin(t*8),t); N=[hm[2]+v(.02,0,.03),hm[0]+v(.03,.03,.03)]+[q+v(0,0,.035) for q in pts[2::2]]+[hd]; s=e.on(t,"phy2:nervous",.4)
    if s>0: L.append(nerve(N,.007*s,n=3)); L+=[pulse(N,(t*1.1+i/4)%1,.017,(1,.25,.15),n=3) for i in range(4)]
    return studio(t,L,(.05,.15,.24),floorn=1,cx=.25+.2*math.sin(t*.4),cy=.75,cz=2.75,ax=.18,ay=.52,fov=2.5)
def tt_c(t,e):
    k=ss(t,e.w("phy3:weeks"),e.w("phy3:further")+.3); g=e.on(t,"phy3:tolerates",.6); c=tuple(a+(b-a)*(.45*k+.55*g) for a,b in zip((.95,.08,.05),(.45,.62,.30))); L,*_=bodyside(1.32+.62*k+.03*math.sin(t*3),(1-k)*1.,t,c); return studio(t,L,(.05,.18,.18),floorn=1,cx=.25-.2*math.sin(t*.4),cy=.75,cz=2.75,ax=.18,ay=.52,fov=2.5)
def tt_d(t,e):
    q=e.w("phy5")-.1
    if t<q: k=1.03+.0*t; return duo(t,e,pat=dict(x=-.25,yaw=1.05,hyaw=-.9,lkx=-.1,brow=1,smile=1.6,**bendpose(1.0,t)),phy=dict(x=.60,smile=1.5,brow=1,**Lh((-.40,1.18+.03*math.sin(t*16),.15)),**Rh((.42,1.22+.03*math.sin(t*16+1),.12))),cam=dict(cz=4.2,ay=.95))
    k=1-ss(t,q,q+.6); return duo(t,e,pat=dict(x=-.40,yaw=.2+.85*k,hyaw=-.9*k+.15,smile=1.5,brow=1,**bendpose(k,t)),phy=dict(point=1,smile=1.2,**Lh((-.30,.95+.02*math.sin(t*8),.42)),lkx=0,hyaw=0),cam=dict(cz=4.35))
def tt_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12: label(c,t,p,"HAMSTRINGS",(-.08,.62,.05),330,1010 if 0 else 470,e.w("phy2:hamstrings"),size=66,col=LR); txt(c,t,"NERVOUS SYSTEM: BRAKES ON",330,84,e.w("phy2:nervous"),hi=2,hc=LR)
    else: txt(c,t,"WEEK 1",330,120,e.w("phy3"),e.w("phy3:weeks")+.2,hi=1); txt(c,t,"A FEW WEEKS LATER",330,96,e.w("phy3:weeks")+.2,e.w("phy3:tolerates")); txt(c,t,"MORE STRETCH TOLERANCE",330,96,e.w("phy3:tolerates"),hi=2,hc=LG)
M["toetouch"]=dict(shots=[(0,tt_a,1650),("phy2-0.12",tt_b,1580),("phy3-0.12",tt_c,1580),("pat2-0.15",tt_d,1650)],over=tt_o,hook_end=4.0)
# ================================================================= fingers
def fg_a(t,e): w=lambda o:.03*math.sin(t*11+o); return duo(t,e,pat=dict(brow=.9,smile=1.,lky=-.15,**Lh((-.34,1.12+w(0),.24)),**Rh((.30,1.12+w(2),.26))),phy=dict(smile=1.1),cam=punch(t,3.2,4.35))
def wig(t,a=.35,b=.35,s=6.): return tuple(max(0.,b+a*math.sin(t*s+i*.9)) for i in range(4))
def flexors(J,act=(.5,)*4,z=.012,gl=.0,tend=1.):
    o=[]; X=(.012,.004,-.004,-.012)
    for i in range(4):
        q=act[i]; f=J[i+1]; o.append(muscle([v(X[i]*1.6,-.25,z*.6),v(X[i]*1.8,-.18+.006*q,z+.004),v(X[i]*1.1,-.095+.010*q,z+.002)],.0125+.0035*q,(.90-.10*(i%2),.08,.06),tend=.5,em=gl+.25*q))
        if tend>0: pts=[v(X[i]*1.1,-.10+.010*q,z+.002),v(X[i]*.7,-.03,z),v(X[i]*.9,.01,z),v(X[i]*2.2,.06,.010)]+[a+v(0,0,.0085) if j==0 else a+v(0,-.004,.0075*max(.2,1-act[i])) for j,a in enumerate(f)]; o.append(G(chain(pts[:4]+pts[4:],.0026,.0020,(1,.93,.72),n=3),k=.002,gl=.7,em=.25*tend))
    return o
PALM=lambda gl:[muscle([v(.012,.012,.012),v(.030,.034,.020),v(.040,.060,.026)],.0135,tend=.4,em=gl),muscle([v(-.014,.010,.010),v(-.028,.040,.014),v(-.034,.078,.010)],.0115,tend=.4,em=gl)]
def fg_b(t,e):
    J=handpose(wig(t),opp=.15+.1*math.sin(t*5)); return studio(t,TF([hand_skin(J,ghost=1,em=.12)]+hand_bones(J),Ry(.3*math.sin(t*.9))),(.05,.12,.27),cy=.06,cz=.86,ay=.055,fov=2.5)
def fg_c(t,e):
    J=handpose(wig(t),opp=.15); a=wig(t); f=e.on(t,"phy2:forearm",.4); pm=e.on(t,"phy2:palm",.4); L=[hand_skin(J,ghost=1,em=.12)]+hand_bones(J)
    if f>0: L+=flexors(J,a,gl=.25*f,tend=0)
    if pm>0: L+=PALM(.4*pm)
    return studio(t,TF(L,Ry(.3*math.sin(t*.8))),(.05,.12,.27),cy=.0,cz=1.0,ay=.03,fov=2.5)
def fg_d(t,e):
    a=wig(t,.5,.55,4.5); J=handpose(a,opp=.2); L=[hand_skin(J,ghost=1,em=.12)]+hand_bones(J)+flexors(J,a,gl=.15)+PALM(.1); return studio(t,TF(L,Ry(-.45+.35*math.sin(t*.8))),(.13,.09,.26),cy=.0,cz=1.0,ay=.03,fov=2.5)
def fg_e(t,e):
    a=wig(t,.55,.6,7.); J=handpose(a,opp=.35); g=.5+.5*math.sin(t*3); L=[hand_skin(J)]; L[0].p+=[cap((x*1.8,-.21,.022),(x*1.2,-.10,.018),.010+.0035*a[i],.007+.002*a[i],SKIN) for i,x in enumerate((.010,.003,-.004,-.011))]
    L[0].p.append(paint((0,-.15,.03),(.045,.09,.05),(1.,.45,.25),.35+.3*g,.12*g)); return studio(t,TF(L,Ry(.25*math.sin(t*.9))),(.05,.18,.22),cy=.0,cz=1.0,ay=.03,fov=2.5)
def fg_f(t,e):
    s=math.sin(t*6); l=(-.40,1.02+.14*s,.18); r=(.38,1.02-.14*s,.18); yw=.18; x0,z0=-.40,.25; W_=lambda q:v(x0+math.cos(yw)*q[0]+math.sin(yw)*q[2],q[1],z0-math.sin(yw)*q[0]+math.cos(yw)*q[2]); L=[G([cap(W_(q)+v(0,.02,0),v(W_(q)[0]*.95,3.4,.3),.0055,.0055,(.95,.95,.9))],gl=.3) for q in(l,r)]+[G([cap((x0,1.80,.27),(x0,3.4,.3),.0055,.0055,(.95,.95,.9))],gl=.3)]
    return duo(t,e,pat=dict(yaw=yw,roll=.05*s,bob=.02*abs(s),fly=.10*max(0,s),fry=.10*max(0,-s),smile=1.5,brow=1,**Lh(l),**Rh(r)),phy=dict(smile=1.5),cam=dict(cz=4.4),L=L)
def fg_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy2")-.12: txt(c,t,"0 MUSCLES HERE",330,110,e.w("phy1:none")-.3,hi=0,hc=LR)
    elif t<e.w("phy3")-.12: label(c,t,p,"FOREARM",(.0,-.17,.02),220,1180,e.w("phy2:forearm"),size=62,col=LR); label(c,t,p,"PALM",(.03,.035,.02),880,1080,e.w("phy2:palm"),size=54,col=LR); txt(c,t,"WHERE ARE THEY?",330,96,e.w("phy2")+.1)
    elif t<e.w("phy4")-.12: txt(c,t,"LONG TENDONS",330,110,e.w("phy3:long"),e.w("phy3:strings")); txt(c,t,"LIKE PUPPET STRINGS",330,100,e.w("phy3:strings"),hi=1)
M["fingers"]=dict(shots=[(0,fg_a),("phy1-0.05",fg_b,1580),("phy2-0.12",fg_c,1580),("phy3-0.12",fg_d,1580),("phy4-0.12",fg_e,1580),("pat2-0.15",fg_f)],over=fg_o,stampy=360)
# ================================================================= cramp
NIGHT=dict(night=1,gobo=0,lpx=-1.0,lpy=1.35,lpz=.4,noskel=0,expo=.95)
def lamp(): return [G([cyl((-1.55,1.05,-1.3),.11,.09,.03,(1.,.80,.45))],em=1.3)]
def cr_a(t,e):
    h=abs(math.sin(t*8)); return duo(t,e,pat=dict(yaw=.45,bob=.05*h,fly=.22+.02*math.sin(t*25),flz=-.10,flp=.7,smile=-.9,brow=.9,bang=.35,open=max(.6*(t<1.2),e.talk(t,"pat")),hpitch=-.15,**Lh((-.20,.42,.02)),**Rh((.40,1.0+.06*math.sin(t*15),.18)),roll=.10*math.sin(t*8)),phy=dict(brow=.9,point=e.on(t,"phy1",.2),**Lh((-.32,.86,.38))),cam=punch(t,3.2,4.35),L=lamp(),**NIGHT)
def cleg(t,q,cr,fire):
    """lying leg, foot dir by q (0 pointed, 1 toes up), cr = cramp strength"""
    H_=v(-.62,.03,0); K=v(0,.05,0); A=v(.50,0,0); an=.62+1.05*q; f=v(math.cos(an),math.sin(an),0); d=(A-K)/np.linalg.norm(A-K); u=v(math.sin(an),-math.cos(an),0); hl=A-f*.040+u*.028; j=.004*math.sin(t*55)*cr
    c=tuple(a+(b-a)*cr for a,b in zip((.72,.22,.18),(1.,.04,.02))); m=muscle([K+v(-.05,-.045,0),K+v(.07,-.066-.018*cr+j,0),K+v(.19,-.070-.020*cr+j,0),K+v(.30,-.062,0),hl],.046+.016*cr,c,peak=.36+.03*(1-cr),tend=.20,em=.35*cr)
    N=[H_+v(0,-.03,.03),v(-.30,-.0,.04),K+v(-.03,-.02,.05),K+v(.06,-.03,.055),K+v(.14,-.055,.05)]; L=[sk(H_,K,A,f,ghost=1,em=.11)]+legbones(H_,K,A,f)+[m,nerve(N,.0075)]
    L+=[pulse(N,(t*(2.4*fire+.5)+i/6)%1,.014,(1,.35,.15) if cr>.5 else (1,.95,.5)) for i in range(int(2+4*fire))]
    if cr>.1: L.append(G([ell(K+v(.16,-.07,0),(.17,.10,.10),(1,.12,.05))],ghost=1,em=.22*cr*(1+.4*math.sin(t*16))))
    return L
def cr_b(t,e): k=.35+.65*e.on(t,"phy2:locks",.25); return studio(t,TF(cleg(t,0,k,1.),Rz(-math.pi/2)),(.16,.05,.10),cx=.3*math.sin(t*.6),cy=-.05,cz=2.35-.25*ss(t,2.8,7),ax=.02,ay=-.27,fov=2.5)
def cr_c(t,e): q=ss(t,e.w("phy3")+.05,e.w("phy3:usually")+.2); r=ss(t,e.w("phy3:usually"),e.w("phy3:breaks")+.3); L=cleg(t,q,1-r,1-r); L.append(arrow3((.74,.16,.05),(.50,.30,.05),.014,(.2,1.,.45),em=.8)); return studio(t,TF(L,Rz(-math.pi/2)),(.05,.17,.19),cx=.3*math.sin(t*.6),cy=-.05,cz=2.15,ax=.04,ay=-.27,fov=2.5)
def cr_d(t,e):
    br=.012*math.sin(t*2.2); jk=e.on(t,"phy4:tired",.2)*.0; p=dict(T=t,scene=0,cx=.15-.25*ss(t,10,15.5),cy=1.55,cz=2.6-.3*ss(t,10,15.5),ax=-.95,ay=1.05,az=-1.0,fov=2.1,nodof=1,**NIGHT); p.update(lpx=-1.9,lpy=1.5,lpz=-.5,expo=1.05,nobench=1)
    p["C0"]=dict(x=-.32,y=.90,z=-1.22,yaw=math.pi/2,lean=-math.pi/2+.04,sc=.92,blink=1,open=.18+.14*math.sin(t*2.2),smile=.2,brow=.3,hroll=.12,hpitch=0,**Lh((-.2,.62,.18)),**Rh((.2,.66,.18)))
    p["L"]=[G([box((-1.0,.42,-1.22),(.98,.16,.46),.05,(.35,.22,.13))],gl=.3),G([box((-1.0,.66,-1.22),(.96,.11,.45),.07,(.90,.91,.95))],gl=.1,ss=.2),G([box((-1.68,.80,-1.22),(.22,.05,.30),.045,(.96,.96,.98))],gl=.1,ss=.2),G([box((-.62,.90+br,-1.22),(.62,.19,.44),.13,(.10,.22,.50))]+[ell((-.30,1.02,-1.14),(.18,.11,.14),(.10,.22,.50))],k=.06,gl=.1),G([box((-2.02,.70,-1.22),(.04,.55,.50),.03,(.35,.22,.13))],gl=.3)]
    return p
def cr_e(t,e): return duo(t,e,pat=dict(brow=.8),phy=dict(brow=.6,**Lh(kf(t,(17,LD),(18.2,LD),(18.6,(-.40,.92,.26)),(22,(-.40,.92,.26)))),**Rh(kf(t,(17,RD),(18.2,RD),(18.6,(.40,.92,.26)),(22,(.40,.92,.26))))),cam=dict(cz=4.4))
def cr_o(c,t,e,p):
    if t<e.w("phy2")-.12: return
    if t<e.w("phy3")-.12: label(c,t,p,"NERVE",(-.02,.16,.05),830,520,e.w("phy2:nerve"),size=66,col=YEL,maxw=400); txt(c,t,"MUSCLE LOCKED",330,110,e.w("phy2:locks"),hi=1,hc=LR)
    elif t<e.w("phy4")-.12: txt(c,t,"STRETCH: TOES UP",330,110,e.w("phy3"),hi=1); txt(c,t,"CRAMP BREAKS",450,84,e.w("phy3:breaks"),col=LG)
    elif p["scene"]==0 and t<e.w("pat2")-.15: txt(c,t,"3:00",350,190,e.w("phy4"),col=LB); txt(c,t,"WHY AT NIGHT? UNCLEAR",470,72,e.w("phy4:nobody"),hi=3); txt(c,t,"TIRED MUSCLES + AGE?",560,58,e.w("phy4:tired")); [words(c,["Z"],820-i*0-((t*60+i*60)%180),40+22*i,cx=250+i*55+((t*40+i*40)%120),al=.9) for i in range(3)] if 0 else None
M["cramp"]=dict(shots=[(0,cr_a,1620),("phy2-0.12",cr_b,1620),("phy3-0.12",cr_c,1620),("phy4-0.12",cr_d,1580),("pat2-0.15",cr_e)],over=cr_o)
