"""shared helpers for Feb/March episodes"""
from film import *
from k1 import forearm
from k2 import femurbone, bodyside, headghost, tube, BRX, flexors, PALM
from k3 import bust, pawn, zap, lerpc, chair, bed3, dumb, XARM, sit, elbow, box3
from k4 import torso, cochlea, runner
Z2=-math.pi/2
def crowd(t,a,cols=9,rows=10,col=None,s=1.,dx=.135,dz=.19,z0=1.0,hop=.012):
    L=[]
    for r in range(rows):
        p=[]
        for q in range(cols):
            i=r*cols+q; k=spring(t,a+.010*i,14,7); c=col(i) if col else ((.12,.62,.80) if (i*7)%10>2 else (.95,.62,.12)); x,z=(q-(cols-1)/2)*dx+(dx*.45 if r%2 else 0),z0-r*dz; o=v(0,-.6*(1-k)+hop*abs(math.sin(t*3+i)),0)
            p+=[P(b.ty,b.a+o,(b.b+o if b.ty==0 else b.b),b.r0,b.r1,b.col) for b in pawn(x,z,c,s)]
        L+=[G(p[z_:z_+6],k=.012,gl=.5) for z_ in range(0,len(p),6)]
    return L
CROWD=lambda t:dict(floorn=1,floory=0,cx=.35*math.sin(t*.35),cy=1.5,cz=2.75,ay=.04,az=-.15,fov=2.35)
def clock3(c,hr,s=1.):
    c=v(*c); return [G([cyl(c,.115*s,.022*s,.012*s,(.95,.95,.97),Rx(math.pi/2))],gl=.4),G([tor(c+v(0,0,.015*s),.115*s,.014*s,(.12,.16,.25),Rx(math.pi/2))],gl=.8),G([cap(c+v(0,0,.03*s),c+v(0,0,.03*s)+Rz(-hr*2*math.pi)@v(0,.085*s,0),.007*s,.005*s,(.9,.1,.1)),cap(c+v(0,0,.03*s),c+v(0,0,.03*s)+Rz(-hr*2*math.pi/12)@v(0,.055*s,0),.009*s,.007*s,(.08,.10,.18)),ell(c+v(0,0,.03*s),(.012*s,)*3,(.08,.10,.18))],gl=.5),G([ell(c+.090*s*v(math.sin(i*math.pi/6),math.cos(i*math.pi/6),0)+v(0,0,.022*s),(.006*s,.006*s,.003*s),(.1,.12,.2)) for i in range(12)])]
