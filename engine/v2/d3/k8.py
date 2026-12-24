from h import *
from k3 import car
from k2 import NIGHT,lamp
M={}
# ---------------------------------------------------------------- giraffe
def giraffe(t,neck=1.,mouth=0.,yaw=0.,pos=(0,0,0),k=1.,look=0.):
    Y=(.96,.70,.24); B=(.50,.24,.07); n0=v(.30,1.10,0); w=.05*math.sin(t*1.7); n1=n0+neck*v(.36+w,1.05,0); P_=[cap((-.30,1.02,0),(.24,1.08,0),.235,.225,Y),cap((.22,1.10,0),n0,.19,.14,Y),cap(n0,(n0+n1)/2,.135,.095,Y),cap((n0+n1)/2,n1,.095,.080,Y)]
    for x,z in((-.38,.12),(-.38,-.12),(.26,.12),(.26,-.12)): P_+=[cap((x,.90,z),(x+.01,.48,z),.075,.050,Y),cap((x+.01,.48,z),(x,.07,z),.048,.036,Y)]
    hd=[ell(n1+v(.03,.05,0),(.105,.095,.085),Y),cap(n1+v(.08,.03,0),n1+v(.27,-.05,0),.066,.056,Y),ell(n1+v(.28,-.055,0),(.062,.052,.062),(.86,.58,.36))]
    s=[paint(p,(r,r,r*1.3),B,.95,0) for p,r in(((-.42,1.12,.17),.085),((-.22,1.20,.17),.090),((-.02,1.10,.20),.085),((.18,1.20,.17),.085),((-.32,.92,.18),.070),((-.10,.90,.20),.070),((.12,.94,.20),.068),((-.38,.70,.16),.050),((.26,.74,.16),.050))]+[paint(n0+(n1-n0)*u+v(o,0,.08),(.052,.062,.09),B,.95,0) for u,o in((.10,.03),(.24,-.05),(.36,.04),(.50,-.03),(.63,.03),(.77,-.03),(.90,.02))]
    L=[G(P_+hd+s,k=.05,gl=.3,ss=.4,ks=.01),G([ell((x,.04,z),(.050,.045,.055),B) for x,z in((-.38,.12),(-.38,-.12),(.26,.12),(.26,-.12))]+[cap(n1+v(-.01,.12,q),n1+v(-.03,.215,q*1.1),.015,.013,Y) for q in(-.035,.035)]+[ell(n1+v(-.03,.225,q*1.1),(.024,.026,.024),B) for q in(-.035,.035)]+[cap((-.52,1.05,0),(-.60,.70,.02*math.sin(t*3)),.016,.010,Y),ell((-.605,.66,.02*math.sin(t*3)),(.030,.055,.03),B)],k=.004,gl=.3),G([ell(n1+v(-.05,.08,q),(.022,.030,.070),Y,Rx(-.4*np.sign(q))) for q in(-.115,.115)],gl=.3)]
    bl=1-.92*blink(t,1.7); L+=[G([ell(n1+v(.075,.075,q*.074),(.026,.030*bl,.018),(.98,.98,.98))],gl=.8) for q in(-1,1)]+[G([ell(n1+v(.088,.075,q*.086),(.015,.018*bl,.010),(.05,.03,.02))],gl=1.) for q in(-1,1)]+[G([ell(n1+v(.325,-.035,q*.03),(.010,.008,.010),(.35,.15,.08))]) for q in(-1,1)]
    return TF(L,Ry(yaw),pos,k)
def gi_a(t,e): k=eo(t,.0,.5); p=patA(t,e,pat=dict(x=-.46,z=.30,lky=.25*(t<e.w("phy1")),hpitch=-.14,brow=.9,lkx=.2),phy=dict(x=.50,point=e.on(t,"phy1",.2),smile=1.2,**Lh(seq(t,e,LD,("phy1",PT_)))),L=giraffe(t,1.,yaw=-.75,pos=(-.42,0,-1.35),k=1.02)); p.update(scene=5,cy=1.45,ay=1.28,cz=p["cz"]+.5,dof=3.); return p
def neckH(k,n=7): 
    L=[]; 
    for i in range(7): c=lerpc(BONE,(1.,.72,.08),1. if n>6-i else 0.); L.append(recol(vertebra(0,.62),c,.25 if n>6-i else 0).tf(I3,(0,i*.026-.078,0)))
    return L
def gvert(c,u,l,r,col,em=0.):
    R=al(u); L=[G([cap((0,-l*.40,0),(0,l*.40,0),r*.72,r*.62,col),ell((0,l*.42,0),(r*.95,r*.55,r*.95),col),ell((0,-l*.42,0),(r*1.05,r*.55,r*1.05),col),cap((-r*.8,l*.30,0),(-r*1.25,l*.46,0),r*.30,r*.22,col),cap((-r*.8,-l*.30,0),(-r*1.25,-l*.46,0),r*.30,r*.22,col),cap((-r*.7,-l*.25,0),(-r*.7,l*.25,0),r*.28,r*.28,col)],k=r*.35,tex=2,gl=.3,ss=.25,em=em,fr=30,amp=.001)]; return [g.tf(R,c) for g in L]
