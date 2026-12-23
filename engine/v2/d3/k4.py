from film import *
from k2 import bodyside, headghost, tube, BRX
from k3 import zap, pawn, lerpc
M={}
# ================================================================= stapes
def st_a(t,e):
    z=ss(t,e.w("phy1:zoom")-.15,e.w("phy1$")+.25)**1.5; s=e.on(t,"phy1:in",.5); p=duo(t,e,pat=dict(yaw=.18-1.35*s,brow=.9,smile=.4,hyaw=.24*(1-s),lkx=.26*(1-s),**Rh(kf(t,(0,(.40,1.22,.14)),(2.2,(.40,1.22,.14)),(2.6,RD)))),phy=dict(point=e.on(t,"phy1",.2),**Lh(kf(t,(1.9,LD),(2.2,(-.33,1.10,.40)),(9,(-.33,1.10,.40))))),cam=punch(t,3.2,4.35))
    er=v(-.40,1.38,.56); p.update(cx=p["cx"]+(er[0]+.05-p["cx"])*z,cy=p["cy"]+(er[1]-p["cy"])*z,cz=p["cz"]+(.95-p["cz"])*z,ax=p["ax"]+(er[0]-p["ax"])*min(1,z*1.6),ay=p["ay"]+(er[1]-p["ay"])*min(1,z*1.6),zb=.18*z*(t>e.w("phy1:zoom")),nodof=z>.1); return p
def stapes3(k=1.):
    a=[v(-.085,-.10,0),v(-.082,-.02,0),v(-.055,.055,0),v(-.012,.098,0)]; b=[q*v(-1,1,1) for q in a]
    return G([ell((0,-.112,0),(.115,.018,.055),BONE),*chain(a,.0165,.013,BONE,n=3),*chain(b,.0165,.013,BONE,n=3),cap((0,.095,0),(0,.128,0),.022,.024,BONE)],k=.018*k,tex=2,gl=.4,ss=.3,fr=40,amp=.0008)
def st_b(t,e):
    r=e.on(t,"phy2:smaller-0.2",.5); m=e.on(t,"phy2:three",.4); a=spring(t,e.w("phy2")-.1,11,5); L=TF([stapes3()],Ry(.5*math.sin(t*1.1))@Rz(.05*math.sin(t*2)),(0,.09+.09*r,0),1.05*(.3+.7*a))
    if m>0: y=-.075+.09*r; L.append(G([cap((-.112*m,y,.02),(.112*m,y,.02),.0045,.0045,(.4,.85,1.)),cap((-.112*m,y-.018,.02),(-.112*m,y+.018,.02),.0045,.0045,(.4,.85,1.)),cap((.112*m,y-.018,.02),(.112*m,y+.018,.02),.0045,.0045,(.4,.85,1.))],em=.7))
    if r>0: L.append(G([ell((0,-.215-.4*(1-r),0),(.215,.066,.060),(.96,.94,.86),Rz(.08)@Rx(t*.7))],gl=.7,ss=.8,k=.0))
    return studio(t,L,(.06,.13,.27),cy=.06,cz=1.28,ay=.045,fov=2.5)
def cochlea(c,k=1.,col=(.58,.46,.88)):
    p=[]; pts=[]
    for i in range(46): u=i/45; a=2.6+u*2*math.pi*2.55; r=.125*(1-u)**.85+.012; pts.append(v(r*math.cos(a),r*math.sin(a),.075*u))
    return [G([cap(pts[i],pts[i+1],.030*(1-.55*i/45),.030*(1-.55*(i+1)/45),col) for i in range(45)],k=.004,gl=.7,ss=.4).tf(I3,c,k)],[np.asarray(c)+q*k for q in pts]
def st_c(t,e):
    vb=.006*math.sin(t*38); w=e.w("phy3"); kn=e.on(t,"phy4",.2); L=[]; X=-.12+vb
    can=[v(-.75,-.03,0),v(-.45,-.01,0),v(-.14,.0,0)]; L.append(G([cap((-.80,-.03,0),(-.45,-.01,0),.125,.10,SKIN),cap((-.45,-.01,0),(-.13,0,0),.10,.095,SKIN)],k=.03,ghost=1,em=.16))
    for i in range(4): x=-.72+((t*.75+i*.15)%.6); L.append(G([tor((x,-.02,0),.055,.0055,(.35,.85,1.),Rz(math.pi/2))],em=1.2))
    L.append(G([cyl((X,.0,0),.098,.0055,.003,(.98,.72,.66),Rz(math.pi/2+.18))],gl=.6,ss=.9))
    B=lambda p:bones(p,k=.014,fr=40,amp=.0006); L.append(B([cap((X+.012,-.045,.0),(X+.055,.09,.01),.010,.012,BONE),ell((X+.066,.125,.012),(.030,.034,.028),BONE),cap((X+.02,.03,0),(X+.045,.035,.03),.007,.004,BONE)])); L.append(B([ell((X+.120,.122,.008),(.030,.027,.024),BONE),cap((X+.130,.115,.005),(X+.185,.118,-.01),.013,.007,BONE),cap((X+.128,.105,.008),(X+.142,.005,.01),.012,.008,BONE),cap((X+.142,.005,.01),(X+.165,-.004,.008),.008,.008,BONE)]))
    s=stapes3(.8).tf(Rz(-math.pi/2)@Ry(.6),(X+.222+.004*math.sin(t*38+1),-.006,.006),.40); 
    if kn>0: s.a=(*s.a[:4],.5*kn*(.6+.4*math.sin(t*14)),0); s.p=[P(q.ty,q.a,q.b,q.r0,q.r1,lerpc(BONE,(1,.82,.2),kn),q.R,q.sub) for q in s.p]
    L.append(s); cc,cp=cochlea((.300,.0,-.02),.95); L+=cc
    if kn>0:
        for i in range(6): u=((t*.5+i/6)%1)*.9; q=cp[int(u*45)]; L.append(G([ell(q+v(0,0,.030*(1-.55*u)),(.012,)*3,(.4,1.,1.))],em=1.8))
    x0=kf(t,(w,-.42),(w+1.6,-.10),(e.w("phy4"),.02),(e.w("phy4")+.8,.155)); return studio(t,L,(.20,.075,.06),cx=x0+.22,cy=.12,cz=1.18-.02*kn,ax=x0,ay=.02,fov=2.35)
