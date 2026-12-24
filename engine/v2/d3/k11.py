from h import *
from k10 import cutbone
from k2 import NIGHT,lamp
M={}
# ---------------------------------------------------------------- space
_r=np.random.default_rng(11); ST=[(v(_r.uniform(-4,4),_r.uniform(-3,6),_r.uniform(-7,-5)),_r.uniform(.010,.028)) for _ in range(110)]; ST.sort(key=lambda s:(round(s[0][0]/1.3),s[0][1]))
def sky(t): return [G([ell(p,(r,)*3,(1,1,1)) for p,r in ST[i:i+5]],em=1.3) for i in range(0,110,5)]+TF([G([ell((0,0,0),(1.5,1.5,1.5),(.05,.25,.75))],gl=.8,em=.10),G([ell(v(math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b))*1.42,(.36*s,.24*s,.20),(.15,.60,.22),Ry(a)@Rx(-b)) for a,b,s in((-.5,.5,1.2),(.35,.15,1.),(-.2,-.35,1.1),(.8,.65,.9),(-1.,.0,1.),(.2,.9,.8))],k=.12,gl=.2,tex=2,fr=6,amp=.02,em=.05),G([ell(v(math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b))*1.5,(.42,.07,.12),(1,1,1),Ry(a)@Rx(-b)) for a,b in((-.1,.25),(.7,-.1),(-.7,-.2),(.4,.55))],k=.1,gl=.1,em=.1)],Rx(.2)@Ry(t*.05),(1.0,2.75,-4.6),.62)
def helm(x,y,z,roll): return [G([ell(v(x,y,z)+Rz(-roll*0)@v(0,1.40,.03),(.30,.32,.31),(.70,.88,1.))],ghost=1,em=.16,gl=1.),G([tor((x,y+1.115,z),.165,.030,(.85,.87,.92))],gl=.9)]
def fl(t,o): return .10*math.sin(t*1.1+o),.05*math.sin(t*.9+o)
def spc(t,L,**k): return {**dict(T=t,scene=4,bgr=.004,bgg=.006,bgb=.022,floorn=0,L=L+sky(t),cx=.02,cy=1.35,cz=4.5,ax=.02,ay=1.15,fov=2.35),**k}
def sp2_a(t,e):
    a,ra=fl(t,0); b,rb=fl(t,2.); d=duo(t,e,pat=dict(suit=1,x=-.42,y=.05+a,yaw=.15,flz=.12,frz=-.10,fly=.05,smile=1.3 if t<e.w("phy1") else -.2,brow=.9,bang=0 if t<e.w("phy1") else -.3,**Lh((-.42,1.0+.12*math.sin(t*2),.10)),**Rh((.40,.95-.10*math.sin(t*2),.12))),phy=dict(x=.46,y=.05+b,flz=-.08,frz=.14,brow=.5,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.32,.98,.36))))),cam=punch(t,3.3,4.6),L=[]); d.update(scene=4,bgr=.004,bgg=.006,bgb=.022,floorn=0,L=sky(t)+helm(-.42,.05+a,.25,0)+helm(.46,.05+b,.12,0)); return d
def lattice(t,k,sz=.42):
    """trabecular block; k strut thickness 0..1"""
    rn=np.random.default_rng(2); n=5; P_={}; 
    for i in range(n):
        for j in range(n+1):
            for q in range(2): P_[i,j,q]=v((i/(n-1)-.5)*2*sz*.72,(j/n-.5)*2*sz*1.05,(q-.5)*.26)+rn.normal(0,.022,3)
    r=.034*k; L=[]; c=lerpc((.98,.72,.55),BONE,k)
    for (i,j,q),p in P_.items():
        pr=[]
        for d in((1,0,0),(0,1,0),(0,0,1)):
            o=(i+d[0],j+d[1],q+d[2])
            if o in P_: s=rn.random(); rr_=r*(1. if d[1] else .85)*(1. if (s>.22 or k>.80) else max(.05,(k-.45)/.35)); 
            if o in P_ and rr_>.003: pr.append(cap(p,P_[o],rr_,rr_*.92,c))
        if pr: L.append(pr)
    A=sum(L,[]); return [G(A[i:i+18],k=.018,tex=2,gl=.35,ss=.4,fr=26,amp=.0015) for i in range(0,len(A),18)]
