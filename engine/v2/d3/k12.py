from h import *
from k10 import rbc,tumble,canals,earmodel,mw_d
from k11 import bedp,hipm
from k2 import cr_d
M={}
# ---------------------------------------------------------------- bloodlap
def bt_(t): q=(t*1.25)%1; return max(0.,math.sin(q*math.pi/.34)) if q<.34 else 0.
def bl_a(t,e): b=.012*math.sin(t*9); return patA(t,e,pat=dict(brow=.9,lky=-.2,hpitch=.12,**Lh((-.10,1.02+b,.24)),**Rh((.10,.98,.30))),phy=dict(brow=.7,point=e.on(t,"phy1",.2),smile=1.3,**Lh(seq(t,e,LD,("phy1",PT_)))))
def bl_b(t,e): 
    w=e.w("phy2:leaves"); u=max(0,t-w+.35); p=kf(u,(0,(.02,.30,.30)),(.5,(.10,.50,.42)),(1.4,(-.10,.16,.95))); L=[rbc(p,.055+.035*ss(u,.2,1.2),Rx(.9+t*1.6)@Rz(t*1.1),em=.22)]+([G([cap(v(*p)-v(.05+.05*i,.10-.06*i,.10+.04*i)*(1+.5*i),v(*p)-v(.02+.02*i,.05-.02*i,.05+.02*i),.004,.008,(1.,.75,.6)) for i in range(3)],em=.8)] if .1<u<1.1 else [])
    return dict(T=t,scene=1,hs=.80,hy=.08,hry=.25*math.sin(t*.7),beat=bt_(t),flow=t*.6,cx=.25*math.sin(t*.6),cy=.05,cz=2.75,ax=0,ay=.10,fov=2.45,L=L)
def bl_c(t,e):
    d=e.on(t,"phy3:drops",.4); L=[G([cap((-1.2,.05,0),(-.45,.03,0),.20,.095,(.95,.45,.42)),cap((-.45,.03,0),(.45,-.03,0),.095,.095,(.95,.45,.42)),cap((.45,-.03,0),(1.2,-.05,0),.095,.20,(.95,.45,.42))],k=.04,ghost=1,em=.20,ss=.5)]
    for i in range(9):
        x=-1.15+((t*.42+i/9)%1)*2.3; sq=1-ss(abs(x),.35,.65); ox=1-d*ss(x,-.3,.35)*1.; c=lerpc((.42,.08,.30),(.92,.07,.06),ox if d>0 else 1); y=.05-.045*(x+1.1); R=Rz(math.pi/2*sq)@Rx(.35) if sq>.02 else tumble(t,i); r=.082; L.append(rbc((x,y+(.05*math.sin(i*2.4))*(1-sq),.03*math.cos(i*2.)*(1-sq)),r,Rz(1.571*sq+(1-sq)*(t+i))@Rx(.3),c))
    if d>0:
        for i in range(16): u=(t*.8+i/16)%1; x=-.30+.60*((i*.618)%1); s=1 if i%2 else -1; L.append(G([ell((x,s*(.10+.34*u),.05),(.017*(1-.5*u),)*3,(.45,.92,1.))],em=1.2*d*(1-u)))
        L+=[G([ell((x,y,-.06),(.20,.15,.12),(.95,.62,.55)) for x,y in((-.42,.36),(.0,.40),(.42,.34),(-.42,-.36),(.0,-.40),(.42,-.38))],k=.02,gl=.3,ss=.8),G([ell((x,y,.05),(.055,.05,.03),(.60,.25,.45)) for x,y in((-.42,.36),(.0,.40),(.42,.34),(-.42,-.36),(.0,-.40),(.42,-.38))],gl=.4)]
    return studio(t,L,(.16,.05,.07),cx=.10*math.sin(t*.7),cy=.06,cz=1.75,ay=0,fov=2.45)