def st_d(t,e): return duo(t,e,pat=dict(brow=1,smile=1.,hroll=-.12,**Rh((.40,1.22+.01*math.sin(t*7),.16))),phy=dict(smile=1.5,brow=.9 if t>18 else .3,**Lh(kf(t,(18,LD),(18.3,(-.24,1.10,.36)),(22,(-.24,1.10,.36))))),cam=dict(cz=4.35-.25*ss(t,17.8,20.5)))
def st_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12: txt(c,t,"STAPES",330,140,e.w("phy2:stapes")); y=proj(p,(0,-.075+.09*e.on(t,"phy2:smaller-0.2",.5),.02))[1]; txt(c,t,"~3 MM",y+78,64,e.w("phy2:three"),col=LB); txt(c,t,"GRAIN OF RICE",1470,58,e.w("phy2:grain")) if 0 else label(c,t,p,"RICE",(.13,-.17,.05),900,1090,e.w("phy2:grain"),size=60)
    elif t<e.w("phy4")-.05: txt(c,t,"3 TINY BONES",330,120,e.w("phy3:three"),hi=0); label(c,t,p,"EARDRUM",(-.12,-.06,.05),300,1290,e.w("phy3:eardrum"),size=60)
    else: label(c,t,p,"STAPES",(.105,.02,.03),330,560,e.w("phy4")+.2,size=64,col=YEL); label(c,t,p,"INNER EAR",(.33,-.08,.02),700,1310,e.w("phy4:inner"),size=62,col=(.78,.70,1.))
M["stapes"]=dict(shots=[(0,st_a),("phy2-0.12",st_b,1590),("phy3-0.12",st_c,1560),("pat2-0.15",st_d)],over=st_o)
# ================================================================= lactic acid
def la_a(t,e):
    w=math.sin(t*5.5); g=.6+.3*math.sin(t*9); p=duo(t,e,pat=dict(yaw=.12,bob=-.05+.015*abs(w),roll=.09*w,smile=-.9,brow=.9,bang=-.2,bend=.22,hup=1,fly=.05*max(0,w),fry=.05*max(0,-w),flx=-.05,frx=.05,kout=.5,**Lh((-.17,.56,.20)),**Rh((.17,.56,.20))),phy=dict(brow=.7),cam=punch(t,3.2,4.4)); p["L"]=[G([ell((-.40+s*.10+.10*w*.4,.42,.36),(.085,.12,.08),(1,.10,.05))],ghost=1,em=.30*g) for s in(-1,1)] if t<2.4 or t>17.8 and t<19.3 else []; return p
def la_b(t,e):
    a=1-ss(t,e.w("phy2:mostly")-.3,e.w("phy2:hour")+.1)*.96; b=.02+.90*ss(t,e.w("phy3:peaks")-.3,e.w("phy3:three")+.2); q=.012*math.sin(t*8); L=tube(-.20,max(.03,a*.92+q*.3),(.10,.65,1.),h=.40,r=.115)+tube(.20,b,(1.,.10,.08),h=.40,r=.115)
    L=[g.tf(I3,(0,-.04,0)) for g in L]; hr=kf(t,(e.w("phy2"),0.),(e.w("phy2:hour"),1.),(e.w("phy3:one")-.2,1.),(e.w("phy3:three")+.2,26.)); R=Rz(-hr*2*math.pi/12); c=v(0,.66,0)
    L+=[G([cyl(c,.115,.022,.012,(.95,.95,.97),Rx(math.pi/2))],gl=.4),G([tor(c+v(0,0,.015),.115,.014,(.12,.16,.25),Rx(math.pi/2))],gl=.8),G([cap(c+v(0,0,.03),c+v(0,0,.03)+Rz(-hr*2*math.pi)@v(0,.085,0),.007,.005,(.9,.1,.1)),cap(c+v(0,0,.03),c+v(0,0,.03)+R@v(0,.055,0),.009,.007,(.08,.10,.18)),ell(c+v(0,0,.03),(.012,.012,.012),(.08,.10,.18))],gl=.5),G([ell(c+.090*v(math.sin(i*math.pi/6),math.cos(i*math.pi/6),0)+v(0,0,.022),(.006,.006,.003),(.1,.12,.2)) for i in range(12)])]
    return studio(t,L,(.09,.10,.26),cy=.12,cz=2.35,ay=.10,fov=2.4)