def bar3(x,h,c,r=.10,y0=0.,em=0.): return G([cyl((x,y0+max(.004,h)/2,0),r,max(.004,h)/2,.012,c)],gl=.6,em=em)
def shoulder(el=0.,rot=0.,cap_=0.,capcol=(.55,.80,1.),tight=0.,upr=0.,hum=True,pain=0.,muscles=False):
    """front view right shoulder of the model (humerus to +x). el elevation rad, rot humerus rotation, upr scapula rotation"""
    S=Rz(upr); g=lambda x,y,z=0.:S@v(x-.0,y,z); L=[]
    sc=[ell(g(-.115,-.115,-.035),(.075,.125,.012),BONE,S@Rz(.12)),cap(g(-.055,-.02,-.02),g(-.110,-.235,-.035),.013,.010,BONE),cap(g(-.17,-.03,-.045),g(-.105,-.235,-.035),.009,.010,BONE),cap(g(-.17,-.005,-.055),g(-.02,.062,-.050),.012,.014,BONE),ell(g(.012,.066,-.018),(.040,.014,.036),BONE,S),cap(g(-.055,.0,.0),g(-.040,.030,.045),.013,.010,BONE),ell(g(-.047,-.005,-.005),(.016,.043,.033),BONE,S)]
    L.append(bones(sc,k=.018,fr=45,amp=.0007)); L.append(bones(chain([(-.36,.040,.055),(-.24,.066,.065),(-.12,.070,.02),tuple(g(-.015,.074,-.012))],.0125,.014,col=BONE,n=3),k=.004,fr=45,amp=.0005))
    L.append(G([ell(g(-.036,-.005,-.004),(.010,.038,.029),CART,S)],gl=.7,ss=.4))
    if hum:
        H=Rz(el)@Ry(rot); q=lambda x,y,z=0.:H@v(x,y,z)
        L.append(bones([ell((0,0,0),(.046,)*3,BONE),cap(q(.004,-.006),q(.030,-.045),.036,.030,BONE),ell(q(.046,-.018,.006),(.022,.034,.026),BONE,H),ell(q(.026,-.022,.040),(.013,.022,.012),BONE,H),cap(q(.030,-.05),q(.032,-.38),.0235,.019,BONE),ell(q(.030,-.43),(.040,.026,.022),BONE,H)],k=.022,fr=45,amp=.0007))
        L.append(G([ell((-.006,.004,0),(.0475,)*3,CART),box(H@v(.055,-.03,0),(.045,.09,.09),.002,CART,H,sub=1)],gl=.8,ss=.4))
        if cap_>0: r=.074-.014*tight; L.append(G([ell((.0,-.012+.006*tight,0),(r,r*1.05,r),lerpc(capcol,(1.,.16,.10),tight))],ghost=1,em=.22*cap_+.38*tight))
    return L
def foot26(col=BONE,arch=1.,hl=None,leg=1,skin=1):
    """right foot from the inside; toes +x, heel -x; ~.27 long; ground at y=-.040"""
    y=lambda q:q*arch; c=hl or col; T=[cap((-.098,-.013,0),(-.050,.004+y(.004),.002),.024,.018,c),ell((-.108,-.012,0),(.018,.024,.020),c),ell((-.032,.018+y(.018),0),(.027,.015,.018),c),ell((-.040,.030+y(.018),0),(.018,.013,.017),c),ell((-.006,.006+y(.018),.004),(.013,.017,.016),c)]; q_=[ell((-.018,-.012+y(.010),-.018),(.017,.013,.012),c),ell((.014,.002+y(.014),.014),(.0105,.014,.009),c),ell((.014,.003+y(.015),.001),(.0095,.013,.0065),c),ell((.013,-.002+y(.013),-.010),(.0095,.012,.0065),c)]; M=[];F=[]
    for i in range(5):
        z=.016-.0135*i; a=v(.028-.004*i,.0+y(.010-.004*i),z*.9); b=v(.084-.006*i,-.031,z*1.45); M+=[cap(a,b,.0082-.0015*(i>0),.0060,c),ell(a,(.0075,.0095,.0070),c),ell(b,(.0080,.0082,.0072),c)]; n=2 if i==0 else 3; q=b+v(.010,.0,0); l=(.021,.016) if n==2 else (.015-.001*i,.009,.007)
        for u in l: F.append(cap(q+v(.003,0,0),q+v(u-.002,-.001,0),.0062-.0012*(i>0),.0052-.0012*(i>0),c)); q=q+v(u+.004,-.002,0)
    L=[bones(T[:2],k=.012,fr=110,amp=.0003),bones(T[2:4],k=.010,fr=110,amp=.0003),bones(T[4:]+q_,k=.001,fr=110,amp=.0003),bones(M,k=.003,fr=110,amp=.0002),bones(F,k=.0008,fr=110,amp=.0002)]; o=y(.018)
    if leg: L.append(bones([cap((-.036,.056+o,.004),(-.040,.20+o,.004),.017,.013,col),ell((-.036,.056+o,.004),(.021,.012,.018),col),ell((-.034,.040+o,.020),(.010,.016,.006),col),cap((-.050,.045+o,-.018),(-.054,.20+o,-.014),.007,.006,col)],k=.012,fr=110,amp=.0003))
    if skin: L.append(G([cap((-.100,-.010,0),(-.045,.010+o*.6,0),.034,.034,SKIN),cap((-.045,.012+o*.6,0),(.078,-.016,-.004),.036,.026,SKIN),cap((.055,-.018,.012),(.128,-.026,.020),.022,.014,SKIN),cap((.050,-.018,-.020),(.108,-.028,-.034),.020,.012,SKIN)]+([cap((-.040,.03+o,0),(-.044,.24+o,0),.036,.036,SKIN)] if leg else []),k=.025,ghost=1,em=.10))
    return L