LAP=[(.02,1.22,.10),(.03,1.33,.08),(.0,1.30,.06),(-.01,1.05,.05),(-.02,.92,.06),(-.085,.80,.06),(-.09,.45,.06),(-.085,.10,.08),(-.065,.10,.09),(-.065,.45,.08),(-.055,.80,.08),(.02,.95,.07),(.03,1.10,.07),(.02,1.22,.10)]
def bl_d(t,e):
    a=e.w("phy4")-.1; b=e.w("phy4:minute")+.4; x=e.on(t,"phy4:exercise",.3); T1=e.S["phy4"]["t1"]; u=(ss(t,a,b)*.98+.01) if t<b else ((t-b)*1.1)%1; L=[bodyfront()]; P_=[v(*q) for q in LAP]; q=spline(P_,5); n=len(q); L+=[G([cap(q[i],q[i+1],.011,.011,(.92,.10,.08) if i<n*.55 else (.20,.35,.95)) for i in range(n-1)],gl=.5,em=.25)]
    s=1+.10*math.sin(t*(7+9*x)); L.append(G([ell((.03,1.20,.04),(.052*s,.060*s,.045*s),(.90,.08,.10)),ell((-.005,1.235,.04),(.035*s,.035*s,.035*s),(.90,.08,.10))],k=.03,gl=.8,em=.15)); L+=[pulse(P_,max(0,u-.012*i),.032-.005*i,(1.,.90,.4),em=1.8) for i in range(4)]
    fr=ss(t,a,b)*1. if t<b else ((t-b)*1.1)%1; c=v(.52,1.62,.0); L+=[G([cyl(c,.15,.022,.012,(.95,.95,.97),Rx(math.pi/2)),cyl(c+v(0,.18,0),.022,.025,.006,(.8,.82,.86))],gl=.5),G([tor(c+v(0,0,.015),.15,.016,(.12,.16,.25),Rx(math.pi/2))],gl=.8),G([cap(c+v(0,0,.03),c+v(0,0,.03)+Rz(-fr*2*math.pi)@v(0,.115,0),.008,.006,(.9,.1,.1)),ell(c+v(0,0,.03),(.014,)*3,(.08,.10,.18))],gl=.5),G([ell(c+.12*v(math.sin(i*math.pi/6),math.cos(i*math.pi/6),0)+v(0,0,.022),(.007,.007,.003),(.1,.12,.2)) for i in range(12)])]
    return studio(t,L,(.05,.13,.27),cx=.15*math.sin(t*.6)+.05,cy=1.0,cz=3.35,ax=.10,ay=.98,fov=2.45)
def bl_z(t,e): g=ss(t,e.w("phy5:now"),e.w("phy5:now")+.3); r=math.sin(t*12); return endduo(t,e,pat=dict(brow=.9,smile=1.3,fly=.12*g*max(0,r),fry=.12*g*max(0,-r),bob=.03*g*abs(r),**Lh(tuple(a+(b-a)*g for a,b in zip(LD,(-.25,.85+.10*r,.20)))),**Rh(tuple(a+(b-a)*g for a,b in zip(RD,(.25,.85-.10*r,.20))))),pt="phy5:now")
def bl_o(c,t,e,p):
    y=e.w("phy4")-.12; txt(c,t,"SQUEEZE...",330,100,e.w("phy3:squeezes"),e.w("phy3:drops")-.05); txt(c,t,"DROPS OFF OXYGEN",330,96,e.w("phy3:drops"),e.w("phy3:heads")-.05,col=LB); txt(c,t,"AND HEADS BACK",330,96,e.w("phy3:heads"),y)
    z=e.w("pat2")-.15; x=e.w("phy4:when")-.1; txt(c,t,"1 LAP = ~1 MINUTE",330,96,e.w("phy4:lap"),x,col=YEL); txt(c,t,"EXERCISE: FASTER",330,96,x,z,col=LG)
S5(M,"bloodlap",bl_a,bl_b,bl_c,bl_d,bl_z,bl_o)
# ---------------------------------------------------------------- bedrest
def br_a(t,e):
    g=.6+.4*math.sin(t*8); p=bedp(t,e,blink=blink(t,1),open=max(.03,e.talk(t,"pat")*.95),smile=-.6,brow=.7,bang=-.4,hyaw=0,hpitch=.15,**Rh((.10,.80,.32))); p.update(night=0,cx=.0,cz=2.7-.25*ss(t,0,4),cy=1.6,ax=-.98,ay=1.10,lpx=0,lpy=1,lpz=0,expo=.80,gobo=1); p["T"]=t; return p