def la_c(t,e):
    r=ss(t,e.w("phy4:repair")-.2,e.w("phy4$")+.2); d=e.on(t,"phy4:tiny",.3); L=[]; rnd=np.random.default_rng(4); jit=.002*math.sin(t*30)*d*(1-r)
    for i in range(5):
        y=(i-2)*.105; z=-.03*(i%2); g=G([cap((-.8,y,z),(.8,y,z),.046,.046,(.86,.24,.20))],tex=5,gl=.6,ss=.5,dir=(1,0,0),fr=150,amp=.0016,ks=.012)
        for j in range(2):
            x=[(-.16,.20),(.05,.28),(-.24,.10),(-.05,.24),(-.18,.16)][i][j]+jit; o=d*(1-r)
            if o>.03: g.p.append(box((x,y+.022*(1 if j else -1),z+.040),(.010*o+.002,.030,.030),.002,(.35,.02,.02),Rz(.4*(1 if j else -1)),sub=1))
            g.p.append(paint((x,y,z+.03),(.060,.055,.05),lerpc((1.,.06,.02),(.25,1.,.45),r),.75*d*(1-.75*ss(t,17.0,17.6)),.8*d*(1-.7*ss(t,17,17.6))))
        L.append(g)
    if r>0:
        for i in range(12): x,y=rnd.uniform(-.3,.3),rnd.uniform(-.26,.26); a=t*2+i; L.append(G([ell((x+.03*math.cos(a),y+.03*math.sin(a),.085),(.014,)*3,(.5,1.,.65))],em=1.*r*(1-ss(t,17.2,17.6)))) if r>.05 else None
    return studio(t,L,(.10,.04,.08),cx=.15*math.sin(t*.6),cy=.03,cz=1.12-.12*ss(t,12.3,17),ay=0,fov=2.5)
def la_d(t,e): k=e.on(t,"phy5",.4); p=duo(t,e,pat=dict(brow=.9,bang=-.3*(1-k),smile=-.3+1.5*k,bob=-.04*(1-k),bend=.18*(1-k),hup=1,**Lh(kf(t,(17,(-.17,.58,.20)),(19.4,(-.17,.58,.20)),(21,(-.42,1.10,.08)),(25,(-.42,1.10,.08)))),**Rh(kf(t,(17,(.17,.58,.20)),(19.4,(.17,.58,.20)),(21,(.38,1.08,.12)),(25,(.38,1.08,.12))))),phy=dict(smile=1.3),cam=dict(cz=4.4)); return p
def la_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy4")-.12:
        for x,s,cc,r in((-.20,["LACTIC","ACID"],LB,"phy2:lactic"),(.20,["SORENESS"],LR,"phy3:soreness")):
            X,Y=proj(p,(x,.415,.0)); 
            if t>e.w(r): words(c,s,Y-12,46,cx=X,maxw=330,col=cc,pop=pop(t,e.w(r)))
        a,b=e.w("phy2:hour"),e.w("phy3:one"); txt(c,t,"1 HOUR",250,96,a,b,hi=0,hc=LB)
        if b<=t<e.w("phy3:doesn't"): n=min(3,1+int((t-b)/.33)); words(c,["DAY",str(n)],250,96,hi=1,hc=LR,pop=1+.2*math.exp(-((t-b)%.33)*14))
    else: txt(c,t,"TINY DAMAGE",330,120,e.w("phy4:tiny"),e.w("phy4:repair")-.1,hi=1,hc=LR); txt(c,t,"REPAIR",330,130,e.w("phy4:repair")-.1,col=LG)
M["lactic"]=dict(shots=[(0,la_a),("phy1$-0.75",la_b,1600),("phy4-0.12",la_c,1580),("pat2-0.15",la_d)],over=la_o,stampy=250)
# ================================================================= thumb
def thumbmodel(k,push=1.,col=SKIN):
    """forearm vertical, wrist flexed by k, thumb pressed to the forearm"""
    F=Rx(1.15*k); J=handpose((.10,.12,.14,.16),opp=.15); J=[[F@q for q in f] for f in J]; tg=[F@v(.030,.022,.008),v(.050,-.012,.058),v(.040,-.050,.061),v(.026,-.082,.046)]; T=[a+(b-a)*k for a,b in zip(J[0],tg)]
    p=[box(F@v(0,.052,0),(.042,.046,.0135),.013,col,F),ell(F@v(-.024,.045,.008),(.018,.036,.014),col,F),ell(F@v(.026,.034,.010),(.020,.032,.017),col,F),cap((0,0,0),F@v(0,.03,0),.0235,.026,col),cap((0,0,0),(0,-.05,0),.0235,.0245,col),cap((0,-.05,0),(0,-.17,0),.0245,.037,col),cap((0,-.17,0),(0,-.40,0),.037,.042,col)]
    for i,f in enumerate([T]+J[1:]):
        r=(.0130,.0095,.0098,.0094,.0083)[i]
        for a,b in zip(f,f[1:]): p.append(cap(a,b,r,r*.93,col))
    L=[G(p,k=.0075,gl=.22,ss=.7)]
    if push>0:
        c2=(.80,.52,.38); J2=handpose((.05,1.3,1.35,1.4),opp=.8,thumb=.4); h=hand_skin(J2,c2); tip=J2[1][3]; R=Ry(-.5)@Rx(-math.pi/2+.25)@Ry(math.pi); tgt=T[2]+v(.004,.012,.022)+v(.0,.02,.10)*(1-push); L.append(h.tf(R,tgt-R@tip))
    return L,T