def bike(ph,col=(.90,.20,.10)):
    """side view along x; wheels r .27 centres (-.42,.27),( .42,.27)"""
    K_=(.05,.05,.06); A=Rx(math.pi/2); w=[]; sp=[]
    for x in(-.42,.42):
        w.append(tor((x,.27,0),.245,.024,K_,A)); sp+=[cap((x,.27,0),(x+.235*math.cos(ph+i*math.pi/4),.27+.235*math.sin(ph+i*math.pi/4),0),.004,.004,(.8,.82,.86)) for i in range(8)]
    bb=v(-.04,.27,0); st=v(-.14,.60,0); hd=v(.29,.62,0); fr=[cap(bb,st,.018,.018,col),cap(bb,hd-v(0,.10,0),.020,.020,col),cap(st-v(-.02,.05,0),hd,.018,.018,col),cap(bb,(-.42,.27,.03),.012,.012,col),cap(st-v(0,.06,0),(-.42,.27,.03),.010,.010,col),cap(hd-v(0,.12,0),(.42,.27,.035),.014,.012,col),cap(hd,hd+v(-.02,.12,0),.014,.014,(.7,.72,.76))]
    s=[box((-.16,.655,0),(.10,.018,.045),.017,K_),cap(st,(-.155,.65,0),.013,.013,(.7,.72,.76)),cap((.26,.75,-.18),(.26,.75,.18),.013,.013,K_),cap((.26,.75,.18),(.34,.74,.18),.013,.013,K_)]; cr=.095; pd=[bb+v(cr*math.cos(ph*.5+q),cr*math.sin(ph*.5+q),z) for q,z in((0,.09),(math.pi,-.09))]
    s+=[cap(bb+v(0,0,z*.4),p,.009,.009,(.7,.72,.76)) for p,z in zip(pd,(.09,-.09))]+[box(p+v(0,-.01,.03 if i==0 else -.03),(.04,.008,.03),.006,K_) for i,p in enumerate(pd)]
    return [G(w,gl=.3),G(sp,gl=.8),G(fr,k=.01,gl=.9),G(s,gl=.5)],pd
def racket(c,R=I3,k=1.): return TF([G([tor((0,.17,0),.105,.012,(.10,.45,.90),Rx(math.pi/2)),cap((0,.065,0),(0,-.16,0),.012,.017,(.10,.12,.16))],k=.02,gl=.7),G([cap((x,.17-math.sqrt(.0098-x*x),0),(x,.17+math.sqrt(.0098-x*x),0),.0022,.0022,(.95,.95,.9)) for x in np.linspace(-.075,.075,6)]+[cap((-math.sqrt(.0098-x*x),.17+x,0),(math.sqrt(.0098-x*x),.17+x,0),.0022,.0022,(.95,.95,.9)) for x in np.linspace(-.075,.075,6)])],R,c,k)
def screwdriver(c,R=I3,k=1.): return TF([G([cap((0,-.10,0),(0,0,0),.024,.022,(1.,.55,.05)),cap((0,.0,0),(0,.018,0),.017,.012,(1.,.55,.05))],k=.01,gl=.7),G([cap((0,.0,0),(0,.13,0),.0075,.0075,(.82,.84,.88)),box((0,.135,0),(.009,.010,.003),.001,(.82,.84,.88))],gl=1.)],R,c,k)
def bodyfront(col=SKIN,em=.08):
    return G([ell((0,1.62,.0),(.095,.115,.105),col),cap((0,1.52,0),(0,1.42,0),.05,.06,col),box((0,1.20,-.0),(.165,.24,.10),.09,col),box((0,.93,0),(.145,.09,.095),.08,col)]+[cap((s*.17,1.40,0),(s*.21,1.12,0),.05,.04,col) for s in(-1,1)]+[cap((s*.21,1.12,0),(s*.25,.80,.02),.04,.03,col) for s in(-1,1)]+[cap((s*.09,.90,0),(s*.09,.49,0),.085,.055,col) for s in(-1,1)]+[cap((s*.09,.49,0),(s*.085,.07,0),.055,.035,col) for s in(-1,1)]+[cap((s*.085,.05,0),(s*.085,.03,.11),.035,.028,col) for s in(-1,1)],k=.05,ghost=1,em=em)