def br_b(t,e):
    k=spring(t,e.w("phy2")-.05,10,6); s=e.on(t,"phy2:doesn't",.3); L=bed3((0,-.10-1.3*(1-k),0),1.25); 
    return studio(t,TF(L,Ry(.15*math.sin(t*.8))),(.05,.13,.27) if s<.5 else (.12,.06,.09),cx=.1*math.sin(t*.6),cy=.25,cz=2.25,ay=.12,fov=2.45)
def br_c(t,e):
    a=spring(t,e.w("phy3:less")-.35,10,6); b=spring(t,e.w("phy3:less")-.15,10,6); L=[bar3(-.24,.62*a,(.95,.35,.18),r=.14),bar3(.24,.53*b,(.10,.80,.40),r=.14,em=.12)]; return studio(t,L,(.05,.15,.24),floorn=1,floory=0,cx=.35*math.sin(t*.5),cy=.80,cz=2.25,ay=.36,fov=2.4)
def br_d(t,e):
    w=e.w("phy4:short")-.12
    if t<w:
        k=ss(t,e.w("phy4:muscles"),e.w("phy4:weaker")+.4); s=ss(t,e.w("phy4:back"),e.w("phy4:stiffer")+.2); L=[]; sp=spine(7,.075,curve=lambda y:.05*math.cos(y*4)); L+=TF(sp,Ry(math.pi+.35*math.sin(t*.8)),(0,.02,0),1.35)
        ms=[]; 
        for q in(-1,1): ms.append(muscle([v(q*.055,-.30,-.05),v(q*.062,-.12,-.07),v(q*.062,.10,-.07),v(q*.050,.30,-.05)],.050-.026*k,lerpc((.95,.10,.06),(.62,.30,.26),k),tend=.45,em=.25*(1-k)))
        L+=TF(ms,Ry(math.pi+.35*math.sin(t*.8)),(0,.02,0),1.35)
        if s>0: L+=[G([ell((0,.02,.0),(.16,.36,.14),(1.,.20,.08))],ghost=1,em=.30*s*(.7+.3*math.sin(t*6)))]
        return studio(t,L,(.11,.06,.10),cx=.08*math.sin(t*.6),cy=.05,cz=1.75,ay=.03,fov=2.45)
    X=.6*(t-w)-1.; return dict(T=t,scene=5,C0=runner(t,X,.45,0,1.7,smile=1.1,brow=.7),cx=X+.05,cy=1.2,cz=3.9,ax=X+.05,ay=1.10,fov=2.25)
def br_z(t,e): p=endduo(t,e,pat=dict(yaw=.25,smile=.7,bang=-.15,**Rh((.24,.86,.10)),fly=.08*max(0,math.sin(t*7))*(t>e.w("phy5:small")),fry=.08*max(0,-math.sin(t*7))*(t>e.w("phy5:small"))),pt="phy5:small"); p.update(scene=5); return p
def br_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"OLD ADVICE",330,112,e.w("phy2:used"),e.w("phy2:doesn't")-.05,col=YEL); 
    y=e.w("phy4")-.12
    if e.w("phy3")<=t<y:
        txt(c,t,"BACK PAIN",330,100,e.w("phy3")+.1,y); txt(c,t,"SLIGHTLY LESS",440,96,e.w("phy3:slightly"),y,col=LG)
        for X_,s,r,cc in((-.24,"BED REST","phy3:less-0.35",LR),(.24,"ACTIVE","phy3:active-0.1",LG)): a,b=proj(p,(X_,-.05,.12)); txt(c,t,s,min(1430,b+56),62,e.w(r),y,col=cc,cx=a,maxw=400)
    w=e.w("phy4:short")-.12; z=e.w("pat2")-.15; txt(c,t,"WEAKER MUSCLES",330,96,e.w("phy4:weaker")-.2,w,col=LR); txt(c,t,"STIFFER BACK",440,96,e.w("phy4:stiffer")-.2,w,col=LR); txt(c,t,"SHORT WALKS",330,120,w,z,col=LG)