def th_a(t,e): return duo(t,e,pat=dict(brow=.6,bang=.15,smile=.2,lky=-.2,hpitch=.1,**Rh((.10,.92,.34)),**Lh((-.06,.98+.02*math.sin(t*8),.32))),phy=dict(point=1,smile=1.1,**Lh((-.34,.95,.38))),cam=punch(t,3.2,4.3))
def th_b(t,e):
    k=ss(t,e.w("phy1:bend")-.1,e.w("phy1:forearm")+.4); k=k*(1-.05*abs(math.sin(t*5))*(t>3)); L,T=thumbmodel(k,ss(t,e.w("phy1:bend"),e.w("phy1:down")+.2)); g=e.on(t,"pat1",.3)
    if g>0: L[0].p.append(paint(T[3],(.022,.022,.022),(1,.80,.2),.6*g*(.6+.4*math.sin(t*8)),.35*g))
    return studio(t,TF(L,Ry(-.95+.18*math.sin(t*.7))),(.05,.16,.25),cy=.02,cz=.98,ax=.0,ay=-.03,fov=2.5)
def th_c(t,e):
    L=[]; a=e.w("phy3")-.1
    for r in range(6):
        p=[]
        for q in range(5):
            i=r*5+q; k=spring(t,a+.02*i,14,7); on=(i*7)%3==0 and t>e.w("phy3:one")-.1; hop=.05*abs(math.sin(t*6+i))*on; c=(1.,.70,.08) if on else (.22,.36,.62); o=v(0,-.7*(1-k)+hop,0); p+=[P(b.ty,b.a+o,(b.b+o if b.ty==0 else b.b),b.r0,b.r1,b.col) for b in pawn((q-2)*.20,.55-r*.24,c,1.35)]
        L.append(G(p,k=.012,gl=.5))
    return studio(t,L,(.12,.09,.27),floorn=1,cx=.3*math.sin(t*.4),cy=1.35,cz=2.75,ay=.08,az=-.05,fov=2.4)
def th_d(t,e):
    L=[]; R=("phy4:harmless","phy4:pain","phy4:dislocations"); C_=((.10,.85,.35),(1.,.62,.05),(.95,.10,.08))
    for i,(r,cc) in enumerate(zip(R,C_)): on=e.on(t,r,.2); y=.22-.20*i; L.append(G([ell((-.27,y,.03),(.062,.062,.05),tuple(x*(.18+.82*on) for x in cc))],em=.75*on,gl=.8)); L.append(G([box((.05,y,-.05),(.42,.085,.03),.028,(.10,.16,.30))],gl=.4))
    return studio(t,L,(.06,.12,.26),cx=.2*math.sin(t*.5),cy=.05,cz=2.35,ax=.045,ay=.0,fov=2.5)
def th_e(t,e): return duo(t,e,pat=dict(brow=.9,smile=1.4,lky=-.1,**Rh((.10,.92,.34)),**Lh((-.06,.98+.02*math.sin(t*8),.32))),phy=dict(smile=1.2,point=1,lkx=0,hyaw=0,**Lh(kf(t,(19.7,LD),(20,(-.34,.93,.38)),(25,(-.34,.93,.38))))),cam=dict(cz=4.35))
def th_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy2")-.0: txt(c,t,"GENTLY!",330,110,e.w("phy1:down"),col=YEL)
    elif t<e.w("phy3")-.12: txt(c,t,"BEIGHTON SCORE",330,110,e.w("phy2:beighton"),hi=0); txt(c,t,"1 OF 5 MOVES",440,72,e.w("phy2:beighton")+.4)
    elif t<e.w("phy4")-.12: txt(c,t,"ABOUT 1 IN 3",330,120,e.w("phy3:one"),hi=3); txt(c,t,"YOUNG ADULTS",440,72,e.w("phy3:young")); txt(c,t,"Antonio & Magalhaes, 2018 · ~390 young adults",1690,34,e.w("phy3:survey"))
    else:
        txt(c,t,"JUST BENDY OR A PROBLEM?",330,80,e.w("phy4")+.1)
        for i,(s,r) in enumerate((("JUST BENDY: OFTEN OK","phy4:harmless"),("LOTS OF PAIN: CHECK","phy4:pain"),("DISLOCATIONS: CHECK","phy4:dislocations"))):
            X,Y=proj(p,(.13,.22-.20*i,0)); txt(c,t,s,Y+18,56,e.w(r),cx=X,maxw=600)