def gi_b(t,e):
    w1=e.w("phy2:seven"); w2=e.w("phy2:also"); n=int(max(0,min(7,(t-w1+.35)/.09))); m=int(max(0,min(7,(t-w2+.1)/.09))); L=[]; o=v(-.36,-.42,0); L+=TF(neckH(1,n),Ry(-.9),o+v(0,.0,0),1.15)
    L.append(G([ell(o+v(.03,.245,0),(.115,.135,.105),SKIN),ell(o+v(.14,.21,0),(.025,.02,.02),SKIN),cap(o+v(-.01,.12,0),o+v(-.02,-.14,0),.066,.075,SKIN),cap(o+v(-.02,-.17,-.0),o+v(-.02,-.34,0),.13,.15,SKIN)],k=.04,ghost=1,em=.10)); L+=TF([bones([ell((.02,.255,0),(.090,.10,.082),BONE),box((.055,.155,0),(.045,.03,.045),.02,BONE)],k=.03)],I3,o)
    a,b=v(.16,-.62,0),v(.40,.42,0); d=(b-a)/7; u=d/np.linalg.norm(d); l=np.linalg.norm(d)
    for i in range(7): c=(1.,.72,.08) if m>6-i else BONE; L+=gvert(a+d*(i+.5),u,l*.96,.046-.0028*i,c,.25 if m>6-i else 0)
    L.append(G([cap(a-d*.2,b+d*.1,.125,.088,(.96,.75,.35)),ell(b+v(.05,.07,0),(.11,.095,.085),(.96,.75,.35)),cap(b+v(.10,.05,0),b+v(.30,-.03,0),.07,.055,(.96,.75,.35))]+[cap(b+v(.01,.14,q),b+v(-.01,.23,q),.014,.018,(.96,.75,.35)) for q in(-.035,.035)],k=.04,ghost=1,em=.10)); L.append(bones([ell(b+v(.05,.07,0),(.08,.07,.06),BONE),cap(b+v(.09,.05,0),b+v(.27,-.02,0),.045,.028,BONE)],k=.03))
    return studio(t,L,(.05,.14,.26),cx=.18*math.sin(t*.6),cy=.0,cz=2.8,ay=-.05,fov=2.45)
def gi_c(t,e):
    k=ss(t,e.w("phy3:twenty-five")-.2,e.w("phy3:long")); L=gvert(v(0,.06,0),v(1,0,0),.62,.115,(.95,.86,.66)); L=TF(L,Rx(.5*math.sin(t*.9))); L+=[g.tf(I3,(0,-.0,0)) for g in vert_small()]
    L.append(G([box((-.31+.31*k,-.20,.05),(.31*k+.002,.030,.012),.004,(1.,.85,.10))],gl=.5)); L.append(G([box((-.31+.62*i/25,-.185 if i%5 else -.192,.064),(.0025,.014 if i%5 else .022,.002),.001,(.05,.05,.08)) for i in range(26) if i/25<=k+.001]))
    return studio(t,L,(.05,.17,.20),cx=.1*math.sin(t*.6),cy=.05,cz=1.75,ay=-.05,fov=2.45)
def vert_small(): return [vertebra(0,.85).tf(Rx(.5)@Ry(-.8),(.20,-.37,.05))]
def gi_d(t,e):
    w=e.on(t,"phy4:whale",.35); m=e.on(t,"phy4",.3); L=[]; GR_=(.62,.60,.62)
    if w<.99:
        o=v(-.02-1.6*w,-.02,0); L+=TF([G([ell((0,.0,0),(.20,.135,.13),GR_),ell((.20,.03,0),(.115,.090,.085),GR_),cap((.24,.02,0),(.335,.0,0),.045,.018,GR_)],k=.05,gl=.3,ss=.4),G([ell((.15,.125,q*.07),(.050,.055,.018),(.95,.62,.60),Ry(q*.3)) for q in(-1,1)],gl=.3),G([ell((.345,.0,0),(.018,.016,.018),(.95,.45,.45)),ell((.265,.055,.066),(.014,.017,.010),(.03,.03,.04)),ell((.265,.055,-.066),(.014,.017,.010),(.03,.03,.04))],gl=1.),G(chain([(-.18,-.02,0),(-.32,-.06,.02),(-.42,.02+.03*math.sin(t*5),.0),(-.52,.04,.02)],.014,.006,col=(.95,.62,.60),n=4),gl=.3),G([cap((x,-.10,z),(x+.03,-.145,z),.022,.018,(.95,.62,.60)) for x in(-.09,.11) for z in(-.07,.07)],gl=.3)],Ry(-.25),o,1.15*max(.02,m))
    if w>.01:
        o=v(1.8*(1-w),.02+.02*math.sin(t*2),0); BL=(.12,.30,.52); L+=TF([G([ell((.05,0,0),(.42,.17,.18),BL),cap((-.25,.01,0),(-.52,.06,0),.11,.035,BL),box((.10,-.14,0),(.42,.07,.2),.03,(.80,.86,.90),sub=2) if 0 else ell((.18,-.02,0),(.30,.155,.17),BL)],k=.06,gl=.7,ss=.3),G([ell((.16,-.075,0),(.31,.110,.150),(.82,.88,.92))],gl=.6),G([ell((-.57,.075+.03*math.sin(t*3),q*.09),(.055,.018,.10),BL,Ry(q*.5)) for q in(-1,1)]+[ell((.10,-.11,q*.20),(.05,.016,.12),BL,Rx(q*.5)) for q in(-1,1)],gl=.6),G([ell((.36,.0,q*.150),(.016,.018,.014),(.02,.02,.03)) for q in(-1,1)],gl=1.),G([ell((.16+.03*math.sin(i*2.1),.18+((t*.6+i*.17)%1)*.28,.02*math.cos(i)),(.020,)*3,(.7,.93,1.)) for i in range(6)],em=.4)],Ry(-.35),o,1.05)
    return studio(t,L,(.04,.16,.28),cx=.1*math.sin(t*.6),cy=.10,cz=1.75,ay=.03,fov=2.45)