S5(M,"bedrest",br_a,br_b,br_c,br_d,br_z,br_o,stampy=380)
# ---------------------------------------------------------------- armswall
PAN=lambda x,z,w=.52,h=2.35:[G([box((x,h/2,z),(w,h/2,.04),.01,(.95,.70,.25))],gl=.2),G([box((x,.07,z+.045),(w,.07,.012),.005,(.96,.96,.96))],gl=.3)]
def armsup(k,j=0.): return dict(leh=.6*k-.5,reh=.6*k-.5,**Lh((-.31-.03*k*(1-k)*8,.62+1.18*k+j,.07-.07*k+.35*math.sin(math.pi*k))),**Rh((.31+.03*k*(1-k)*8,.62+1.18*k+j,.07-.07*k+.35*math.sin(math.pi*k))))
def aw_a(t,e):
    k=ss(t,.35,1.3); o=e.on(t,"pat1:oh",.25); return duo(t,e,pat=dict(x=-.42,z=.02,yaw=0,hyaw=.24*o,lkx=.26*o,brow=.8,bang=.2*(1-o),smile=.4,bend=-.0,bob=.03*o,hz=.10*o,**armsup(k,-.02*o)),phy=dict(x=.50,point=1,**Lh((-.30,1.02,.38))),cam={**punch(t,3.5,4.75),"cy":1.45,"ay":1.24},L=PAN(-.42,-.21))
def sidewall(t,arch=0.,arm=1.,gl=0.):
    """ghost person from the side, back against a wall at the left; arch = lower back off the wall"""
    H_=v(.0+.05*arch,.88,0); L=[sk(H_,v(.03+.03*arch,.47,0),v(.02,.065,0),(1,0,0),ghost=1,em=.11)]+legbones(H_,v(.03+.03*arch,.47,0),v(.02,.065,0),(1,0,0)); pts=[]
    for i in range(12): u=i/11; pts.append(v(-.035+.050*math.sin(u*math.pi)*(-.3)+arch*.115*math.sin(min(1,u*1.55)*math.pi)-.02*arch*u,.92+.052*i,0))
    hd=pts[-1]+v(.03,.14,0); L.append(G([cap(pts[0]+v(.03,-.02,0),pts[3]+v(.04,0,0),.115,.105,SKIN),cap(pts[3]+v(.04,0,0),pts[9]+v(.035,0,0),.105,.115,SKIN),cap(pts[9],hd,.055,.06,SKIN),ell(hd,(.110,.125,.095),SKIN),ell(hd+v(.115,-.015,0),(.025,.025,.02),SKIN)],k=.05,ghost=1,em=.11))
    for i in range(1,12): L.append(bones([cyl((pts[i-1]+pts[i])/2+v(.015,0,0),.028,.019,.007,lerpc(BONE,(1.,.30,.12),gl*max(0,1-abs(i-4)/3.5)),al(pts[i]-pts[i-1]))],k=0,fr=60,amp=.0005,em=.4*gl*max(0,1-abs(i-4)/3.5)))
    L.append(bones([ell(hd+v(0,.02,0),(.082,.090,.074),BONE),ell(hd+v(.045,-.06,0),(.045,.035,.045),BONE),ell(H_+v(-.02,.03,0),(.065,.085,.06),BONE)],k=.03,fr=40,amp=.0006)); sh=pts[9]+v(.03,-.0,.02); d=v(math.sin(.10+.55*(1-arm)),math.cos(.10+.55*(1-arm)),0) if arm<1 else v(-.06,1.,0); d/=np.linalg.norm(d); el=sh+d*.29; hn=el+d*.27
    L.append(G([cap(sh,el,.045,.038,SKIN),cap(el,hn,.038,.028,SKIN),cap(hn,hn+d*.12,.030,.016,SKIN)],k=.02,ghost=1,em=.14)); L.append(bones([cap(sh,el,.014,.013,BONE),cap(el,hn,.012,.010,BONE),cap(hn,hn+d*.09,.010,.006,BONE)],k=.008,fr=60,amp=.0005)); return L