M["thumb"]=dict(shots=[(0,th_a),(.95,th_b,1580),("phy3-0.12",th_c,1580),("phy4-0.12",th_d,1560),("pat2-0.15",th_e)],over=th_o,hook_end=.95)
# ================================================================= brain pain
def bp_a(t,e):
    g=.6+.4*math.sin(t*11); p=duo(t,e,pat=dict(smile=-.9,brow=.9,bang=.1,hroll=.10*math.sin(t*6),**Lh((-.33,1.36,.14)),**Rh((.33,1.36,.14)),lky=-.05),phy=dict(brow=.6),cam=punch(t,3.2,4.35)); p["L"]=[zap(v(-.40+s*.42,1.62+.03*math.sin(t*9),.25),t,.02,.14,5,(1,.75,.1),s=s+2) for s in(-1,1)] if t<2.1 else []; return p
def bp_b(t,e):
    s=e.on(t,"phy2:surgeons",.6); tch=.03*math.sin(t*4); L=TF(brain(amp=.018),Ry(.75+.15*math.sin(t*.7)),(0,0,0),.80)
    if s>0:
        tip=v(.13,.205+.30*(1-s)+tch*.5,.27); d=v(.45,.75,.35); d/=np.linalg.norm(d); L+=[G([cap(tip,tip+d*.16,.004,.012,(.85,.88,.92)),],gl=1.),G([cap(tip+d*.16,tip+d*.50,.022,.026,(.10,.65,.85))],gl=.6)]
    return studio(t,L,(.05,.13,.26),cy=.10,cz=2.2,ay=.02,fov=2.45)
def bp_c(t,e):
    m,b,u=[e.on(t,"phy3:"+x,.35) for x in("membranes","blood","muscles")]; pl=lambda k:k*(.55+.45*math.sin(t*9)); L=TF(brain(amp=.016),BRX,(0,.03,0),.80)
    if m>0: L.append(G([ell((0,.05,0),(.435,.352,.38),(1.,.40,.52)),ell((0,.05,0),(.414,.331,.359),(1.,.40,.52),sub=1),box((0,.05,.5),(1,1,.5),.001,(1.,.40,.52),sub=1),box((0,-.62,0),(1,.45,1),.001,(1,.4,.52),sub=1)],em=.35*pl(m)+.1,gl=.6,ks=.004))
    if b>0:
        sz=lambda x,y:v(x,y,.325*math.sqrt(max(.02,1-(x/.37)**2-((y-.06)/.26)**2))+.004)
        for q in([(-.02,-.17),(.03,-.08),(.01,.0),(.05,.09),(.02,.17),(.06,.25)],[(.01,.0),(-.07,.03),(-.12,.10),(-.20,.11),(-.26,.17)],[(-.07,.03),(-.14,-.03),(-.22,-.02),(-.29,.03)],[(.05,.09),(.13,.08),(.18,.14),(.25,.12)],[(.03,-.08),(.11,-.07),(.18,-.02),(.26,-.03)]):
            sp=spline([v(a,b_,0) for a,b_ in q],5); sp=[sz(z[0],z[1]) for z in sp]; n=len(sp)-1; L.append(G([cap(a,c,.0105*(1-.55*i/n),.0105*(1-.55*(i+1)/n),(.95,.05,.04)) for i,(a,c) in enumerate(zip(sp,sp[1:]))],em=.35*pl(b),gl=.8))
    L.append(headghost(em=.09))
    if u>0:
        c=(.88,.12,.10); L+=[muscle([v(-.30,-.02,.24),v(-.38,-.24,.15),v(-.36,-.50,.12),v(-.36,-.85,.10)],.060,c,tend=.6,em=.45*pl(u)),muscle([v(.10,.22,.345),v(.12,.02,.362),v(.15,-.22,.27)],.055,c,tend=.3,peak=.35,em=.45*pl(u))]
    return studio(t,L,(.14,.06,.10),cx=.35*math.sin(t*.6),cy=.05,cz=2.5,ay=-.08,fov=2.45)