def gi_z(t,e): p=endduo(t,e,pt="phy5",pat=dict(x=-.46,z=.30,brow=1.,smile=1.4,hpitch=-.1),phy=dict(x=.50,smile=1.4),L=giraffe(t,.55+.45*(1-ss(t,e.w("pat2"),e.w("pat2")+.6)),yaw=-.75,pos=(-.42,0,-1.35),k=1.12)); p.update(scene=5,cy=1.45,ay=1.28,cz=4.9,dof=3.); return p
def gi_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"YOU: 7",300,96,e.w("phy2:seven")+.1,x,cx=300,maxw=440); txt(c,t,"GIRAFFE: 7",300,96,e.w("phy2:also")+.2,x,cx=780,col=YEL,maxw=500)
    y=e.w("phy4")-.12; txt(c,t,"ONE BONE:",330,96,e.w("phy3:one"),y); txt(c,t,"UP TO 25 CM",440,116,e.w("phy3:twenty-five"),y,col=YEL); label(c,t,p,"YOURS",(.16,-.37,.09),260,1330,e.w("phy3:long"),y,66)
    w=e.w("phy4:whale")-.05; z=e.w("pat2")-.15; txt(c,t,"MOUSE: 7",350,120,e.w("phy4:mouse"),w,col=YEL); txt(c,t,"WHALE: 7",350,120,w,z,col=YEL)
S5(M,"giraffe",gi_a,gi_b,gi_c,gi_d,gi_z,gi_o,y=(1640,1580,1580,1580,1640))
# ---------------------------------------------------------------- musclefat
def mf_a(t,e):
    k=.5+.5*math.sin(t*5); a=e.on(t,"pat1:turn",.4); h=(-.36,.86+.28*k*(1-a)-.12*a,.20); hl=(.30,1.08,.10); return patA(t,e,pat=dict(bang=-.4*a+.2*(1-a),smile=.6-1.4*a,brow=.8,**Lh(h),**Rh(tuple(x+(y-x)*a for x,y in zip(hl,(.14,.90,.26))))),phy=dict(brow=.5),L=dumb(hw(-.40,.25,.18,h)+v(0,0,.03),Ry(.18),.75))
def mf_a2(t,e): B,_=bike(-t*3); c_=TF(car((.95,.16,.10)),Ry(-.35+.1*math.sin(t)),(.10,-.02,.10),.62) if not isinstance(car((.95,.16,.10)),tuple) else TF(car((.95,.16,.10))[0],Ry(-.35),(.1,0,.1),.62); q=eo(t,e.w("phy1")-.1,e.w("phy1:into")); return studio(t,TF(B,Ry(.25),(0,.52,-.25),.72)+TF(c_,I3,(1.6*(1-eo(t,e.w("phy1:into"),e.w("phy1:into")+.35)),0,.2)),(.05,.15,.26),floorn=1,floory=0,cx=.15*math.sin(t),cy=.95,cz=3.0,ay=.36,fov=2.4)
FATC=[(-.13,.11),(.02,.14),(.15,.07),(-.17,-.03),(-.03,.0),(.12,-.08),(-.10,-.16),(.05,-.18),(.19,.20),(-.02,.27),(-.18,.24),(.20,-.21)]
def fatb(k,t,c=(0,0,0),em=.0): return [G([ell((x*(.8+.2*k)*1.05,y*(.8+.2*k)*1.05,.03*math.sin(i*2.4)),((.058+.034*k)*(1+.03*math.sin(t*3+i)),)*3,(1.,.80,.28)) for i,(x,y) in enumerate(FATC)],k=.004,gl=.9,ss=.8,em=em).tf(I3,c)]
def mfib(k,t,c=(0,0,0),L_=.36): return [G([cap((x*k*1.05,-L_,z*k),(x*k*1.05,L_,z*k),.062*k,.062*k,(.90,.16,.12)) for x,z in((0,0),(.105,.02),(-.105,.02),(.055,.09),(-.055,.09),(.055,-.08),(-.055,-.08))],tex=5,gl=.6,ss=.5,dir=(0,1,0),fr=130,amp=.0016).tf(Rz(.10*math.sin(t*1.5)),c)]
def mf_b(t,e): a=spring(t,e.w("phy2:muscle")-.1,12,6); b=spring(t,e.w("phy2:fat")-.1,12,6); return studio(t,mfib(1.,t,(-.27,.05+1.2*(1-a),0))+fatb(.75,t,(.27,.05-1.4*(1-b),0)),(.05,.13,.27),cx=.2*math.sin(t*.7),cy=.08,cz=2.55,ay=.0,fov=2.45)
def mf_c(t,e): a=ss(t,e.w("phy3:shrink")-.2,e.w("phy3:shrink")+.9); b=ss(t,e.w("phy3:fat")-.2,e.w("phy3:grow")+.3); return studio(t,mfib(1-.42*a,t,(-.27,.05,0))+fatb(.15+1.0*b,t,(.27,.05,0)),(.05,.13,.27),cx=.2*math.sin(t*.7),cy=.08,cz=2.55,ay=.0,fov=2.45)
def mf_d(t,e):
    k=ss(t,e.w("phy4")-.05,e.w("phy4:time")+.4); f=.335; m=.300-.095*k; D=lambda r,h,c,**q:G([cyl((0,h,0),r,.030,.012,c)],**q); L=[D(.355,-.02,SKIN,gl=.3,ss=.6),D(.340,.0,(1.,.82,.32),gl=.6,ss=.6,tex=2,fr=30,amp=.006)]
    for i in range(3): a=i*2.1+.4; L.append(G([ell((m*.50*math.cos(a),.032,m*.50*math.sin(a)),(m*.50,.030,m*.44),(.86,.14,.10))],tex=2,fr=60,amp=.004,gl=.6,ss=.4))
    L.append(G([cyl((0,.045,0),.052,.034,.008,BONE)],gl=.4)); L.append(G([cyl((0,.052,0),.026,.034,.004,(.80,.25,.20))],gl=.4)); return studio(t,TF(L,Ry(t*.25)),(.05,.17,.19),cx=.05,cy=1.15,cz=1.15,ay=-.01,fov=2.45)