def aw_b(t,e): a=ss(t,e.w("phy2:now")-.3,e.w("phy2:lower")); a=a*(.93+.07*math.sin(t*5)); L=[g.tf(I3,(.0,0,0)) for g in sidewall(t,a,1.,a)]+[G([box((-.175,1.15,0),(.05,1.15,.42),.01,(.95,.70,.25))],gl=.2)]; return studio(t,L,(.05,.13,.27),floorn=1,floory=0,cx=.35*math.sin(t*.5)+.1,cy=1.30,cz=3.55-.9*a,ax=.03,ay=1.18-.02*a,fov=2.45)
def aw_c(t,e): k=.5-.5*math.cos((t-e.w("phy3"))*2.); a=.25+2.45*k; s=shoulder(el=a,rot=.5*k,upr=.90*k); g=.5+.5*math.sin(t*6); [q.p.append(paint((-.10,-.12,-.02),(.10,.15,.07),(.20,1.,.45),.55,.35*(.6+.4*g))) for q in s[:1]]; return studio(t,TF(s,Ry(.20*math.sin(t*.8)),(0,-.02,0)),(.05,.17,.20),cx=.08*math.sin(t*.8),cy=-.02,cz=1.65,ax=.03,ay=-.03,fov=2.45)
def aw_d(t,e): k=.55+.45*math.sin((t-e.w("phy4"))*3.6); return studio(t,[],(.05,.18,.18),floorn=1,floory=0,cx=.25*math.sin(t*.6),cy=1.35,cz=4.35,ay=1.20,fov=2.35,C0=dict(yaw=.08,smile=1.1,brow=.9,lky=.2*k,hpitch=-.10*k,blink=blink(t,1),bob=.04*max(0,k-.6),**armsup(k)))
def aw_z(t,e): k=1-ss(t,e.w("phy5"),e.w("phy5")+.5); return duo(t,e,pat=dict(x=-.42,z=.02,yaw=0,brow=.9,smile=1.1,**armsup(k*.94,.0)),phy=dict(x=.50,smile=1.2,point=e.on(t,"phy5",.2),**Lh(seq(t,e,LD,("phy5",PT_)))),cam=dict(cz=4.75,cy=1.45,ay=1.24),L=PAN(-.42,-.21))
def aw_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"CHEATING!",330,124,e.w("phy2:cheating"),e.w("phy2:now")-.05,col=LR); label(c,t,p,"LOWER BACK",(.07,1.12,.03),810,1130,e.w("phy2:lower")-.1,x,70,LR,maxw=440); y=e.w("phy4")-.12; txt(c,t,"SHOULDER BLADE",330,96,e.w("phy3:shoulder"),y,col=LG); txt(c,t,"+ UPPER BACK",440,92,e.w("phy3:upper"),y,col=YEL); txt(c,t,"A FEW TIMES A DAY",330,92,e.w("phy4:few"),e.w("pat2")-.15,col=LG)
S5(M,"armswall",aw_a,aw_b,aw_c,aw_d,aw_z,aw_o,y=(1620,1620,1580,1640,1620),hook_end="phy1:arms",follow=450)
# ---------------------------------------------------------------- weather
def cloud(t,c,k=1.,col=(.62,.66,.74),rain=1.): 
    L=[G([ell(v(*c)+k*v(x,y,z),(r*k,)*3,col) for x,y,z,r in((-.30,0,0,.17),(-.10,.09,.02,.22),(.14,.07,0,.20),(.33,-.01,0,.15),(0,-.05,.03,.20))]+[box(v(*c)+k*v(0,-.42,0),(.7*k,.28*k,.5*k),.03,col,sub=1)],k=.06*k,gl=.15,ss=.6,ks=.03)]
    if rain>0: L.append(G([cap(v(*c)+k*v(-.32+.64*((i*.618)%1),-.18-1.*u,.05*math.sin(i)),v(*c)+k*v(-.32+.64*((i*.618)%1)-.01,-.18-1.*u-.07,.05*math.sin(i)),.009*k,.006*k,(.45,.80,1.)) for i in range(20) for u in[((t*1.5+i*.37)%1)]],em=.6*rain,gl=.6))
    return L