def recol(g,c,em=0.):
    h=g.tf(); 
    for q in h.p: q.col=c
    a=list(h.a); a[4]=em; h.a=tuple(a); return h
def arrows(L): return G(sum([a.p for a in L],[]),em=L[0].a[4],gl=.5)
from film import font
def ticks(c,t,e,items,x=250,y0=300,dy=104,size=70,ok=1):
    for i,(s,r) in enumerate(items):
        if t>e.w(r): mark(c,ok if not isinstance(ok,(list,tuple)) else ok[i],x,y0+i*dy-22,36,pp=pop(t,e.w(r))); font(c,size); w_=min(760,c.text_extents(s).x_advance+20); words(c,s.split(),y0+i*dy,size,cx=x+62+w_/2,maxw=760,pop=1)
def endduo(t,e,pat={},phy={},pt="phy5",cam=None,**k):
    """closing two-shot, physio points at the viewer from ref pt"""
    a=e.on(t,pt,.3) if pt else 0; return duo(t,e,pat={**dict(brow=.8,smile=1.),**pat},phy={**dict(smile=1.2,point=1 if a>.3 else 0,**Lh(tuple(x+(y-x)*a for x,y in zip(LD,PT_)))),**phy},cam=cam or dict(cz=4.4),**k)
def flip(L): return TF(L,Ry(math.pi))
def hw(x,z,yaw,h,bob=0.): return v(x+math.cos(yaw)*h[0]+math.sin(yaw)*h[2],h[1]+bob,z-math.sin(yaw)*h[0]+math.cos(yaw)*h[2])
def S5(M,id,A,B,C,D,Z,over,y=(1500,1580,1580,1580,1500),extra=(),**k):
    s=[(0,A,y[0])]+[(r,f,q) for r,f,q in zip(("phy2-0.12","phy3-0.12","phy4-0.12","pat2-0.15"),(B,C,D,Z),y[1:]) if f]+list(extra); s=[s[0]]+s[1:]; M[id]=dict(shots=s,over=over,**k)
def patA(t,e,z0=3.2,z1=4.35,pat={},phy={},**k): return duo(t,e,pat={**dict(brow=.8),**pat},phy={**dict(brow=.6,smile=.9),**phy},cam=punch(t,z0,z1),**k)
def floorpose(k):
    """k 0 sitting on the floor cross-legged, 1 standing"""
    a=ss(k,0,.55); b=ss(k,.35,1.); return dict(bob=-.57*(1-a)-.0-.0*b-.22*math.sin(math.pi*ss(k,.3,1.))*.0-.30*a*(1-b)*0,hup=1,bend=.35*math.sin(math.pi*k),flz=.34*(1-b)+.0,frz=.30*(1-b),flx=.12*(1-b),frx=-.12*(1-b),kout=.75*(1-b)+.05,**Lh((-.30+.05*k,.50+.12*k+.14*math.sin(math.pi*k),.34*(1-k)+.07)),**Rh((.30-.05*k,.50+.12*k+.14*math.sin(math.pi*k),.34*(1-k)+.07)))