def mf_z(t,e): k=.5+.5*math.sin(t*6); q=e.on(t,"phy5",.4); h=(-.36,.74+.40*k*q,.20); return endduo(t,e,pat=dict(smile=.5+.9*q,bang=.1*q,**Lh(h)),pt="phy5:come",L=dumb(hw(-.40,.25,.18,h)+v(0,0,.03),Ry(.18),.75))
def mf_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"MUSCLE",500,88,e.w("phy2:muscle"),x,cx=280,col=LR,maxw=440); txt(c,t,"FAT",500,88,e.w("phy2:fat"),x,cx=800,col=YEL,maxw=440)
    if e.w("phy2:different")<=t<x: mark(c,False,540,930,70,pp=pop(t,e.w("phy2:different")))
    y=e.w("phy4")-.12; txt(c,t,"MUSCLE SHRINKS",330,96,e.w("phy3:shrink")-.2,y,col=LR); txt(c,t,"FAT GROWS",440,96,e.w("phy3:grow")-.2,y,col=YEL); z=e.w("pat2")-.15; txt(c,t,"NOT A SWAP!",330,110,e.w("phy4:looks")-.1,z,col=YEL); label(c,t,p,"MUSCLE",(-.09,.06,.06),240,560,e.w("phy4")+.1,z,62,LR); label(c,t,p,"FAT",(.31,.03,.06),900,1330,e.w("phy4")+.1,z,70,YEL)
S5(M,"musclefat",mf_a,mf_b,mf_c,mf_d,mf_z,mf_o,extra=(("phy1-0.12",mf_a2,1560),),stampy=360)
# ---------------------------------------------------------------- bigtoe
def footskin(big=0.,small=0.,ghost=0,em=0.,wig=0.,t=0.):
    """right foot seen from the front; toes +z; big toe at +x side. lifts in rad"""
    c=SKIN; p=[ell((0,.036,-.235),(.036,.036,.045),c),cap((0,.045,-.20),(.0,.050,-.05),.040,.046,c),cap((.020,.040,-.06),(.030,.030,.035),.034,.030,c),cap((-.020,.032,-.06),(-.034,.024,.020),.030,.024,c),cap((0,.09,-.165),(0,.36,-.19),.036,.042,c),ell((0,.095,-.15),(.042,.045,.055),c)]; T=[]
    X=((.036,.040,.0185,.034,.026),(.010,.040,.0125,.026,.018),(-.010,.034,.0118,.023,.016),(-.028,.025,.0112,.020,.014),(-.044,.012,.0105,.016,.012))
    for i,(x,z,r,l1,l2) in enumerate(X):
        a=(big if i==0 else small*(1-.06*i)); b=v(x,.020 if i else .023,z); d=v(x*.6,0,1); d/=np.linalg.norm(d); d=d*math.cos(a)+v(0,math.sin(a),0); m=b+d*l1; q=m+(d*math.cos(.25)+v(0,-math.sin(.12+.1*a),0))*l2; p+=[cap(b-v(0,0,.02),b,r*1.05,r*1.02,c),cap(b,m,r*1.02,r*.92,c),cap(m,q,r*.95,r*.92,c)]; T.append((b,m,q,r,d))
    L=[G(p,k=.010,gl=.25,ss=.7,ghost=ghost,em=em)]
    if not ghost: L.append(G([ell(q+v(0,r*.62,0)+d*r*.30,(r*.62,r*.30,r*.60),(.99,.80,.74),Rx(-(math.asin(max(-1,min(1,d[1])))) *.8)) for b,m,q,r,d in T],gl=.8))
    return L,T