def sp2_b(t,e):
    w=e.w("phy2:without"); u=ss(t,w-.1,w+.3); p=.5+.5*math.sin(t*6); L=TF(femurbone(.95-.0*u),Ry(.4*math.sin(t*.8)),(0,-.10+.10*u+.02*math.sin(t*1.5)*u,0)); 
    if u<.95: L+=[arrow3((-.12,.66-.05*p+.5*u,0),(-.12,.46-.05*p+.5*u,0),.022,(.25,1.,.5),em=.7),arrow3((.0,-.80+.05*p-.5*u,0),(.0,-.62+.05*p-.5*u,0),.022,(.25,1.,.5),em=.7)]
    if u>.05:
        for i in range(16): a=((t*.5+i/16)%1); L.append(G([ell((.06*math.sin(i*2.4)+.16*a*math.sin(i*2.4),-.40+.05*i+.02*math.sin(t+i),.05+.12*a),(.013*(1-a)+.003,)*3,BONE)],gl=.3))
    return studio(t,L,(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.05,cz=2.15,ay=-.03,fov=2.45)
def sp2_c(t,e): k=1-.60*ss(t,e.w("phy3:lose"),e.w("phy3$")); return studio(t,TF(lattice(t,k),Ry(.45*math.sin(t*.7)+.2),(0,-.02,0)),(.03,.05,.16),cx=.1*math.sin(t*.6),cy=.05,cz=1.95,ay=.04,fov=2.45)
def sp2_d(t,e):
    p0=runner(t,0,.95,0,smile=.9,brow=.7,bang=.15,open=.2); p0.update(suit=1,x=0); L=[G([box((.0,-.03,0),(.62,.04,.26),.03,(.12,.13,.17))],gl=.5),G([box((((i*.22-t*1.6)%1.1)-.55,.013,0),(.012,.003,.20),.001,(.45,.48,.55)) for i in range(5)],gl=.3),G([cap((.58,.0,.22),(.66,.95,.22),.020,.018,(.75,.78,.82)),cap((.58,.0,-.22),(.66,.95,-.22),.020,.018,(.75,.78,.82)),cap((.66,.95,-.22),(.66,.95,.22),.020,.020,(.75,.78,.82))],k=.02,gl=1.),G([box((.66,1.02,0),(.02,.09,.13),.015,(.10,.35,.70),Rz(-.3))],gl=.9,em=.3)]; L+=[G([cap((s_*.10,.86,.10*s_),(-.45*1,.02,.24*s_),.009,.009,(.95,.55,.10))],gl=.4) for s_ in(-1,1)]
    return spc(t,L,C0=p0,cx=.10+.25*math.sin(t*.5),cy=1.25,cz=4.0,ax=.08,ay=1.03)
def sp2_z(t,e): return duo(t,e,pat=dict(x=-.36,yaw=.32,brow=.8,smile=.7,**sit(0.),**Lh((-.28,.52,.14)),**Rh((.28,.52,.14))),phy=dict(smile=1.2,lky=-.15,point=e.on(t,"phy5:use",.2),**Lh(seq(t,e,LD,("phy5:use",PT_)))),L=chair(-.36-.32*.13,.25-.17,.32),cam=dict(cz=4.4))
def sp2_o(c,t,e,p):
    x=e.w("phy3")-.12; w=e.w("phy2:without")-.1; txt(c,t,"LOAD = STRONG",330,104,e.w("phy2:weight"),w,col=LG); txt(c,t,"NO LOAD = LOSS",330,104,w,x,col=LR); y=e.w("phy4")-.12; txt(c,t,"-1% PER MONTH",330,112,e.w("phy3:one"),y,col=YEL); txt(c,t,"INSIDE THE BONE",440,76,e.w("phy3")+.1,e.w("phy3:one")-.05); txt(c,t,"~2 HOURS A DAY",330,108,e.w("phy4:two")-.2,e.w("pat2")-.15,col=LG)
S5(M,"space",sp2_a,sp2_b,sp2_c,sp2_d,sp2_z,sp2_o,y=(1560,1580,1580,1600,1560))
# ---------------------------------------------------------------- paindamage
def pd_a(t,e): return patA(t,e,pat=dict(yaw=.45,hyaw=0,bend=.26,hup=.8,bang=-.45,smile=-.9,**Lh((-.16,.92,-.12)),**Rh((.26,1.00+.02*math.sin(t*9),.28))),phy=dict(brow=.6,point=e.on(t,"phy1:look",.2),**Lh(seq(t,e,LD,("phy1:look",PT_)))),L=[G([ell(hw(-.40,.25,.45,(-.02,.93,-.15)),(.08,.09,.07),(1,.10,.05))],ghost=1,em=.35+.15*math.sin(t*9))])
def pd_b(t,e): return studio(t,crowd(t,e.w("phy2")-.05),(.05,.13,.28),**CROWD(t))
def pd_c(t,e):
    a,b=e.w("phy3:third"),e.w("phy3:eighty"); L=[]; od=[7,2,14,11,5,18,0,9,16,3,12,1,19,6,13,8,15,4,10,17]
    for i in range(20):
        r_=od.index(i); q=ss(t,a-.2+.03*r_,a-.1+.03*r_) if r_<7 else ss(t,b+.03*(r_-7),b+.1+.03*(r_-7)) if r_<19 else 0; L.append(G(pawn((i%5-2)*.27,.42-(i//5)*.30,lerpc((.55,.60,.70),(1.,.45,.08),q),1.55),k=.012,gl=.5).tf(I3,(0,-.04,0)))
    return studio(t,L,(.05,.15,.24),floorn=1,floory=0,cx=.3*math.sin(t*.5),cy=1.35,cz=2.75,ay=.12,fov=2.4)
def bell(t,on): 
    s=.12*math.sin(t*40)*on; R=(.92,.10,.08); L=TF([G([ell((0,0,0),(.27,.27,.16),R)],gl=1.,ss=.3),G([cyl((0,0,-.10),.32,.05,.02,(.95,.95,.97),Rx(math.pi/2))],gl=.5),G([ell((0,0,.165),(.04,.04,.025),(.95,.95,.97))],gl=1.)],Rz(s),(0,0,0))
    if on: L+=[G([cap(v(.42*math.cos(a),.42*math.sin(a),0),v((.50+.05*math.sin(t*18))*math.cos(a),(.50+.05*math.sin(t*18))*math.sin(a),0),.014,.010,(1.,.80,.15)) for a in np.arange(0,6.28,.524)],em=1.1*on)]
    return L
def pd_d(t,e): return studio(t,TF(bell(t,1.*e.on(t,"phy4:alarm",.1) if t>e.w("phy4:pain") else 0),Ry(.35*math.sin(t*.9)),(0,.0,0)),(.05,.17,.20),cx=.1*math.sin(t*.6),cy=.03,cz=2.45,ay=.01,fov=2.45)
def pd_z(t,e): return endduo(t,e,pat=dict(yaw=.25,smile=.3+.8*e.on(t,"phy5:keep",.3),bang=-.3*(1-e.on(t,"phy5:keep",.3))),pt="phy5:don't")
def pd_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"3,110 PEOPLE",330,120,e.w("phy2:three"),x,col=YEL); txt(c,t,"NO BACK PAIN",440,96,e.w("phy2:without"),x,col=LG); y=e.w("phy4")-.12; b=e.w("phy3:eighty")-.25; txt(c,t,"AGE 20: 37%",330,116,e.w("phy3:age"),b,col=YEL); txt(c,t,"AGE 80: 96%",330,116,b,y,col=YEL); txt(c,t,"WORN DISCS",440,88,e.w("phy3:third"),y); txt(c,t,"AN ALARM",1330,110,e.w("phy4:alarm"),e.w("pat2")-.15,col=YEL)
S5(M,"paindamage",pd_a,pd_b,pd_c,pd_d,pd_z,pd_o,stampy=400)
# ---------------------------------------------------------------- ruler
def ruler3(y0,x=0.,z=0.,col=(1.,.82,.12),zones=0,R=I3,L_=.30):
    """vertical ruler, 0 cm at y0 going up"""
    L=[G([box((x,y0+L_/2,z),(.022,L_/2+.006,.0025),.002,col)]+([paint((0,0,0),(.0001,)*3,col,0,0)] if 0 else []),gl=.6)]; L.append(G([box((x-.022+.004+(.004 if i%5==0 else .002),y0+i*.01,z+.0028),((.009 if i%5==0 else .005),.0008,.0006),.0003,(.05,.05,.08)) for i in range(int(L_*100)+1)])); return L
def catch(t,tc,y0,y1,drop):
    """hand from the right, ruler falls at time drop, caught at tc"""
    k=ss(t,tc-.05,tc+.05); J=handpose((.15+.75*k,.25+.75*k,.35+.75*k,.45+.75*k),opp=.62+.10*k,thumb=.1+.3*k); H=[hand_skin(J,forearm=.5),nails(J),G([cap((0,-.19,.002),(0,-.95,.002),.050,.070,(.02,.36,.42))],gl=.15)]; g=min(max(0,t-drop),tc-drop); f=(g/(tc-drop))**2 if tc>drop else 0; y=y0+(y1-y0)*f; return TF(H,Rz(math.pi/2),(.115,-.0,-.035))+ruler3(y,-.005,.0)
def ru_a(t,e):
    g=e.w("pat1:got"); d=g-.24; y=.028; j=.004*math.sin(t*7); return studio(t,catch(t,g,y+j*(t<d),y-.20,d),(.05,.15,.27),cx=.04*math.sin(t*.7),cy=.06,cz=1.0-.12*eo(t,0,.5),ax=.0,ay=.055,fov=2.45)
def ru_b(t,e): 
    u=(t-e.w("phy2")); L=catch(5.,1.,.028,-.172,.8); L+=[G([box((-.075,.0-.0,.004),(.05,.0016,.0016),.001,(1.,.2,.1))],em=1.)]; return studio(t,L,(.05,.13,.27),cx=.05*math.sin(t*.7),cy=.03,cz=.80,ax=-.01,ay=.0,fov=2.45)
def ru_c(t,e):
    a,b,h=e.w("phy3:eyes"),e.w("phy3:brain"),e.w("phy3:hand"); L=TF(brain(amp=.016),BRX,(-.02,.36,0),.36); L.append(G([ell((.0,.36,0),(.225,.225,.175),SKIN),ell((.06,.22,0),(.13,.12,.11),SKIN),ell((.215,.29,0),(.035,.03,.025),SKIN),cap((-.04,.2,0),(-.06,.04,0),.085,.095,SKIN),cap((-.06,-.05,0),(-.06,-.62,0),.17,.15,SKIN),cap((-.05,-.03,.10),(.02,-.36,.14),.062,.050,SKIN),cap((.02,-.36,.14),(.33,-.28,.14),.048,.034,SKIN),ell((.38,-.265,.14),(.050,.040,.03),SKIN)],k=.05,ghost=1,em=.10)); L.append(G([ell((.185,.36,.08),(.030,.030,.030),(.98,.98,.98)),ell((.208,.36,.088),(.014,.016,.016),(.05,.2,.5))],gl=1.)); L+=ruler3(-.50+.25*0,.40,.14,L_=.34)
    P1=[v(.17,.36,.08),v(.05,.33,.10),v(-.10,.34,.08),v(-.185,.35,.02)]; P2=[v(-.185,.35,.03),v(-.08,.47,.08),v(-.0,.50,.10)]; P3=[v(.0,.50,.10),v(-.03,.34,.10),v(-.045,.16,.06),v(-.055,.0,.06),v(-.04,-.06,.12),v(.02,-.36,.17),v(.20,-.32,.17),v(.36,-.27,.16)]
    for P_,c_ in((P1,(.3,.85,1.)),(P2,(1.,.85,.2)),(P3,(1.,.35,.15))): L.append(nerve(P_,.0065,c_,em=.35))
    for P_,s0,s1,c_ in((P1,a-.1,b,(.6,.95,1.)),(P2,b,b+.5,(1.,.95,.5)),(P3,b+.5,h+.35,(1.,.55,.3))): u=(t-s0)/(s1-s0); L+=[pulse(P_,x,.020,c_) for x in(u,u-.10,u-.2) if 0<x<1]
    return studio(t,L,(.05,.13,.27),cx=.02+.14*math.sin(t*.7),cy=.02,cz=1.85,ax=.06,ay=-.01,fov=2.45)
def ru_d(t,e):
    Z=((0,.075,(.10,.85,.35)),(.075,.159,(.55,.85,.15)),(.159,.204,(1.,.80,.10)),(.204,.28,(1.,.45,.10))); L=[]; o=-.36; s=2.6
    for i,(a,b,c_) in enumerate(Z): k=spring(t,e.w("phy4")+.12*i,10,6); L.append(G([box((-.12,o+(a+b)/2*s,0),(.10*max(.02,k),(b-a)/2*s-.004,.022),.008,c_)],gl=.6,em=.12+.35*(i<2)*e.on(t,"phy4:sixteen",.3)))
    L.append(G([box((-.12-.10+(.028 if i%5==0 else .016),o+i*.01*s,.024),((.028 if i%5==0 else .016),.0022,.002),.001,(.05,.05,.08)) for i in range(29)])); return studio(t,L,(.05,.17,.20),cx=.12*math.sin(t*.7),cy=.05,cz=1.75,ay=.03,fov=2.45)
def ru_z(t,e): h=(-.36,1.10+.04*abs(math.sin(t*6)),.26); return endduo(t,e,pat=dict(brow=1.,smile=1.4,**Lh(h)),L=TF(ruler3(0,0,0),Rz(.15)@I3,hw(-.40,.25,.18,h)+v(0,-.08,.05),1.25),pt="phy5")
def ru_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"20 CM",330,150,e.w("pat1:twenty")-.05,e.w("phy2")-.12,col=YEL); txt(c,t,"20 CM =",330,96,e.w("phy2")+.05,x); txt(c,t,"0.2 SECONDS",440,116,e.w("phy2:two"),x,col=YEL); y=e.w("phy4")-.12
    for s,r,cc in(("SEE","phy3:eyes",LB),("REACT","phy3:brain",YEL),("CATCH","phy3:hand",LR)): i=("SEE","REACT","CATCH").index(s); txt(c,t,s,290,84,e.w(r),y,col=cc,cx=(180,500,850)[i],maxw=300)
    z=e.w("pat2")-.15; txt(c,t,"AGES 16 TO 19",300,84,e.w("phy4:teenagers"),z)
    if e.w("phy4")<=t<z:
        for i,(cm,s) in enumerate(((.0375,"EXCELLENT"),(.117,"ABOVE AVERAGE"),(.1815,"AVERAGE"),(.242,"BELOW AVERAGE"))): a,b=proj(p,(.02,-.36+cm*2.6,.02)); txt(c,t,s,b+18,50,e.w("phy4")+.12*i+.05,z,cx=780,maxw=440,col=LG if i<2 else WH)
        for cm in(7.5,16,20.5): a,b=proj(p,(-.25,-.36+cm*.026,.02)); txt(c,t,f"{cm:g}",b+16,46,e.w("phy4")+.4,z,cx=max(60,a-50),maxw=130)
S5(M,"ruler",ru_a,ru_b,ru_c,ru_d,ru_z,ru_o,hook_end="pat1")
# ---------------------------------------------------------------- tailbone
def tb_a(t,e):
    f=ss(t,.0,.30)**2; b=.06*abs(math.sin((t-.30)*9))*math.exp(-(t-.30)*4) if t>.30 else 0; q=floorpose(1-f); q.update(**Lh((-.36,.12*f+.6*(1-f),-.12)),**Rh((.36,.12*f+.6*(1-f),-.12)),flz=.42*f,frz=.38*f,flx=0,frx=0,kout=.2,flp=-.9*f,frp=-.9*f); q["bob"]+=b; return patA(t,e,z0=3.3,z1=4.5,pat=dict(bang=-.45,smile=-.9,open=max(e.talk(t,"pat"),.7*(t<.6)),**q),phy=dict(lky=-.35,hpitch=.18,brow=.9,point=e.on(t,"phy1",.2),smile=.9,**Lh(seq(t,e,LD,("phy1",(-.34,.80,.38))))),L=[G([cap(hw(-.40,.25,.18,(s*(.20+.10*u),.10+.12*u,-.02)),hw(-.40,.25,.18,(s*(.26+.16*u),.16+.18*u,-.02)),.014,.006,(1.,.85,.15))],em=1.) for s in(-1,1) for u in(0,.8)] if .28<t<1.1 else [])
def embryo(t,tail=1.):
    c=(.98,.62,.55); pts=[(.10,.30,0),(.21,.17,0),(.24,.0,0),(.19,-.16,0),(.06,-.24,0),(-.05,-.22,0)]; R=[.115,.125,.125,.105,.075,.048]; q=spline([v(*a) for a in pts],5); n=len(q); r=lambda u:np.interp(u*5,range(6),R); P_=[cap(q[i],q[i+1],r(i/(n-1)),r((i+1)/(n-1)),c) for i in range(n-1)]
    w=.03*math.sin(t*3); 
    if tail>.03: tp=[v(-.05,-.22,0),v(-.05-.10*tail,-.17*1+(-.22+.17)*(1-tail),0),v(-.05-.15*tail,-.22+.16*tail+w,0),v(-.05-.12*tail,-.22+.26*tail+w*1.6,0)]; P_+=chain(tp,.046,.010,c,n=4)
    P_+=[ell((-.02,.31,0),(.185,.165,.150),c),ell((-.13,.20,0),(.09,.08,.09),c)]
    L=[G(P_,k=.04,gl=.5,ss=.9,em=.08),G([ell((.10,.02,s*.115),(.075,.045,.045),c,Rz(.5)) for s in(-1,1)]+[ell((.04,-.16,s*.085),(.065,.040,.040),c,Rz(.4)) for s in(-1,1)],k=.02,gl=.5,ss=.9),G([ell((-.10,.31,s*.120),(.030,.030,.022),(.06,.05,.10)) for s in(-1,1)],gl=1.),G([ell(q[i]+v(.055*math.cos(-1.4+2.6*i/(n-1)+.6)*0+.0,0,0)+ (q[i]-v(-.02,.03,0))/np.linalg.norm(q[i]-v(-.02,.03,0))*r(i/(n-1))*.86,(.022,.022,.040),(1.,.74,.64)) for i in range(5,n-1,2)],gl=.5,ss=.7)]; return L
def tb_b(t,e): L=TF(embryo(t,1.),Ry(.35*math.sin(t*.8)),(-.02,-.02+.02*math.sin(t*1.4),0)); k=e.on(t,"phy2:real",.3); L.append(G([ell((0,.02,0),(.50,.52,.42),(1.,.70,.66))],ghost=1,em=.12)); return studio(t,L,(.16,.05,.09),cx=.1*math.sin(t*.6),cy=.05,cz=2.05,ay=.03,fov=2.45)
def tb_c(t,e):
    w=e.w("phy3:three")-.15
    if t<w: return studio(t,TF(embryo(t,1-ss(t,e.w("phy3"),w-.1)),Ry(.35*math.sin(t*.8)),(-.02,-.02,0))+[G([ell((0,.02,0),(.50,.52,.42),(1.,.70,.66))],ghost=1,em=.12)],(.16,.05,.09),cx=.1*math.sin(t*.6),cy=.05,cz=2.05,ay=.03,fov=2.45)
    k=e.on(t,"phy3:tiny",.3); L=pelvis(); cx_=[ell((0,-.062-.021*i,-.077+.006*i+.0035*i*i),(.016-.0026*i,.0115,.0105),lerpc(BONE,(1.,.65,.05),1.)) for i in range(4)]; L.append(bones(cx_,k=.002,em=.45,fr=60,amp=.0004)); L+=[vertebra(.125+.048*i,1.15).tf(I3,(0,0,-.045)) for i in range(3)]; return studio(t,TF(L,Rx(.15)@Ry(math.pi+.45*math.sin(t*.9)),(0,.0,0),2.0),(.05,.17,.20),cx=.06*math.sin(t*.6),cy=.04,cz=1.85-.25*k,ay=.09-.04*k,fov=2.45)
def tb_d(t,e):
    m=e.on(t,"phy4:pelvic",.4); g=.5+.5*math.sin(t*5); L=pelvis(); L.append(bones([ell((0,-.062-.021*i,-.077+.006*i+.0035*i*i),(.016-.0026*i,.0115,.0105),(1.,.65,.05)) for i in range(4)],k=.002,em=.35,fr=60,amp=.0004)); 
    if m>0:
        for s in(-1,1):
            for i in range(5): u=i/4; a=v(s*(.012+.052*u),-.080-.010*u,.050-.055*u); b=v(s*.003,-.118+.006*u,-.052-.010*u*0); L.append(muscle([a,(a+b)/2+v(s*(.018+.020*u),-.030-.006*g,0),b],.0105*m,(1.,.14,.10),tend=.5,em=.2+.25*g))
    return studio(t,TF(L,Rx(-.55)@Ry(.35*math.sin(t*.8)),(0,.04,0),2.3),(.05,.13,.27),cx=.06*math.sin(t*.6),cy=-.12,cz=1.55,ay=-.0,fov=2.45)
def tb_z(t,e):
    w=math.sin(t*7); b=lambda h:hw(-.44,.25,.10,h); tl=[b((-.02,.80,-.10)),b((-.22,.70,-.20)),b((-.36+.05*w,.86,-.16)),b((-.36+.13*w,1.10,-.12)),b((-.28+.17*w,1.26,-.10))]; L=[G(chain(tl,.036,.024,(.42,.20,.06),n=5),k=.02,gl=.3,ss=.3),G([ell(tl[-1],(.045,.055,.045),(.30,.12,.03))],gl=.3)]; k=e.w("phy5:knock"); f=max(0,t-k); y=max(.05,1.00-3.2*f*f); L+=[G([cap((-.93,.0,-.10),(-.93,.90,-.10),.035,.030,(.62,.40,.20)),cyl((-.93,.92,-.10),.13,.014,.008,(.62,.40,.20))],tex=6,gl=.4)]+[G([cyl((-.93-.25*min(f,.6),y,-.10+.2*min(f,.6)),.042,.06,.01,(.60,.85,1.),Rz(3.*min(f,.6)))],gl=1.,ghost=0,em=.1)]
    return duo(t,e,pat=dict(x=-.44,yaw=.10,brow=1.,smile=1.4,lkx=.26),phy=dict(smile=1.5,brow=.9),cam=dict(cz=4.45),L=L)
def tb_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"A REAL TAIL",(-.19,-.03,.02),270,1290,e.w("phy2:real")-.1,x,78,YEL,maxw=470); y=e.w("phy4")-.12; w=e.w("phy3:three")-.15; txt(c,t,"IT DISAPPEARS",330,104,e.w("phy3:disappeared")-.1,w); txt(c,t,"3 TO 5 TINY BONES",330,96,w+.1,y,col=YEL); txt(c,t,"PELVIC FLOOR",330,108,e.w("phy4:pelvic"),e.w("pat2")-.15,col=LR)
S5(M,"tailbone",tb_a,tb_b,tb_c,tb_d,tb_z,tb_o,y=(1640,1580,1580,1580,1500))
# ---------------------------------------------------------------- hipnight
def bedp(t,e,**q):
    from k2 import cr_d
    class F_: 
        w=staticmethod(lambda r:0.); on=staticmethod(lambda *a:0.)
    p=cr_d(12.,F_); p["T"]=t; p["C0"]={**p["C0"],**q}; return p
ROLL=math.pi/2
def hp_a(t,e): g=.6+.4*math.sin(t*9); s=.03*math.sin(t*3); p=bedp(t,e,blink=blink(t,1),open=max(.05,e.talk(t,"pat")*.95),smile=-.8,brow=.6,bang=-.45,hyaw=.45+.15*math.sin(t*2.2),hroll=.10+.05*math.sin(t*3),bob=0,yaw=.0,lean=0,roll=ROLL,x=-.40,y=.955,flx=.07,frx=-.07,lkx=.1,**Lh((-.12,1.02,.30)),**Rh((.02,1.16,.26))); p["L"]=p["L"]+[G([ell((-1.05,.93,-.76),(.13*g+.05,.12,.06),(1.,.12,.05))],ghost=1,em=.25+.35*g)]; p.update(cx=.0,cz=2.6-.25*ss(t,0,4),cy=1.6,ax=-.98,ay=1.10); return p
def hipm(t,ad=0.,hot=0.,sq=0.,stand=0,mus=0.):
    L=pelvis()+[vertebra(.120+.046*i,1.1).tf(I3,(0,0,-.045)) for i in range(3)]; O=v(.092,-.035,.010); R=Rz(-ad); f=lambda x,y,z=0.:O+R@v(x,y,z); fe=bones([ell(f(0,0),(.026,)*3,BONE),cap(f(.004,-.002),f(.048,-.030),.015,.017,BONE),ell(f(.056,-.026),(.021,.027,.022),BONE,R),cap(f(.050,-.045),f(.030,-.42),.0175,.0165,BONE)],k=.018,fr=45,amp=.0008)
    if hot>0: fe.p.append(paint(f(.076,-.022,.012),(.034,.040,.036),(1.,.14,.05),.95*hot,.9*hot*(.7+.3*math.sin(t*9))))
    L.append(fe); L.append(muscle([v(.155,.125,-.020),v(.185,.075,-.010),v(.182-.012*sq,.0,.004),f(.082-.010*sq,-.020,.006),f(.070,-.050,.008)],.030+.006*mus,lerpc((.86,.16,.12),(1.,.10,.05),mus),peak=.34,tend=.24,em=.15+.35*mus)); L.append(muscle([v(.110,.130,-.045),v(.150,.080,-.050),v(.158,.010,-.035),f(.072,-.016,-.014)],.026,(.72,.14,.12),peak=.36,tend=.25,em=.12)); return L
def hp_b(t,e): h=e.on(t,"phy2:bony",.3); return studio(t,TF(hipm(t,0,h*.9),Ry(-.25+.25*math.sin(t*.8)),(-.10,.06,0),1.75),(.05,.13,.27),cx=.08*math.sin(t*.6),cy=.05,cz=1.65-.45*h,ax=.06*h,ay=.03,fov=2.45)
def hp_c(t,e):
    c_=e.w("phy3:cross")-.15; k=ss(t,e.w("phy3")-.05,e.w("phy3:lie")+.3)
    if t<c_: L=TF(hipm(t,.05,.3+.7*k,k),Rz(-math.pi/2),(.02,.12-.10*k,0),1.55); L+=[G([box((.0,-.40,0),(.75,.10,.32),.06,(.90,.91,.95))],gl=.1,ss=.3),G([box((.0,-.53,0),(.78,.06,.34),.03,(.42,.26,.14))],gl=.3)]; L+=[arrow3((.02,.62,.1),(.02,.44,.1),.018,(1.,.25,.1),em=.6)]; return studio(t,L,(.04,.05,.17),cx=.1*math.sin(t*.6),cy=.10,cz=1.85,ay=.0,fov=2.45)
    a=.42*ss(t,c_,c_+.5); s=ss(t,e.w("phy3:squeezed")-.2,e.w("phy3:squeezed")+.2); return studio(t,TF(hipm(t,-a*-1.,.35+.65*s,s),Ry(-.12),(-.10,.06,0),1.65),(.13,.05,.08),cx=.08*math.sin(t*.6),cy=.05,cz=1.55,ax=.0,ay=.0,fov=2.45)
def hp_d(t,e):
    h=e.w("phy4:don't")-.12; s=e.w("phy4:strength")-.12
    if t<h:
        k=spring(t,e.w("phy4:pillow")-.2,10,6); L=[]; H1,H2=v(-.45,-.17,0),v(-.45,.05,0); 
        for i,H_ in enumerate((H1,H2)): dy=(0 if i==0 else -.10*(1-k)); K_=H_+v(.42,dy,.12); A=K_+v(.38,dy*.3,-.14); L+=[sk(H_,K_,A,(.3,-.15,.9),ghost=1,em=.12)]+legbones(H_,K_,A,(.3,-.15,.9))
        L+=[G([box((-.45,-.06,0),(.16,.20,.13),.12,SKIN),cap((-.60,-.06,0),(-1.2,-.05,0),.17,.19,SKIN)],k=.06,ghost=1,em=.10)]; L+=[G([box((.10+.9*(1-k),-.060,.08),(.26,.062*k+.01,.17),.055,(.96,.97,1.))],gl=.1,ss=.3)]; L+=[G([box((0,-.36,0),(1.4,.10,.42),.07,(.30,.45,.85))],gl=.1)]; g=G([ell(H1+v(.02,-.06,.06),(.07,.06,.06),(.3,1.,.5))],ghost=1,em=.4*k); return studio(t,L+[g],(.04,.05,.17),cx=.10*math.sin(t*.6),cy=.35,cz=2.15,ax=-.02,ay=.0,fov=2.45)
    if t<s: q=.12*e.on(t,"phy4:one",.3); r=1-ss(t,s-.5,s-.1); return studio(t,[],(.05,.17,.19),floorn=1,floory=0,cx=.2*math.sin(t*.6),cy=1.15,cz=3.9,ay=1.02,fov=2.35,C0=dict(yaw=.05,roll=-.15*r,x=.05*r,smile=.2+.8*(1-r),brow=.6,bang=-.2*r,blink=blink(t,1),flx=.03*r,fry=.05*r,frx=.05*r,**Lh((-.22,.88,.10)),**Rh(RD)))
    k=.5-.5*math.cos((t-s)*4); return studio(t,TF(hipm(t,-.48*k,0,0,0,k),Ry(-.15),(-.10,.06,0),1.65),(.05,.17,.19),cx=.08*math.sin(t*.6),cy=.05,cz=1.60,ax=.04,ay=.0,fov=2.45)
def hp_z(t,e): s=e.on(t,"phy5:not",.3); return endduo(t,e,pt="phy5:not",phy=dict(smile=1.1-.8*s,bang=.1*s),pat=dict(smile=.3,bang=-.25),L=lamp(),**NIGHT)
def hp_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"TENDONS",(.215,.09,.02),850,470,e.w("phy2:tendons"),x,72,maxw=400); label(c,t,p,"BONY POINT",(.17,-.04,.05),820,1330,e.w("phy2:bony"),x,68,LR,maxw=430); y=e.w("phy4")-.12; txt(c,t,"SQUEEZED!",330,124,e.w("phy3:squeezed"),y,col=LR)
    h=e.w("phy4:don't")-.12; s=e.w("phy4:strength")-.12; txt(c,t,"PILLOW BETWEEN",330,100,e.w("phy4:pillow"),h,col=LG); txt(c,t,"YOUR KNEES",440,100,e.w("phy4:knees")-.15,h,col=LG); txt(c,t,"DON'T HANG ON 1 HIP",330,88,h+.05,s,col=YEL); txt(c,t,"GET STRONGER",330,112,s,e.w("pat2")-.15,col=LG)
S5(M,"hipnight",hp_a,hp_b,hp_c,hp_d,hp_z,hp_o)