PT=((.09,.50,.03),(-.09,.03,.10),(.17,1.42,.0),(-.03,1.08,.03),(-.22,1.12,.0))
def bp_d(t,e):
    B_=TF([G([ell((0,0,0),(.066,.060,.078),BRAIN)],tex=3,gl=.6,ss=.5,fr=100,amp=.004,em=.25)],I3,(0,1.645,-.005),1.); sk_=skeleton(); L=sk_[1:]+[G([box((0,1.525,.04),(.042,.035,.038),.018,BONE)],tex=2,gl=.3)]+B_; hd=v(0,1.60,0); 
    L.append(G([ell((0,1.62,.0),(.095,.115,.105),SKIN),cap((0,1.52,0),(0,1.42,0),.05,.06,SKIN),box((0,1.20,-.0),(.165,.24,.10),.09,SKIN),box((0,.93,0),(.145,.09,.095),.08,SKIN)]+[cap((s*.17,1.40,0),(s*.21,1.12,0),.05,.04,SKIN) for s in(-1,1)]+[cap((s*.21,1.12,0),(s*.24,.86,.02),.04,.03,SKIN) for s in(-1,1)]+[cap((s*.09,.90,0),(s*.09,.49,0),.085,.055,SKIN) for s in(-1,1)]+[cap((s*.09,.49,0),(s*.085,.07,0),.055,.035,SKIN) for s in(-1,1)],k=.05,ghost=1,em=.08))
    for i,q in enumerate(PT):
        q=v(*q); on=e.w("phy4:notices")+.12*i; k=spring(t,on,14,6)
        if t<on: continue
        r=.034*k*(1+.15*math.sin(t*9+i)); L.append(G([ell(q+v(0,0,.06),(r,r,r),(1,.10,.05))],em=1.3)); w=[q+v(0,0,.03),v(q[0]*.6,max(q[1],.95),.0) if q[1]<.95 else v(q[0]*.6,q[1]+.03,.02),v(0,max(1.10,q[1]+.02),.03),v(0,1.45,.03),hd]; L.append(nerve(w,.0055,n=3)); L.append(pulse(w,(t*.8+i*.2)%1,.017,(1,.5,.2),em=1.7,n=3))
    return studio(t,L,(.05,.12,.24),floorn=1,cx=.5*math.sin(t*.5),cy=1.1,cz=3.5,ay=.93,fov=2.35)
def bp_e(t,e): s=e.on(t,"phy5:sudden",.3); return duo(t,e,pat=dict(brow=.8,bang=-.4*s,smile=.3-.7*s),phy=dict(brow=.3,bang=.12*s,smile=.8-.9*s,point=s,**Lh(kf(t,(21,LD),(21.4,(-.34,.95,.38)),(26,(-.34,.95,.38))))),cam=dict(cz=4.4-.3*ss(t,20,24.5)))
def bp_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12: txt(c,t,"PAIN SENSORS: 0",330,110,e.w("phy2:no"),hi=2,hc=LG); txt(c,t,"SURGERY WHILE AWAKE",440,68,e.w("phy2:while"))
    elif t<e.w("phy4")-.12:
        for i,(s,r,cc) in enumerate((("MEMBRANES","phy3:membranes",(1,.55,.68)),("BLOOD VESSELS","phy3:blood",LR),("MUSCLES","phy3:muscles",(1,.60,.40)))): txt(c,t,s,270+i*92,76,e.w(r),col=cc)
    else: txt(c,t,"PAIN FROM EVERYWHERE",270,86,e.w("phy4:whole"),hi=2,hc=LR); txt(c,t,"...except itself",355,58,e.w("phy4:not"),col=YEL)
M["brainpain"]=dict(shots=[(0,bp_a),("phy1$-1.2",bp_b,1580),("phy3-0.12",bp_c,1580),("phy4-0.12",bp_d,1620),("pat2-0.15",bp_e)],over=bp_o)
# ================================================================= side stitch
def runner(t,x,sp,hurt=0.,hz=2.4,e=None,**k):
    ph=t*2*math.pi*hz*.5; A=.24*sp; f=lambda q:(.17*sp*max(0,-math.sin(q)),A*math.cos(q)); l,r=f(ph),f(ph+math.pi); a=math.cos(ph)*sp
    return dict(x=x,z=.0,yaw=1.15-.5*(1-sp),fly=l[0],flz=l[1],fry=r[0],frz=r[1],bob=.035*sp*abs(math.sin(ph))-.02*sp,lean=.10*sp,roll=-.10*hurt,bend=.30*hurt,hup=.8,hyaw=-.45*(.4+.6*sp),blink=blink(t,1),**Lh(tuple(u+(w-u)*hurt for u,w in zip((-.25,.82-.05*a,.12-.22*a),(-.17,.74,.17)))),**{**Rh((.25,.82+.05*a,.12+.22*a)),**k})
def SX(t,e): a=e.w("phy1")-.2; return -1.2+1.5*min(t,a)+.0
def ss_a(t,e):
    st=ss(t,1.1,1.7); X=1.5*min(t,1.3)+.22*(1-math.exp(-max(0,t-1.3)*4)); op=e.talk(t,"pat"); oy=e.talk(t,"phy"); h=ss(t,.0,.25); pat=runner(t,X,1-st,h,open=max(op,.45*(t<1.6)),smile=-.9,brow=.9,bang=.1,wide=.08); g=.6+.4*math.sin(t*12); q=v(X,0,0); ya=pat["yaw"]; s=v(X+math.cos(ya)*-.17+math.sin(ya)*.13,.80,-math.sin(ya)*-.17+math.cos(ya)*.13)
    ph=dict(x=X+1.10-.18*st,z=-.25,yaw=-.45,open=oy*.9,smile=1.,brow=.5+.3*oy,blink=blink(t,2),hyaw=-.1,point=e.on(t,"phy1",.2),**Lh(kf(t,(1.5,LD),(1.8,(-.36,.93,.36)),(4,(-.36,.93,.36)))),**Rh(RD))
    return dict(T=t,scene=5,C0=pat,C1=ph,L=[G([ell(s,(.10*g,.10*g,.08),(1,.10,.05))],ghost=1,em=.45)],cx=X+.40,cy=1.25,cz=3.6+.8*eo(t,0,.4),ax=X+.40,ay=1.02,fov=2.25,croll=.04*math.exp(-t*5)*math.sin(t*30))