FCAM=lambda t,z=.74,**k:{**dict(floorn=1,floory=0,cx=.10*math.sin(t*.7),cy=.26,cz=z,ax=0,ay=.055,az=-.03,fov=2.45),**k}
def bt_a(t,e):
    a=e.w("pat1"); 
    if t<a-.1: b=.75*(.5-.5*math.cos(min(t,99)*4.2)) if t<1.2 else .75*spring(t,1.25,10,5); s=.0
    else: s=.75*spring(t,a-.05,14,5); b=.75
    return studio(t,footskin(b,s)[0],(.05,.16,.28),**FCAM(t))
def bt_b(t,e):
    k=e.on(t,"phy2:own",.3); s=e.on(t,"phy2:other",.3); b=.5*k*(.6+.4*math.sin(t*6))*(1-s); m=.5*s*(.6+.4*math.sin(t*6)); L,T=footskin(b,m,1,.10); fb=[]; 
    for i,(p0,m0,q0,r,d) in enumerate(T): fb+=[cap((p0[0]*.55,.045,-.09),p0,.0062,.0070,BONE),cap(p0+d*.004,m0-d*.003,.0062,.0052,BONE),cap(m0+d*.002,q0,.0055,.0045,BONE)]
    L.append(bones(fb+[ell((0,.050,-.13),(.026,.024,.040),BONE),ell((0,.036,-.225),(.024,.024,.036),BONE),cap((0,.09,-.165),(0,.36,-.19),.015,.017,BONE)],k=.004,fr=140,amp=.0002)); up=lambda q,o=.012:q+v(0,o,0)
    L.append(muscle([v(.012,.36,-.150),v(.018,.22,-.128),v(.018,.115,-.110),v(.026,.075,-.055),up(T[0][0],.022),up(T[0][1],.015)],.0135,(1.,.12,.08),peak=.22,tend=.30,em=.15+.6*k*(1-.7*s)))
    for i in range(1,5): L.append(muscle([v(-.010-.004*i,.36,-.155),v(-.014,.22,-.135),v(-.010,.115,-.112),v(T[i][0][0]*.75,.066,-.050),up(T[i][0],.015),up(T[i][1],.010)],.0085,(.10,.55,1.),peak=.22,tend=.35,em=.15+.6*s))
    return studio(t,L,(.05,.13,.27),**FCAM(t,.86,cy=.34,ay=.12))
def bt_c(t,e):
    w=.12*math.sin(t*7)*e.on(t,"phy3:rarely",.2); L,_=footskin(.05+max(0,w)*.4,.05+max(0,-w)*.4); D=v(0,.9*(1-spring(t,e.w("phy3:shoes")-.25,9,6)),0); S=[cap((0,.045,-.235),(0,.055,-.05),.052,.062,(.95,.25,.08)),cap((.012,.040,-.05),(.012,.036,.062),.052,.046,(.95,.25,.08)),cap((-.020,.036,-.05),(-.020,.032,.045),.046,.040,(.95,.25,.08)),cap((0,.09,-.19),(0,.17,-.195),.058,.056,(.95,.25,.08))]
    L+=TF([G(S,k=.02,ghost=1,em=.28,gl=.8)],I3,D)+TF([G([cap((0,.004,-.235),(0,.004,.05),.058,.066,(.97,.97,.97)),box((0,-.05,-.1),(.2,.045,.3),.001,(1,1,1),sub=1),box((0,.066,-.1),(.2,.05,.3),.001,(1,1,1),sub=1)],gl=.4)],I3,D); return studio(t,L,(.12,.08,.22),**FCAM(t,.80,cy=.28,ay=.075))
def bt_d(t,e): s=.72*spring(t,e.w("phy4:down")-.1,11,5); b=.70*(1-ss(t,e.w("phy4:down")-.35,e.w("phy4:down"))); r=e.w("phy4:gets"); q=max(0,t-r)*3.6; s,b=(s,b) if t<r else (.72*(.5+.5*math.cos(q)),.72*(.5-.5*math.cos(q))); return studio(t,footskin(b,s)[0],(.05,.18,.19),**FCAM(t))
def smoke(t,c): return [G([ell(v(*c)+v(.05*math.sin(t*2+i*2.1),((t*.35+i/6)%1)*.42,0),(.035+.06*((t*.35+i/6)%1),)*3,(.75,.76,.80)) for i in range(6)],k=.03,ghost=1,em=.30)]
def bt_z(t,e): return endduo(t,e,pat=dict(brow=1.,bang=-.3 if t<e.w("phy5") else 0,smile=-.1 if t<e.w("phy5") else 1.1,**Rh((.33,1.30,.10)),**Lh((-.36,1.28,.10))),pt="phy5",L=smoke(t,(-.40,1.62,.18)) if t<e.w("phy5")+.6 else [])
def bt_o(c,t,e,p):
    x=e.w("phy3")-.12; m=e.w("phy2:other")-.25; txt(c,t,"BIG TOE MUSCLE",350,96,e.w("phy2:own"),m,col=LR); txt(c,t,"SMALL TOE MUSCLES",350,92,m,x,col=LB); txt(c,t,"RARELY USED APART",350,92,e.w("phy3:rarely"),e.w("phy4")-.12,col=YEL)
    z=e.w("pat2")-.15; g=e.w("phy4:gets"); txt(c,t,"BIG TOE DOWN",330,100,e.w("phy4:down")-.3,g); txt(c,t,"SMALL TOES UP",440,100,e.w("phy4:small"),g,col=YEL); txt(c,t,"PRACTICE!",350,120,g,z,col=LG)