def kneecu(q=0.,cart=1.,fluid=0.,t=0.,irr=0.):
    """knee close-up from the side (front = +x). q flexion: femur turns; scale: condyle r .10"""
    F=Rz(-q); f=lambda x,y,z=0.:F@v(x,y,z); C_=lerpc(CART,(1.,.2,.1),irr); L=[]
    L.append(bones([cap(f(-.010,.60),f(-.005,.12),.052,.058,BONE),ell(f(-.008,.015),(.088,.088,.095),BONE,F),ell(f(.045,.055),(.050,.06,.08),BONE,F)],k=.05,fr=26,amp=.0012))
    if cart: L.append(G([ell(f(-.004,.002),(.103,.103,.100),C_,F),box(f(-.01,.17),(.2,.11,.2),.02,C_,F,sub=1)],gl=1.,ss=.5,ks=.012,em=.10))
    y=-.112; L.append(bones([box((-.010,y-.075,0),(.098,.040,.105),.030,BONE),cap((-.008,y-.11,0),(.0,y-.58,0),.062,.046,BONE),ell((.075,y-.115,0),(.030,.045,.035),BONE)],k=.05,fr=26,amp=.0012))
    if cart: L.append(G([box((-.010,y-.020,0),(.102,.018,.108),.016,C_)],gl=1.,ss=.5,em=.10))
    pk=v(.0,.0,0)+Rz(-q*.55)@v(.150,.055,0); L.append(bones([ell(pk,(.026,.060,.050),BONE,Rz(-q*.55))],fr=26,amp=.001))
    if fluid: 
        for i in range(9): a=-1.9+i*.42+.12*math.sin(t*2.5+i)-q*.35; L.append(G([ell((.113*math.cos(a)-.004,.111*math.sin(a),.085*math.sin(i*2.1)+.03),(.012,)*3,(.55,.92,1.))],em=.8*fluid,gl=1.))
    return L
def hwk(x,z,yaw,h,sc): return v(x+sc*(math.cos(yaw)*h[0]+math.sin(yaw)*h[2]),sc*h[1],z+sc*(-math.sin(yaw)*h[0]+math.cos(yaw)*h[2]))
def kid(t,x=.0,z=.72,sc=.62,**k): return {**dict(kid=1,x=x,z=z,sc=sc,yaw=.05,smile=1.2,brow=.6,wide=.08,blink=blink(t,.4),hroll=.05*math.sin(t*2.7),bob=.01*abs(math.sin(t*4))),**k}
def kidlift(t,x=.0,z=.72,sc=.62,yaw=.05,f=3.0,o=0.):
    k=.5-.5*math.cos(t*f+o); hl=(-.30-.02*k,.82+.42*k,.22-.08*k); hr=(.30+.02*k,.82+.42*k,.22-.08*k); return kid(t,x,z,sc,yaw=yaw,bob=.02*k,**Lh(hl),**Rh(hr)),dumb(hwk(x,z,yaw,hl,sc)+v(0,.0,.02),Ry(yaw),.50)+dumb(hwk(x,z,yaw,hr,sc)+v(0,.0,.02),Ry(yaw),.50)
def ten(t,e,ref,n,good,bad,base=(.55,.60,.70),bg=(.05,.15,.24)):
    """ten pawns, n of them take colour good, rest bad"""
    w=e.w(ref); L=[G(pawn((i%5-2)*.26,(.22 if i<5 else -.22),lerpc(base,good if i<n else bad,ss(t,w+.06*i,w+.06*i+.15)),1.7),k=.012,gl=.5).tf(I3,(0,-.045,0)) for i in range(10)]; return studio(t,L,bg,floorn=1,floory=0,cx=.3*math.sin(t*.5),cy=.95,cz=2.7,ay=.20,fov=2.4)