def torso(t,bounce=0.,lin=0.,irr=0.,full=0.,br=0.):
    """front view, organs in a ghost torso. body right = viewer left (-x)"""
    b=bounce*.018*math.sin(t*9); b2=bounce*.012*math.sin(t*9-1.1); sk_=skeleton(); L=[g for g in sk_[1:6]]; L=[g.tf(I3,(0,-1.15,-.02)) for g in L]; o=lambda q:v(q[0],q[1]+b2,q[2]); L=[g for g in L]
    L.append(G([ell(o((s*.062,.185,.0)),(.050*(1+.12*br),.105*(1+.10*br),.055),(.93,.55,.56)) for s in(-1,1)],k=.01,gl=.5,ss=.5))
    L.append(G([ell(o((0,.045-.02*br,.0)),(.128,.040,.075),(.78,.22,.20)),ell(o((0,.020-.02*br,.0)),(.124,.036,.072),(.78,.22,.20),sub=1)],gl=.5,ks=.006))
    L.append(G([ell(o((-.055,.012-.02*br,.03)),(.078,.044,.052),(.52,.10,.08),Rz(.18)),ell(o((.020,.026-.02*br,.035)),(.050,.024,.036),(.52,.10,.08))],k=.03,gl=.8,ss=.3))
    k=1+.30*full; L.append(G([ell(o((.066,.0-.02*br,.035)),(.036*k,.050*k,.034*k),(.95,.55,.48),Rz(-.35)),cap(o((.052,-.035,.04)),o((.0,-.050,.045)),.020*k,.013,(.95,.55,.48))],k=.03,gl=.6,ss=.5))
    q=[]; 
    for i in range(5): y=-.085-.028*i; w=.066; q+=[v(-w if i%2 else w,y,.04+.012*(i%2)),v(w if i%2 else -w,y-.006,.05)]
    L.append(G(chain([o(z) for z in q],.0165,col=(.96,.66,.58),n=3),k=.004,gl=.6,ss=.5)); fr=[v(-.105,-.215,.035),v(-.112,-.10,.035),v(-.085,-.050,.045),v(.085,-.055,.045),v(.112,-.10,.035),v(.105,-.215,.035)]; L.append(G(chain([o(z) for z in fr],.0200,col=(.88,.50,.46),n=4),k=.006,gl=.6,ss=.5))
    if lin>0: R_=[v(.142*math.cos(a)*(1-.10*math.sin(a)**2),-.085+.165*math.sin(a),.02) for a in np.linspace(0,2*math.pi,25)]; L.append(G([cap(a,c,.0055,.0055,lerpc((.30,.85,1.),(1.,.15,.08),irr*(1 if a[0]<-.05 and a[1]>-.12 else .15))) for a,c in zip(R_,R_[1:])],em=(.6+.3*irr*math.sin(t*9))*lin))
    if irr>0: L.append(G([ell((-.135,.0,.07),(.055,.060,.035),(1,.10,.05))],ghost=1,em=.55*irr*(.7+.3*math.sin(t*9))))
    L.append(G([box((0,.12,0),(.150,.20,.095),.085,SKIN),box((0,-.11,0),(.140,.18,.088),.080,SKIN),cap((-.14,.255,0),(.14,.255,0),.058,.058,SKIN),cap((0,.27,0),(0,.42,0),.050,.046,SKIN)]+[cap((s*.185,.255,0),(s*.225,-.35,.0),.050,.038,SKIN) for s in(-1,1)]+[cap((s*.07,-.24,0),(s*.075,-.60,0),.080,.075,SKIN) for s in(-1,1)],k=.045,ghost=1,em=.08)); return TF(L,I3,(0,b,0))
def ss_b(t,e): l=e.on(t,"phy2:lining",.4); i=e.on(t,"phy2:irritated",.4); return studio(t,torso(t,bounce=.4+.6*e.on(t,"phy2:bounce",.3),lin=l,irr=i),(.05,.14,.25),cx=.25*math.sin(t*.5),cy=.03,cz=1.55-.12*l,ay=.03,fov=2.5)
def burger(c,k=1.,ry=0.):
    B=(.85,.52,.20); return TF([G([ell((0,.060,0),(.115,.070,.115),B),box((0,-.02,0),(.2,.062,.2),.001,B,sub=1)],gl=.5,ks=.01),G([cyl((0,.030,0),.120,.014,.012,(.30,.13,.07))],tex=2,gl=.3,fr=30,amp=.003),G([box((0,.047,0),(.105,.004,.105),.003,(1.,.75,.10),Ry(.6))],gl=.6),G([tor((0,.010,0),.105,.014,(.25,.65,.15))],tex=2,fr=60,amp=.008),G([cyl((0,-.018,0),.112,.020,.016,B)],gl=.5)]+[G([ell((.075*math.cos(i*2.4)*(.4+.12*i),.118-.018*(.4+.12*i)**2*2,.075*math.sin(i*2.4)*(.4+.12*i)),(.008,.004,.005),(.98,.92,.72)) for i in range(7)])],Ry(ry),c,k)