S5(M,"bigtoe",bt_a,bt_b,bt_c,bt_d,bt_z,bt_o,y=(1500,1580,1580,1540,1500),hook_end="phy1:the")
# ---------------------------------------------------------------- reflex
def hammer(c,R=I3,k=1.): return TF([G([cap((0,-.17,0),(0,.10,0),.011,.009,(.85,.87,.90))],gl=1.),G([box((0,.115,0),(.055,.030,.022),.018,(.95,.32,.05))],k=.01,gl=.5),G([cap((0,-.17,0),(0,-.09,0),.016,.016,(.08,.10,.16))],gl=.3)],R,c,k)
def kick(t,ts): return max([0]+[math.exp(-max(0,t-a-.05)*3.2)*ss(t,a,a+.10) for a in ts if t>=a])
def seatpat(t,e,k,**q): return {**dict(x=-.36,yaw=.42,hyaw=-.05,**{**sit(0.),"flz":.02+.40*k,"fly":.02+.34*k,"flp":-.5*k},**XARM_),**q}
XARM_=dict(**Lh((-.30,.50,.12)),**Rh((.30,.50,.12)))
def rf_a(t,e):
    k=kick(t,(.12,1.3)); a=max(math.exp(-((t-.10)/.09)**2),math.exp(-((t-1.28)/.09)**2)); h=(-.40,.66+.10*(1-a),.42); return patA(t,e,pat=seatpat(t,e,k,brow=1.,bang=-.2,open=max(e.talk(t,"pat"),.5*k*(t<.6)),smile=-.3),phy=dict(z=.18,lky=-.25,hpitch=.15,bend=.10,hup=1,smile=1.2,**Lh(h)),L=chair(-.36-.42*.13,.25-.17,.42)+hammer(hw(.44,.18,-.22,h)+v(-.03,.06,.02),Rz(.9+.5*(1-a)),1.15))
def legsit(k,ghost=1,big=0): H_,K=v(-.42,.0,0),v(.0,.02,0); a=.02+.95*k; A=K+.41*v(math.sin(a),-math.cos(a),0); f=v(math.cos(a),math.sin(a)+.05,0); return H_,K,A,f,a
def rleg(t,k,st=0.,tap=0.):
    H_,K,A,f,a=legsit(k); L=[sk(H_,K,A,f,ghost=1,em=.10)]+legbones(H_,K,A,f); o=v(0,1,0); u=v(math.cos(a),math.sin(a),0); pk=K+v(.045*math.cos(a*.5)+.004,.030+.02*math.sin(a),0); tt=K+.075*v(math.sin(a),-math.cos(a),0)+u*.030
    L.append(muscle([H_+v(.02,.045,0),v(-.28,.080,0),v(-.14,.075,0),v(-.04,.062,0),pk],.040+.008*k,(1.,.12,.08),peak=.42,tend=.25,em=.15+.6*k)); L.append(G([cap(pk,(pk+tt)/2-u*.010*tap,.0125,.0120,TEN),cap((pk+tt)/2-u*.010*tap,tt,.0120,.0125,TEN)],gl=.7,em=.15+.8*tap)); return L,pk,tt
def rf_b(t,e):
    w=e.w("phy2:tap")-.02; a=math.exp(-((t-w)/.10)**2)+math.exp(-((t-w-1.6)/.10)**2); st=e.on(t,"phy2:stretches",.15)*(1-e.on(t,"phy2:second",.4)); L,pk,tt=rleg(t,0.,0,min(1,a)); m=(pk+tt)/2; th=.35-1.0*(1-a); R_=Rz(th); L+=hammer(m+v(.072+.13*(1-a),.0+.05*(1-a),0)-R_@v(0,.121,0),R_,1.05)
    if st>0: L+=[arrow3((-.10,.16,0),(.02,.15,0),.011,(1.,.85,.1),em=.8),arrow3((-.22,.16,0),(-.34,.15,0),.011,(1.,.85,.1),em=.8)] if st>.3 else []
    return studio(t,L,(.05,.13,.27),cx=-.06+.12*math.sin(t*.7),cy=.02,cz=1.62,ax=-.05,ay=-.06,fov=2.45)
SPN=[v(-.46,.02+.055*i,0)+v(-.02*math.sin(i*.45),0,0) for i in range(12)]
def rbody(t,k,br=0.):
    L,pk,tt=rleg(t,k); L.append(G([cap((-.45,.0,0),(-.45,.30,0),.115,.115,SKIN),cap((-.45,.30,0),(-.45,.55,0),.115,.125,SKIN),cap((-.45,.60,0),(-.44,.78,0),.055,.058,SKIN),ell((-.42,.90,0),(.125,.145,.110),SKIN),ell((-.30,.88,0),(.03,.03,.025),SKIN)],k=.05,ghost=1,em=.10)); L+=[bones([cyl(q+v(.012,0,0),.026,.020,.007,BONE)],k=0,fr=60,amp=.0004) for q in SPN]; L.append(G(chain([q+v(-.030,0,.0) for q in SPN]+[v(-.47,.72,0),v(-.45,.83,0)],.0085,.0085,col=(1.,.80,.15),n=2),em=.35,gl=.4)); L+=TF(brain(amp=.016),BRX,(-.42,.915,0),.185)
    if br>0: L[-1].p; L.append(G([ell((-.42,.92,0),(.12,.10,.095),(1.,.85,.2))],ghost=1,em=.9*br))
    return L,pk