def we_a(t,e): g=.6+.4*math.sin(t*9); p=patA(t,e,pat=dict(bang=.1,smile=.2,brow=.7,lky=-.3 if t<1.2 else .3,hpitch=.2 if t<1.2 else -.15,bend=.10,hup=1,fly=.06,flz=.10,**Lh((-.17,.60,.24)),**Rh(seq(t,e,RD,(1.1,(.30,1.42,.12))))),phy=dict(brow=.7,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.34,.74,.40))))),L=[G([ell(hw(-.40,.25,.18,(-.10,.47,.14)),(.085*g+.02,.085*g+.02,.07),(1,.12,.05))],ghost=1,em=.55)]+cloud(t,(-.75,2.12,-.9),.62,rain=0)); p.update(scene=5); return p
def we_b(t,e): return studio(t,crowd(t,e.w("phy2")-.05),(.05,.13,.28),**CROWD(t))
def drop(c,k): return [G([ell(v(*c)+v(0,-.03*k,0),(.10*k,.10*k,.10*k),(.15,.55,1.)),cap(v(*c)+v(0,.02*k,0),v(*c)+v(0,.17*k,0),.075*k,.010*k,(.15,.55,1.))],k=.05*k,gl=1.,ss=.4)]
def we_c(t,e):
    h=spring(t,e.w("phy3:humid")-.1,12,6); w=spring(t,e.w("phy3:windy")-.1,12,6); r=e.w("phy3:rain")-.12; L=[]
    if t<r:
        L+=drop((-.27,.12+.02*math.sin(t*3),0),1.5*max(.01,h)); 
        for j,(y,l,o) in enumerate(((.24,.34,0),(.12,.42,1),(.0,.30,2))): x0=.05+.05*math.sin(t*4+o); q=[v(x0+l*w*u,y+.012*math.sin(u*9+t*8+o),0) for u in np.linspace(0,1,9)]; hk=[q[-1]+.055*v(math.sin(a),1-math.cos(a),0)*(1 if j<2 else -1) for a in np.linspace(0,4.2,7)]; L.append(G([cap(a,b,.020*w,.020*w,(.92,.96,1.)) for a,b in zip(q+hk[1:],q[1:]+hk[1:])][:-1],gl=.6,em=.2)) if w>.02 else 0
        return studio(t,L,(.07,.15,.24),cx=.12*math.sin(t*.7),cy=.08,cz=2.2,ay=.07,fov=2.45)
    return studio(t,cloud(t,(0,.28,0),1.05),(.07,.15,.24),cx=.12*math.sin(t*.7),cy=.05,cz=2.15,ay=.0,fov=2.45)
def we_d(t,e):
    a,b=e.w("phy4:six"),e.w("phy4:five"); pick=[23,57,71,38,85,46]
    def col(i): return (1.,.16,.08) if i in pick and t>a+.06*pick.index(i) else (.55,.62,.72)
    L=crowd(t,e.w("phy4")-.05,10,10,col,s=.92,dx=.125,dz=.165,z0=.85,hop=0.); 
    if t>b-.2: x=(46%10-4.5)*.125; r_=46//10; x+=.125*.45 if r_%2 else 0; L.append(G([tor((x,.13,.85-r_*.165),.065,.010,(1.,.85,.15))],em=.9))
    return studio(t,L,(.05,.12,.26),floorn=1,floory=0,cx=.25*math.sin(t*.35),cy=1.9,cz=2.45,ay=.0,az=.10,fov=2.35)
def umb(p,k=1.): 
    p=v(*p); C_=[(.95,.20,.15),(.98,.95,.92)]; L=[G([cap(p-v(0,.06,0),p+v(0,.84,0),.012,.012,(.75,.77,.82)),cap(p-v(0,.12,0),p-v(0,.04,0),.020,.020,(.25,.13,.06))],gl=.8)]; c=p+v(0,.60,0); L.append(G([ell(c,(.44*k,.30*k,.44*k),C_[0]),ell(c+v(0,-.015,0),(.43*k,.285*k,.43*k),C_[1],sub=1),box(c+v(0,-.30,0),(.7,.30,.7),.001,C_[1],sub=1)]+[paint(c+v(.44*k*math.cos(a)*.62,.16*k,.44*k*math.sin(a)*.62),(.13,.26,.13),C_[1],.95,0) for a in np.arange(.4,6.6,1.571)],gl=.5,ks=.004)); return L