def soda(c,k=1.): return TF([G([cap((0,-.07,0),(0,.07,0),.052,.066,(.90,.10,.12)),box((0,.155,0),(.2,.07,.2),.001,(1,1,1),sub=1),box((0,-.15,0),(.2,.07,.2),.001,(1,1,1),sub=1)],gl=.7,ks=.006),G([cyl((0,.090,0),.072,.008,.005,(.95,.95,.97))],gl=.6),G([cap((.01,.09,0),(.035,.21,0),.008,.008,(.95,.95,.97))],gl=.5),G([tor((0,.0,0),.0595,.012,(.97,.97,.97))],gl=.6)],Rz(-.12),c,k)
def ss_c(t,e):
    a=spring(t,e.w("phy3:big")-.1,12,6); b=spring(t,e.w("phy3:sugary")-.1,12,6); f=ss(t,e.w("phy3:before"),e.w("phy3:makes")); L=[g.tf(I3,(0,.0,0)) for g in torso(t,bounce=.5,lin=1,irr=.35+.65*f,full=f)]; go=ss(t,e.w("phy3:right"),e.w("phy3:before")+.3); s=v(.066,.0,.10)
    for fn,k0,p0 in((burger,a,v(-.155,.33,.25)),(soda,b,v(.155,.33,.25))):
        if go<.98 and k0>.02: q=p0+(s-p0)*go+v(0,.10*math.sin(math.pi*go),0); L+=fn(q,(.62*k0)*(1-.85*go))
    return studio(t,L,(.17,.09,.06),cx=.12*math.sin(t*.6),cy=.05,cz=1.72,ay=.08,fov=2.5)
def ss_d(t,e):
    X=.55*(t-14)+2.; br=math.sin((t-e.w("phy4:breathe"))*2.6)*e.on(t,"phy4:breathe",.3); hp=1-ss(t,e.w("phy4:fades"),e.w("phy4$")); pat=runner(t,X,.42,.55*hp,1.5,open=.25+.2*max(0,br),smile=.0+1.2*(1-hp),brow=.7,bang=-.2*hp,wide=.05+.02*br); pat["bob"]+=.012*br; ya=pat["yaw"]; g=.6+.4*math.sin(t*8)
    q=v(X+math.cos(ya)*-.17+math.sin(ya)*.13,.80,math.sin(ya)*.17+math.cos(ya)*.13); L=[G([ell(q,(.09,.09,.07),(1,.10,.05))],ghost=1,em=.42*hp*g)] if hp>.05 else []; return dict(T=t,scene=5,C0=pat,L=L,cx=X+.05,cy=1.2,cz=3.9,ax=X+.05,ay=1.10,fov=2.25)
def ss_e(t,e):
    op,oy=e.talk(t,"pat"),e.talk(t,"phy"); d=duo(t,e,pat=dict(smile=.9,brow=.8),phy=dict(smile=1.2,point=1,**Lh(kf(t,(20,LD),(20.4,(-.34,.95,.38)),(25,(-.34,.95,.38)))))); L=burger(v(.02,.12,.95),1.5,t*.8)+soda(v(.30,.16,.90),1.2); d.update(scene=5,cx=.02,cy=1.3,cz=4.35,ax=.02,ay=1.10,fov=2.3,L=L); return d
def ss_o(c,t,e,p):
    if p["scene"]==4 and t<e.w("phy3")-.12: txt(c,t,"CAUSE: NOT SURE",330,104,e.w("phy2:cause")-.2,e.w("phy2:lining"),hi=2); txt(c,t,"BELLY LINING",330,110,e.w("phy2:lining"),col=LB); txt(c,t,"IRRITATED",440,84,e.w("phy2:irritated"),col=LR)
    elif p["scene"]==4: txt(c,t,"MORE LIKELY AFTER:",250,64,e.w("phy3")+.1); txt(c,t,"BIG MEAL",340,80,e.w("phy3:big"),cx=290,maxw=430,col=YEL); txt(c,t,"SUGARY DRINK",340,80,e.w("phy3:sugary"),cx=780,maxw=430,col=YEL)
    elif e.w("phy4")-.12<t<e.w("pat2")-.15:
        for i,(s,r) in enumerate((("SLOW DOWN","phy4"),("BREATHE DEEP","phy4:breathe"),("PRESS ON IT","phy4:press"))):
            if t>e.w(r): mark(c,1,215,262+i*100,36,pp=pop(t,e.w(r))); words(c,s.split(),285+i*100,74,cx=580,pop=pop(t,e.w(r)))
M["sidestitch"]=dict(shots=[(0,ss_a),("phy2-0.12",ss_b,1580),("phy3-0.12",ss_c,1580),("phy4-0.12",ss_d,1580),("pat2-0.15",ss_e,1180)],over=ss_o)