PI_=[v(-.20,.10,.05),v(-.34,.04,.05),v(-.43,.06,.04),v(-.485,.16,.03)]; PO=[v(-.485,.14,.03),v(-.42,.00,.05),v(-.33,-.01,.05),v(-.20,.05,.05)]
def rf_c(t,e):
    a,b=e.w("phy3:signal"),e.w("phy3:straight"); z=e.w("phy3:kick"); k=kick(t,(z-.05,)); L,pk=rbody(t,k); L+=[nerve(PI_,.0075,(.25,.75,1.)),nerve(PO,.0075,(1.,.30,.15))]; u=(t-a)/(b-a-.1); w=(t-b)/(z-b)
    L+=[pulse(PI_,x,.024,(.5,.9,1.)) for x in(u,u-.12,u-.24) if 0<x<1]+[pulse(PO,x,.024,(1.,.45,.2)) for x in(w,w-.12,w-.24) if 0<x<1]
    s=ss(t,z-.5,z); return studio(t,L,(.05,.13,.27),cx=-.14+.12*math.sin(t*.6),cy=.20,cz=1.95+.25*s,ax=-.17+.05*s,ay=.12+.05*s,fov=2.45)
def rf_d(t,e):
    w=e.w("phy4:finds"); u=(t-w+.5)/.9; L,pk=rbody(t,0.,.6*ss(t,w+.35,w+.6)*(1-ss(t,w+1.5,w+2.))); L+=[nerve(PI_,.0075,(.25,.75,1.)),nerve(PO,.0075,(1.,.30,.15))]; Q=[q+v(-.030,0,.03) for q in SPN[3:]]+[v(-.47,.72,.03),v(-.45,.83,.03)]; L+=[pulse(Q,x,.022,(1.,.9,.3),n=2) for x in(u,u-.12,u-.24) if 0<x<1]
    return studio(t,L,(.05,.17,.19),cx=-.20+.12*math.sin(t*.6),cy=.42,cz=2.30,ax=-.20,ay=.32,fov=2.45)
def rf_z(t,e): z=e.w("phy5:hammer"); k=kick(t,(z,)); h=seq(t,e,(-.33,.90,.30),("phy5",(-.36,1.02,.36))); return duo(t,e,pat=seatpat(t,e,k,brow=.9,smile=.6,hyaw=.1),phy=dict(smile=1.5,brow=.9,**Lh(h)),L=chair(-.36-.42*.13,.25-.17,.42)+hammer(hw(.44,.12,-.22,h)+v(0,.08,.03),Rz(.25+.35*math.sin(t*7)),1.15),cam=dict(cz=4.35))
def rf_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"THIGH MUSCLE",(-.24,.09,.03),330,560,e.w("phy2:thigh"),x,68,LR,maxw=470); label(c,t,p,"TENDON",(.055,-.02,.0),840,1280,e.w("phy2:tap"),e.w("phy2:thigh"),66)
    y=e.w("phy4")-.12; label(c,t,p,"SPINAL CORD",(-.49,.20,.03),260,420,e.w("phy3:spinal"),e.w("phy3:kick")-.05,64,YEL,maxw=430); txt(c,t,"KICK!",400,170,e.w("phy3:kick"),y,col=YEL,cx=700,maxw=560)
    z=e.w("pat2")-.15; txt(c,t,"THE BRAIN: LATER",330,96,e.w("phy4:brain"),e.w("phy4:reflexes")-.1,col=YEL); txt(c,t,"KEEPS YOU UPRIGHT",330,96,e.w("phy4:upright")-.3,z,col=LG)
S5(M,"reflex",rf_a,rf_b,rf_c,rf_d,rf_z,rf_o,y=(1560,1560,1580,1580,1560))
# ---------------------------------------------------------------- carpal
def cp_a(t,e): s=t<e.w("phy1")+.2; w=math.sin(t*15)*(.10 if s else .0); h=(-.36,.86+w,.26); return patA(t,e,pat=dict(yaw=.25,smile=-.8,bang=-.4,brow=.4,lky=-.1,wide=.07,hroll=.06,**Lh(h),**Rh((.12,.80,.26))),phy=dict(brow=.6,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))),L=lamp(),**NIGHT)
def cp_b(t,e):
    """cross-section of the wrist, palm up"""
    n=e.on(t,"phy2:nerve",.3); d=e.on(t,"phy2:tendons",.4); L=[G([ell((0,-.02,-.08),(.50,.34,.10),SKIN)],gl=.3,ss=.7),G([ell((0,-.02,-.055),(.465,.305,.10),(.95,.55,.45))],gl=.3,ss=.7)]
    for x,y,r in((-.33,.02,.085),(-.25,-.14,.09),(-.09,-.215,.095),(.09,-.215,.095),(.25,-.14,.09),(.33,.02,.080),(.36,.115,.055),(-.36,.115,.055)): L.append(bones([ell((x,y,.03),(r,r*.92,.075),BONE)],fr=30,amp=.0012))
    L.append(G([ell((0,.03,.02),(.25,.165,.065),(.72,.28,.26))],gl=.5,ss=.5)); L.append(G(chain([(-.36,.15,.06),(-.18,.195,.07),(0,.21,.07),(.18,.195,.07),(.36,.15,.06)],.026,col=(.93,.93,.88),n=4),k=.0,gl=.7))
    P9=[(-.18,-.06),(-.085,-.075),(.01,-.075),(.105,-.06),(-.185,.02),(-.09,.012),(.005,.012),(.10,.02),(.197,.015)]; L.append(G([ell((x,y,.085),(.040,.036,.035),(.96,.94,.88)) for i,(x,y) in enumerate(P9)],gl=.8,ss=.4,em=.25*d)); L.append(G([ell((-.03,.105,.095),(.078,.034,.035),NRV)],gl=.6,em=.2+.6*n*(.7+.3*math.sin(t*8)))); return studio(t,TF(L,Ry(.25*math.sin(t*.7))),(.05,.13,.27),cx=0,cy=.05,cz=1.75-.25*n,ay=-.0,fov=2.45)