def we_z(t,e): u=e.on(t,"phy5",.3); h=seq(t,e,LD,("phy5",(-.20,1.14,.30))); p=duo(t,e,pat=dict(brow=.9,smile=1.2,**Lh(h)),phy=dict(smile=1.4,point=e.on(t,"phy5:take",.2),**Lh(seq(t,e,LD,("phy5:take",PT_)))),L=(umb(hw(-.40,.25,.18,h)+v(.02,.02,.0),.95) if u>.6 else [])+([G([cap((-1.1+2.3*((i*.618)%1),2.6-2.6*w,-.5+.9*((i*.37)%1)),(-1.11+2.3*((i*.618)%1),2.5-2.6*w,-.5+.9*((i*.37)%1)),.005,.003,(.75,.90,1.)) for i in range(40) for w in[((t*1.3+i*.29)%1)]],em=.5)] if t>e.w("phy5") else []),cam=dict(cz=4.9,ay=1.30,cy=1.45)); p.update(scene=5); return p
def we_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"2,658 PEOPLE",330,116,e.w("phy2:thousands"),x,col=YEL); txt(c,t,"15 MONTHS",440,96,e.w("phy2:over"),x); y=e.w("phy4")-.12; r=e.w("phy3:rain")-.12; txt(c,t,"HUMID",330,110,e.w("phy3:humid"),r,cx=290,col=LB,maxw=430); txt(c,t,"WINDY",330,110,e.w("phy3:windy"),r,cx=790,maxw=430); txt(c,t,"A BIT MORE PAIN",1320,96,e.w("phy3:bit"),r,col=LR); txt(c,t,"RAIN: NO LINK",330,110,r+.1,y,col=LG)
    if e.w("phy3:didn't")<=t<y: mark(c,False,540,1000,120,pp=pop(t,e.w("phy3:didn't")))
    txt(c,t,"6 IN 100 DAYS",330,108,e.w("phy4:six"),e.w("pat2")-.15,col=LR); txt(c,t,"INSTEAD OF 5",440,96,e.w("phy4:instead"),e.w("pat2")-.15,col=YEL)
S5(M,"weather",we_a,we_b,we_c,we_d,we_z,we_o)
# ---------------------------------------------------------------- bppv
def vp_a(t,e): r=ss(t,.2,.8); p=bedp(t,e,blink=0,open=max(.12,e.talk(t,"pat")*.95),smile=-.6,brow=1.,bang=-.45,wide=.07,yaw=0,lean=0,roll=math.pi/2,x=-.40,y=.955,flx=.07,frx=-.07,lkx=.24*math.cos(t*10),lky=.2*math.sin(t*10),hroll=.1,**Lh((-.12,1.02,.30)),**Rh((.02,1.16,.26))); a=(1-ss(t,e.w("phy1")+.8,e.w("phy1")+2.2)); p.update(cx=.0,cz=2.75,cy=1.6,ax=-.98,ay=1.12,croll=(.55*math.sin(t*2.6)*a),zb=.05*a); return p
def crys(t,pts,r=.016): return [G([box(p,(r,r*.8,r*.8),r*.18,(.95,1.,1.),Rx(i*1.3)@Rz(i*2.1)) for i,p in enumerate(pts)],gl=1.,em=.55,ss=.4)]
def vp_b(t,e):
    c=e.on(t,"phy2:crystals",.4); L=earmodel(t); s=.004*math.sin(t*3); rn=np.random.default_rng(4); pts=[v(.055+rn.uniform(-.045,.045)+s,.040+rn.uniform(.0,.020),.075+rn.uniform(-.02,.03)) for _ in range(16)]
    L.append(G([ell((.055,.030,.075),(.060,.014,.040),(.98,.75,.30))],gl=.6,em=.2)); L+=crys(t,pts,.0105*max(.01,c)); return studio(t,TF(L,Ry(.45*math.sin(t*.8)),(-.10,-.02,0),1.9),(.05,.13,.27),cx=.08*math.sin(t*.6),cy=.05,cz=1.85-.45*c,ax=.0,ay=.06-.03*c,fov=2.45)
def loopring(t,rot,cr,sac=1):
    """one canal with crystals at angle cr (world), rot = canal rotation"""
    R0,r=.30,.070; RM=Rz(rot); L=[G([tor((0,0,0),R0,r,(.60,.50,.95),Rx(math.pi/2)),ell(RM@v(.27,-.25,0),(.17,.15,.13),(.60,.50,.95),RM)],k=.04,ghost=1,em=.22,gl=.8,ss=.6)]
    L.append(G([tor(RM@v(R0*math.cos(a),R0*math.sin(a),0),r*1.04,.009,(.80,.70,1.),RM@Rz(a)) for a in np.linspace(.25,4.4,5)],gl=.6,em=.1)); L.append(G([ell(RM@v(.27,-.30,.0),(.09,.022,.06),(.98,.75,.30),RM)],gl=.6,em=.2)); return L
def vp_c(t,e):
    b=e.w("phy3:break"); q=e.w("phy3:loop"); th=e.w("phy3:thinks"); rn=np.random.default_rng(6); u=ss(t,b,q+.2); w=.55*math.sin((t-th)*2.6)*(t>th-.1); L=loopring(t,0,0); pts=[]
    for i in range(9):
        a=-1.571+.10*(i-4)*.55+w*(.9+.02*i)-(1-u)*.0; tgt=v((.30+.022*((i%3)-1))*math.cos(a),(.30+.022*((i%3)-1))*math.sin(a)-.02,.02*((i%2)*2-1)); s0=v(.27+rn.uniform(-.06,.06),-.265,rn.uniform(-.03,.03)); m=v(.14,-.24,0); p=s0*(1-u)**2+2*u*(1-u)*m+tgt*u*u; pts.append(p)
    L+=crys(t,pts,.0175); 
    if t>th: L+=[G([cap(v(.46*math.cos(a+o),.46*math.sin(a+o),0),v(.46*math.cos(a+o+.16),.46*math.sin(a+o+.16),0),.010,.010,(1.,.35,.15)) for o in(t*4,t*4+math.pi) for a in np.arange(0,1.3,.16)],em=.9)]
    return studio(t,L,(.13,.06,.12),cx=.10*math.sin(t*.7),cy=.04,cz=1.95,ax=.04,ay=-.02,fov=2.45)
def vp_d(t,e):
    a=e.w("phy4:guided")-.2; b=e.w("phy4:out")+.1; u=ss(t,a,a+.55)*.33+ss(t,a+.75,a+1.3)*.33+ss(t,b-.6,b)*.34; rot=4.75*u; psi=-1.571+0*.1; L=loopring(t,rot,0); pts=[]; al_=(-1.571-rot); f=ss(t,b-.15,b+.5)
    for i in range(9):
        aa=-1.571+.055*(i-4); p=v((.30+.022*((i%3)-1))*math.cos(aa),(.30+.022*((i%3)-1))*math.sin(aa)-.02,.02*((i%2)*2-1)); tg=Rz(rot)@v(.27+.018*(i-4),-.27,.02*((i%2)*2-1)); pts.append(p*(1-f)+tg*f)
    L+=crys(t,pts,.0175); return studio(t,L,(.05,.17,.20),cx=.10*math.sin(t*.7),cy=.04,cz=2.05,ax=.0,ay=-.02,fov=2.45)
def vp_z(t,e): s=e.on(t,"phy5:trouble",.3); return endduo(t,e,pt="phy5:trouble",phy=dict(smile=1.2-1.2*s,bang=.14*s),pat=dict(smile=.7-.9*s,bang=-.35*s,**Rh((.33,1.28,.12)) if t<e.w("phy5:trouble") else {}))
def vp_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"TINY CRYSTALS",(.04,.10,.17),300,470,e.w("phy2:crystals"),x,68,maxw=470); y=e.w("phy4")-.12; txt(c,t,"LOOSE CRYSTALS",330,100,e.w("phy3:loose")-.1,e.w("phy3:thinks")-.05,col=YEL); txt(c,t,"“WE'RE SPINNING!”",330,100,e.w("phy3:thinks"),y,col=LR); z=e.w("pat2")-.15; n=e.w("phy4:often")-.1; txt(c,t,"HEAD MOVEMENTS",330,98,e.w("phy4:guided")-.2,n,col=LG); txt(c,t,"WITH A PROFESSIONAL",440,78,e.w("phy4:movements"),n); txt(c,t,"1 OR 2 SESSIONS",330,104,n,z,col=LG)
S5(M,"bppv",vp_a,vp_b,vp_c,vp_d,vp_z,vp_o)