def cp_c(t,e):
    k=e.on(t,"phy3:tingle",.3); pr=e.on(t,"phy3:pressure",.4); g=(.6+.4*math.sin(t*13))*k; J=handpose((.18,.16,.14,.12),opp=.15); L=[hand_skin(J,ghost=1,em=.10)]+hand_bones(J); W=v(0,-.02,.018)
    for g_ in L[1:]: g_.p+=[paint(a,(.017,.026,.02),(1.,.80,.10),.95*k,1.0*g) for f in J[:3] for a in f[1:]]
    N=[v(.004,-.25,.012),v(.002,-.12,.014),W,v(.006,.030,.018)]; L.append(nerve(N,.0062,lerpc(NRV,(1.,.15,.05),pr))); 
    for i,f in enumerate(J[:3]): L.append(nerve([v(.006,.030,.018),f[0]*.75+v(0,0,.016),f[0]+v(0,0,.011),f[1]+v(0,0,.010),f[2]+v(0,0,.010)],.0036,NRV))
    L.append(G([box((0,-.004,.026),(.030,.017,.004),.004,(.93,.93,.90))],gl=.6)); L.append(G([ell((0,-.005,.018),(.040,.030,.022),(1.,.12,.05))],ghost=1,em=.7*pr*(.7+.3*math.sin(t*9)))) if pr>0 else 0
    return studio(t,TF(L,Ry(.25*math.sin(t*.8))),(.06,.07,.22),cx=.05*math.sin(t*.6),cy=.05,cz=.88,ay=-.005,fov=2.45)
def cp_d(t,e):
    s=e.on(t,"phy4:splint",.4); fl=.95*(1-e.on(t,"phy4:straight",.4)); fl=.95*(1-s); J=handpose((.25,.25,.25,.25),opp=.2); L=[hand_skin(J)]; W=Rx(-fl); L=[hand_skin(J,W=W)]; L=TF(L,W.T); 
    if s>.02: 
        o=v(.25*(1-s),0,0); L+=TF([G([cap((0,.052,.0),(0,-.005,0),.037,.031,(.06,.12,.30)),cap((0,-.005,0),(0,-.155,0),.031,.042,(.06,.12,.30)),box((0,.052,0),(.052,.030,.0225),.02,(.06,.12,.30)),box((0,.088,0),(.08,.012,.06),.001,(1,1,1),sub=1),box((0,-.19,0),(.08,.03,.06),.001,(1,1,1),sub=1)],k=.012,gl=.2),G([box((0,-.045,.0275),(.012,.10,.004),.003,(.75,.78,.82))],gl=.8)]+[G([cyl((0,y,0),r,.010,.003,(.95,.45,.10),I3)],gl=.3) for y,r in((-.03,.0365),(-.08,.0395),(-.13,.0430))],I3,o)
    return studio(t,TF(L,Ry(.75+.2*math.sin(t*.8))),(.04,.07,.20),cx=.05*math.sin(t*.6),cy=.05,cz=.98,ay=-.01,fov=2.45)
def cp_z(t,e): s=e.on(t,"phy5",.3); return endduo(t,e,pt="phy5",phy=dict(smile=1.-.9*s,bang=.12*s),pat=dict(smile=.3,bang=-.3,lky=-.1*(1-s),**Lh((-.28,1.02,.28))),L=lamp(),**NIGHT)
def cp_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"NERVE",(-.03,.11,.12),250,470,e.w("phy2:nerve"),x,84,YEL); label(c,t,p,"9 TENDONS",(.10,-.06,.11),800,1330,e.w("phy2:nine"),x,70)
    y=e.w("phy4")-.12; label(c,t,p,"PRESSURE",(.02,-.01,.03),810,1270,e.w("phy3:pressure"),y,68,LR,maxw=430); txt(c,t,"TINGLING OR NUMB",330,96,e.w("phy3:tingle"),y,col=YEL); txt(c,t,"NIGHT SPLINT",330,112,e.w("phy4:splint"),e.w("pat2")-.15,col=LG); txt(c,t,"KEEPS IT STRAIGHT",440,86,e.w("phy4:straight")-.1,e.w("pat2")-.15)
S5(M,"carpal",cp_a,cp_b,cp_c,cp_d,cp_z,cp_o)
