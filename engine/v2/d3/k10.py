from h import *
M={}
RBC=(.88,.07,.06)
def rbc(p,r=.05,R=I3,col=RBC,em=.10): return G([ell(p,(r,r*.36,r),col,R),ell(np.asarray(p,float)+np.asarray(R)@v(0,r*.42,0),(r*.52,r*.25,r*.52),col,R,sub=1),ell(np.asarray(p,float)-np.asarray(R)@v(0,r*.42,0),(r*.52,r*.25,r*.52),col,R,sub=1)],gl=.7,ss=.6,em=em,ks=r*.25)
def tumble(t,i): return Rx(t*1.7+i*1.3)@Rz(t*1.1+i*2.1)
# ---------------------------------------------------------------- marrow
def cutbone(t,k=1.,gl=0.):
    """upper femur sliced open, red marrow in the head and neck"""
    W=[ell((-.215,.34,0),(.150,.150,.150),BONE),cap((-.20,.32,0),(.02,.12,0),.105,.115,BONE),ell((.085,.20,0),(.105,.12,.11),BONE),cap((.03,.12,0),(.0,-.75,0),.115,.085,BONE)]; L=[]
    s=[box((0,0,.20+.4*(1-k)),(.8,1.2,.20),.002,(.96,.88,.70),sub=1)]; L.append(G(W+s,k=.06,tex=2,gl=.35,ss=.3,fr=20,amp=.0014,ks=.004))
    if k>.5: 
        M_=[ell((-.215,.34,0),(.125,.125,.125),(.80,.05,.05)),cap((-.20,.32,0),(.02,.12,0),.080,.090,(.80,.05,.05)),ell((.085,.20,0),(.080,.095,.085),(.80,.05,.05)),cap((.03,.12,0),(.012,-.20,0),.080,.055,(.80,.05,.05)),box((0,0,.216),(.8,1.2,.20),.002,(.88,.08,.07),sub=1)]; L.append(G(M_,k=.05,tex=2,gl=.7,ss=.5,em=.12+.3*gl,fr=34,amp=.007)); L.append(G([cap((.010,-.24,0),(.0,-.72,0),.050,.045,(.97,.80,.35)),box((0,0,.214),(.8,1.2,.20),.002,(.97,.80,.35),sub=1)],gl=.7,ss=.5))
    return L
def mw_a(t,e): return patA(t,e,pat=dict(point=1,brow=.9,**Rh((.16,.88,.32)),lky=-.15),phy=dict(brow=.6,point=e.on(t,"phy1:look",.2),**Lh(seq(t,e,LD,("phy1:look",PT_)))))
def mw_b(t,e): k=ss(t,e.w("phy2")-.1,e.w("phy2")+.5); return studio(t,TF(cutbone(t,k,e.on(t,"phy2:red",.3)),Ry(.35*math.sin(t*.8)),(.04,.0,0)),(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.10,cz=1.85-.35*e.on(t,"phy2:red",.6),ax=-.02,ay=.10+.10*e.on(t,"phy2:red",.6),fov=2.45)
def mw_c(t,e):
    L=TF(cutbone(t,1,.6+.4*math.sin(t*9)),I3,(-.02,-.10,-.12)); o=v(-.15,.18,-.02); rn=np.random.default_rng(8)
    for i in range(30): u=(t*.75+i/30)%1; a=rn.uniform(0,6.283); r=.05+1.0*u*rn.uniform(.45,1.); L.append(rbc(o+v(r*.55*math.cos(a),r*.9*math.sin(a)+.02,.15+u*.75),.020+.030*u,tumble(t,i)))
    return studio(t,L,(.16,.05,.07),cx=.1*math.sin(t*.6),cy=.05,cz=1.75,ay=.03,fov=2.45)
def mw_d(t,e):
    r=e.on(t,"phy4:recycled",.4); p=v(0,.02,.55); L=[rbc(p,.17*(1-.98*r)+.002,Rx(1.05+.15*math.sin(t*1.3))@Rz(.3*math.sin(t)))]; 
    for i in range(7): a=t*1.2+i*.898; L.append(G([ell(p+v(.235*math.cos(a),.13*math.sin(a),.10*math.sin(a+1)),(.026,)*3,(.45,.92,1.))],em=1.*(1-r),gl=1.)) if r<.6 else 0
    if r>0: L+=[G([ell(p+(.10+.55*r)*v(math.cos(i*.785),math.sin(i*.785),.2),(.030*(1.1-r)+.004,)*3,(.35,1.,.5)) for i in range(8)],em=1.1*(1-.7*r))]
    return dict(T=t,scene=1,hs=0,flow=t*.55,cx=.25*math.sin(t*.6),cy=.05,cz=1.9,ax=0,ay=.03,fov=2.45,L=L)
def mw_z(t,e): return endduo(t,e,pat=dict(brow=1.,**Lh((-.36,.92,.28)),**Rh((.33,.92,.28))),pt="phy5",phy=dict(smile=1.5))
def mw_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"RED MARROW",(-.14,.36,.04),290,420,e.w("phy2:red"),x,74,LR,maxw=480); y=e.w("phy4")-.12
    if e.w("phy3")<=t<y: n=int(2e6*ss(t,e.w("phy3:two")-.3,e.w("phy3:cells"))); txt(c,t,f"{n:,}",350,150,e.w("phy3"),y,col=YEL); txt(c,t,"PER SECOND",460,92,e.w("phy3:every"),y)
    z=e.w("pat2")-.15; txt(c,t,"CARRIES OXYGEN",330,96,e.w("phy4:carries"),e.w("phy4:around"),col=LB); txt(c,t,"FOR ~4 MONTHS",330,104,e.w("phy4:around"),e.w("phy4:recycled")-.1,col=YEL); txt(c,t,"RECYCLED",330,116,e.w("phy4:recycled")-.1,z,col=LG)
S5(M,"marrow",mw_a,mw_b,mw_c,mw_d,mw_z,mw_o)
# ---------------------------------------------------------------- healedbone
def cast(h,x,z,yaw): a=hw(x,z,yaw,h); b=hw(x,z,yaw,(h[0]-.035,h[1]-.17,h[2]-.07)); return [G([cap(a+(b-a)*.12,b,.058,.066,(.96,.96,.94))],tex=2,gl=.15,fr=70,amp=.0015),G([cap(a+(b-a)*(.45+.0*i)+v(-.03+.03*i,.0,.062),a+(b-a)*(.62)+v(-.012+.03*i,-.0,.064),.006,.006,((.9,.1,.1),(.1,.4,.9),(.1,.7,.3))[i]) for i in range(3)])]
def hb2_a(t,e): k=.5+.5*math.sin(t*4); h=(-.40,1.16+.03*k,.14); return patA(t,e,pat=dict(smile=1.1,bang=.2,brow=.7,**Lh(h)),phy=dict(brow=.7,point=0),L=cast(h,-.40,.25,.18))
def brk(t,g,cal,rm=0.,hard=0.):
    """long bone with fracture gap g and callus size cal, rm remodelling"""
    L=femurbone(.95,gap=.030*g,tilt=.09*g) if g>.02 else femurbone(.95)
    if cal>.02: q=1-.93*rm; L.append(G([ell((0,0,0),(.036+.050*cal*q,.10+.05*cal,.036+.050*cal*q),lerpc((.62,.80,.92),(.93,.82,.60),hard)),ell((.02,.04,.01),(.030+.040*cal*q,.06,.030+.045*cal*q),lerpc((.62,.80,.92),(.93,.82,.60),hard)),ell((-.02,-.04,.01),(.030+.040*cal*q,.06,.030+.045*cal*q),lerpc((.62,.80,.92),(.93,.82,.60),hard))],k=.04,tex=2,gl=.4,ss=.5,fr=22,amp=.006*q))
    return L
def hb2_b(t,e): g=1-ss(t,e.w("phy2:body")-.2,e.w("phy2:body")+.5); c=ss(t,e.w("phy2:builds"),e.w("phy2:bone")); h=ss(t,e.w("phy2:new"),e.w("phy2$")); return studio(t,TF(brk(t,g,c,0,h),Ry(.4*math.sin(t*.8))),(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.03,cz=2.0-.55*c,ay=.02,fov=2.45)
def hb2_c(t,e): r=ss(t,e.w("phy3:slowly")-.2,e.w("phy3:end")+.2); return studio(t,TF(brk(t,0,1,r,1),Ry(.4*math.sin(t*.8))),(.05,.17,.20),cx=.1*math.sin(t*.6),cy=.03,cz=1.45+.6*r,ay=.02+.02*r,fov=2.45)
def hb2_d(t,e):
    j,l,r=e.w("phy4:jumping"),e.w("phy4:lifting"),e.w("phy4:running"); X=0.
    if t<l-.08: h=abs(math.sin((t-j+.35)*5.2)); P0=dict(x=0,yaw=.25,y=.24*h,smile=1.4,brow=.9,open=.3*h,bob=-.07*(1-h),hup=1,blink=blink(t,1),**Lh((-.36,.80+.30*h,.14)),**Rh((.36,.80+.30*h,.14))); L=[]; 
    elif t<r-.08: k=.5-.5*math.cos((t-l)*7); hl,hr=(-.34,.92+.42*k,.16),(.34,.92+.42*k,.16); P0=dict(x=0,yaw=.1,smile=1.,brow=.7,bang=.2,blink=blink(t,1),**Lh(hl),**Rh(hr)); L=dumb(hw(0,0,.1,hl)+v(0,0,.03),Ry(.1),.85)+dumb(hw(0,0,.1,hr)+v(0,0,.03),Ry(.1),.85)
    else: P0=runner(t,0,1.,0,smile=1.2,brow=.8); L=[]
    return dict(T=t,scene=5,C0=P0,L=L,cx=X+.05,cy=1.2,cz=3.9,ax=X+.05,ay=1.10,fov=2.25)
def hb2_z(t,e): h=(-.40,1.02,.16); return endduo(t,e,pat=dict(smile=.2+1.*e.on(t,"phy5:train",.2),brow=.8,**Lh(h)),L=cast(h,-.40,.25,.18),pt="phy5:train")
def hb2_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"CALLUS",(.06,.02,.05),850,620,e.w("phy2:callus")-.15,x,84,YEL); y=e.w("phy4")-.12; txt(c,t,"AS STRONG AS BEFORE",330,88,e.w("phy3:strong"),e.w("phy3:not")-.05,col=LG)
    j,l,r,z=e.w("phy4:jumping"),e.w("phy4:lifting"),e.w("phy4:running"),e.w("pat2")-.15; txt(c,t,"LOAD THEM",330,120,e.w("phy4:loading"),j-.1,col=YEL); txt(c,t,"JUMP",330,140,j-.1,l-.08,col=LG); txt(c,t,"LIFT",330,140,l-.08,r-.08,col=LG); txt(c,t,"RUN",330,140,r-.08,z,col=LG)
S5(M,"healedbone",hb2_a,hb2_b,hb2_c,hb2_d,hb2_z,hb2_o,stampy=380)
# ---------------------------------------------------------------- ringfinger
def tabhand(t,mid=1.,ring=0.,idx=0.,pink=0.,thumb=0.,ghost=0):
    J=handpose((.18-.62*idx,.18+1.35*mid,.18-.62*ring,.20-.62*pink),opp=.05,thumb=.1); 
    if thumb: J[0]=[J[0][0]]+[q+v(0,0,-.018*thumb*(i+1)) for i,q in enumerate(J[0][1:])]
    return J
TB=lambda:[G([box((0,-.030,.02),(.24,.022,.24),.012,(.62,.40,.20))],tex=6,gl=.5,dir=(1,0,0))]
SLV=lambda:[G([cap((0,-.20,.002),(0,-.95,.002),.050,.075,(.02,.36,.42)),tor((0,-.20,.002),.043,.010,(.02,.42,.48))],k=.01,gl=.15,ss=.2)]
def showhand(J,L0=[]): return TF([hand_skin(J,forearm=.55),nails(J)]+SLV()+L0,Ry(math.pi)@Rx(math.pi/2)@I3 if 0 else Rx(math.pi/2),(0,.045,-.10))
def RC(t,**k): return {**dict(cx=.06*math.sin(t*.7),cy=.44,cz=.60,ax=0,ay=.045,az=-.0,fov=2.45),**k}
def rg_a(t,e):
    m=e.on(t,"phy1:fold",.4) if t>1. else 1.*ss(t,.15,.5); m=max(m,ss(t,.10,.45)); w=e.w("phy1:lift"); a=e.w("pat1"); i=0; r=0.
    if t>w: r=.055*abs(math.sin(t*13))*(1+.4*math.sin(t*3))
    return studio(t,showhand(tabhand(t,m,r))+TB(),(.05,.15,.27),**RC(t))
def backarm(t,mid=0.,junct=0.,edc=0.,extra=0.,lift=(0,0,0,0)):
    J=handpose((.06-.4*lift[0],.06+1.3*mid,.06-.4*lift[2],.06-.4*lift[3]),opp=.1); L=[hand_skin(J,ghost=1,em=.10)]+hand_bones(J); b=lambda q,o=.0095:q+v(0,0,-o); org=[v(.006,-.045,-.016),v(.002,-.045,-.017),v(-.003,-.045,-.016),v(-.007,-.045,-.015)]
    L.append(muscle([v(.020,-.255,-.012),v(.012,-.19,-.022),v(.004,-.12,-.021),v(0,-.05,-.017)],.0165,(1.,.12,.08),peak=.40,tend=.35,em=.15+.55*edc))
    T=[]
    for i in range(4):
        f=J[i+1]; pts=[org[i],v(org[i][0]*1.2,.0,-.017),b(f[0]*v(.55,.5,1),.017),b(f[0],.0125),b(f[1],.0098),b(f[2],.0085)]; T.append(pts); L.append(G(chain(pts,.0032,.0026,(1.,.95,.80),n=3),k=.001,gl=.7,em=.20+.4*edc))
    if junct>0:
        cj=lerpc((.95,.85,.55),(1.,.25,.10),junct*mid)
        L.append(G([cap(T[i][2]*.35+T[i][3]*.65,T[i+1][2]*.42+T[i+1][3]*.58,.0030,.0030,cj) for i in range(3)],em=.9*junct))
    if extra>0:
        for i,s in((0,1),(3,-1)): f=J[i+1]; L.append(muscle([v(s*.027,-.175,-.012),v(s*.024,-.10,-.019),v(s*.017,-.03,-.019),v(f[0][0]*.62+s*.006,.045,-.018),b(f[0]+v(-s*.004,0,0),.014)],.0075,(.10,.85,.35),peak=.25,tend=.33,em=.25+.7*extra))
    return TF(L,Ry(math.pi))
def rg_b(t,e): q=e.on(t,"phy2:straightens",.3); l=.5*q*(.5+.5*math.sin(t*6)); return studio(t,TF(backarm(t,0,0,q,0,(l,l,l,l)),Ry(.25*math.sin(t*.8)),(0,.02,0)),(.05,.13,.27),cx=.05*math.sin(t*.6),cy=.03,cz=1.02,ay=-.035,fov=2.45)
def rg_c(t,e): j=e.on(t,"phy3:linked",.3); m=ss(t,e.w("phy3:fold")-.1,e.w("phy3:fold")+.4); return studio(t,TF(backarm(t,m,j,.0),Ry(.20*math.sin(t*.8)),(0,-.055,0)),(.13,.06,.10),cx=.04*math.sin(t*.6),cy=.05,cz=.66,ay=.0,fov=2.45)
def rg_d(t,e):
    w=e.w("phy4:still")-.12
    if t<w: return studio(t,TF(backarm(t,1.,.3,0,e.on(t,"phy4:extra",.3),(.5*abs(math.sin(t*5)),0,0,.5*abs(math.cos(t*5)))),Ry(.20*math.sin(t*.8)),(0,.0,0)),(.05,.17,.20),cx=.04*math.sin(t*.6),cy=.03,cz=.88,ay=-.02,fov=2.45)
    a=(t-w)*7; return studio(t,showhand(tabhand(t,1.,0,max(0,math.sin(a)),max(0,-math.sin(a))))+TB(),(.05,.17,.20),**RC(t))
def rg_z(t,e): return endduo(t,e,pt="phy5",pat=dict(brow=1.,lky=-.15,**Rh((.16,.98+.02*math.sin(t*9),.34)),**Lh((-.05,.86,.32))))
def rg_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"NOT BROKEN!",330,110,e.w("phy2")+.05,e.w("phy2:one")-.05,col=LG); txt(c,t,"1 MUSCLE, 4 FINGERS",330,92,e.w("phy2:one"),x,col=YEL); y=e.w("phy4")-.12; label(c,t,p,"LITTLE BANDS",(-.0,.020,.02),300,440,e.w("phy3:linked"),e.w("phy3:fold")-.05,66,YEL,maxw=470); txt(c,t,"IT HOLDS THE OTHERS",330,88,e.w("phy3:hold"),y,col=LR)
    w=e.w("phy4:still")-.12; txt(c,t,"EXTRA MUSCLE",340,104,e.w("phy4:extra"),w,col=LG); txt(c,t,"THESE STILL MOVE",340,96,w+.1,e.w("pat2")-.15,col=LG)
S5(M,"ringfinger",rg_a,rg_b,rg_c,rg_d,rg_z,rg_o,y=(1540,1580,1580,1580,1500),hook_end="phy1:now")
# ---------------------------------------------------------------- dizzy
def stars(t,c,al_=1.): return [G([ell(v(*c)+v(.21*math.cos(t*4+i*1.257),.03*math.sin(t*3+i),.21*math.sin(t*4+i*1.257)),(.026,)*3,(1.,.85,.15)) for i in range(5)],em=1.*al_)]
def dz_a(t,e):
    s=ss(t,.75,1.35); y=.18+(1-eo(t,0,1.3))*-16.; w=math.sin(t*5); return patA(t,e,pat=dict(yaw=y,hyaw=.24*s,roll=.13*w*s,bob=-.03,flx=-.05,frx=.05,brow=.9,bang=-.4,smile=-.4,lkx=.25*math.cos(t*9),lky=.2*math.sin(t*9),hroll=.15*math.sin(t*4),open=max(e.talk(t,"pat"),.4*(t<1.)),**Lh((-.44,.98+.10*w,.08)),**Rh((.42,.98-.10*w,.08))),phy=dict(brow=.7,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.30,1.05,.34))))),L=stars(t,(-.40,1.92,.25)) if t>.9 else [])
def canals(k=1.,col=(.55,.45,.90),ghost=0,em=0.):
    R0,r=.115,.022; A=[(Rx(0.)@Rz(.45),v(.055,.02,.075)),(Ry(.78)@Rx(math.pi/2),v(.02,.125,-.045)),(Ry(-.78)@Rx(math.pi/2),v(-.045,.125,.055))]; return [G([tor(c,R0,r,col,R)]+([ell(c+R@v(-R0*.7,0,-R0*.72),(.036,.034,.036),col)]),k=.02,gl=.8,ss=.5,ghost=ghost,em=em) for R,c in A]
def earmodel(t): cc,_=cochlea((.21,-.09,.05),.62); return canals()+[G([ell((.055,.0,.0),(.075,.06,.055),(.55,.45,.90)),ell((.11,-.03,.02),(.05,.045,.045),(.55,.45,.90))],k=.03,gl=.8,ss=.5)]+cc
def dz_b(t,e):
    z=ss(t,e.w("phy2:each")-.2,e.w("phy2:loops")); H=headghost(); s=.42; o=v(.02,-.03,.10); L=[H]+TF(earmodel(t),Ry(.6*math.sin(t*1.0)),o,s); return studio(t,L,(.05,.13,.27),cx=.02+.12*math.sin(t*.7)*(1-.6*z),cy=.05,cz=2.5-1.62*z,ax=.02*z,ay=-.10+.09*z,fov=2.45)
def dz_c(t,e):
    st=e.w("phy3:stop"); w0=e.w("phy3:spin"); W_=2.6; th=W_*max(0,min(t,st)-w0)-(.5*.15*W_ if t>st else 0); f=max(0,min(1,(t-w0)/.8)); TT=e.S["phy3"]["t1"]; ph=(W_*max(0,t-w0-.35)) if t<st else W_*(st-w0-.35)+W_*(1-math.exp(-(t-st)*.45))/.45; L=[]
    R0,r=.30,.075; L.append(G([tor((0,0,0),R0,r,(.60,.50,.95),Rx(math.pi/2))],ghost=1,em=.22,gl=.8,ss=.6)); L.append(G([tor(v(0,0,0)+Rz(-th)@v(R0*math.cos(i*math.pi/3),R0*math.sin(i*math.pi/3),0),r*1.06,.010,(1.,.75,.15),Rz(-th)@Rz(i*math.pi/3)) for i in range(6)],gl=.6,em=.15))
    for i in range(22): a=-ph+i*2*math.pi/22+.12*math.sin(i*5.); q=v((R0+.030*math.sin(i*3.7))*math.cos(a),(R0+.030*math.sin(i*3.7))*math.sin(a),.030*math.cos(i*2.9)); L.append(G([ell(q,(.018,)*3,(.35,.92,1.))],em=1.1))
    if t<st: q=[v(.44*math.cos(-u),.44*math.sin(-u),0) for u in np.linspace(-2.1,-1.0,9)]; L.append(G([cap(a,b,.012,.012,(1.,.75,.15)) for a,b in zip(q[:-2],q[1:-1])]+[cap(q[-2],q[-1],.034,.003,(1.,.75,.15))],em=.7))
    return studio(t,L,(.06,.07,.22),cx=.10*math.sin(t*.7),cy=.06,cz=1.95,ay=.02,fov=2.45)
def dz_d(t,e): return studio(t,stars(t,(0,1.93,.05)),(.13,.07,.24),floorn=1,floory=0,cx=.15*math.sin(t*1.3),cy=1.35,cz=3.0,ay=1.18,fov=2.35,croll=.16*math.sin(t*2.2),C0=dict(yaw=.0,roll=.10*math.sin(t*2.2+1),hroll=.12*math.sin(t*3.),lkx=.26*math.cos(t*8),lky=.2*math.sin(t*8),brow=1.,bang=-.4,smile=-.5,wide=.06,open=.25,blink=0,**Lh((-.40,.95+.06*math.sin(t*4),.15)),**Rh((.40,.95-.06*math.sin(t*4),.15))))
def dz_z(t,e): k=1-ss(t,e.w("pat2")+.2,e.w("pat2:sit")+.3); return endduo(t,e,pat=dict(roll=.06*math.sin(t*4)*k,brow=.8,**floorpose(k)),phy=dict(lky=-.15),pt="phy5:it",cam=dict(cz=4.5,cy=1.2,ay=1.02),L=stars(t,(-.40,1.90-.57*(1-k),.25),1-e.on(t,"phy5",.6)) if t<e.w("phy5")+.6 else [])
def dz_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"3 LOOPS",330,130,e.w("phy2:three"),x,col=YEL); txt(c,t,"FILLED WITH FLUID",440,84,e.w("phy2:filled"),x,col=LB); y=e.w("phy4")-.12; st=e.w("phy3:stop"); txt(c,t,"YOU SPIN",330,112,e.w("phy3:spin"),st,col=YEL); txt(c,t,"YOU STOP",330,104,st,y); txt(c,t,"THE FLUID DOESN'T",440,90,e.w("phy3:keeps"),y,col=LB)
    z=e.w("pat2")-.15; txt(c,t,"EARS: SPINNING!",330,96,e.w("phy4:ears"),z,col=LR); txt(c,t,"EYES: NOPE",440,96,e.w("phy4:eyes"),z,col=LG)
S5(M,"dizzy",dz_a,dz_b,dz_c,dz_d,dz_z,dz_o,y=(1500,1580,1580,1580,1640))
# ---------------------------------------------------------------- jaw
def chips(c,ry=0.): return TF([G([box((0,0,0),(.085,.115,.030),.028,(.95,.70,.05))],gl=.7),G([box((0,.02,.031),(.060,.050,.002),.002,(.85,.12,.08))],gl=.6),G([ell((-.02,.125,.01),(.045,.020,.012),(1.,.85,.35),Rz(.5)),ell((.03,.130,-.005),(.045,.020,.012),(1.,.85,.35),Rz(-.4))],gl=.4)],Ry(ry),c)
def jw_a(t,e):
    q=e.w("pat1"); cl=[w["t0"] for w in e.S["pat1"]["words"][:2]]; ch=.35*abs(math.sin(t*6)); h=(-.13,.92,.30); return patA(t,e,pat=dict(open=max(e.talk(t,"pat"),ch if t<e.w("phy1") else 0),wide=.06,bang=-.3,brow=.8,smile=-.2,hroll=.06*math.sin(t*6),**Lh(h),**Rh((.20,1.16,.24) if t<e.w("phy1") else (.24,.90,.28))),phy=dict(brow=.6),L=chips(hw(-.40,.25,.18,h)+v(.0,.05,.06),.18)+([G([ell(hw(-.40,.25,.18,(.24,1.34,.10)),(.05,.05,.05),(1.,.85,.15))],ghost=1,em=.9*max(math.exp(-abs(t-c_-.1)*9) for c_ in cl))] if t<2.2 else []))
def skull(op,t=0.,ds=0.,close=0,hot=0.):
    """side view, facing +x. op jaw opening 0..1; ds disc displacement"""
    L=[]; TM=v(-.055,-.115,.10); a=-.42*op; R=Rz(a); sl=v(.030*op,-.016*op,0); m=lambda x,y,z=0.:TM+sl+R@(v(x,y,z)-TM); W_=(.98,.96,.90)
    L.append(bones([ell((-.06,.10,0),(.29,.235,.19),BONE),ell((.12,.02,0),(.15,.15,.14),BONE),box((.17,-.115,0),(.065,.055,.075),.035,BONE),ell((.245,-.025,.055),(.045,.05,.04),BONE,sub=1),cap((.12,-.06,.12),(-.05,-.075,.145),.020,.018,BONE),ell((.265,-.09,0),(.03,.035,.02),BONE,sub=1),ell((-.055,-.100,.10),(.052,.030,.05),BONE,sub=1),ell((-.115,-.13,.10),(.028,.045,.03),BONE)],k=.035,ks=.012,fr=26,amp=.0012))
    J=[cap(m(-.055,-.135,.10),m(-.060,-.27,.10),.028,.034,BONE),ell(m(-.055,-.128,.10),(.032,.024,.036),BONE,R),cap(m(-.060,-.27,.10),m(.20,-.295,.035),.040,.036,BONE),cap(m(-.060,-.27,-.10),m(.20,-.295,-.035),.040,.036,BONE),cap(m(.20,-.295,.035),m(.20,-.295,-.035),.038,.038,BONE),cap(m(-.02,-.25,.10),m(.035,-.14,.10),.022,.014,BONE),cap(m(-.055,-.135,-.10),m(-.060,-.27,-.10),.028,.034,BONE)]
    L.append(bones(J,k=.025,fr=26,amp=.0010)); L.append(G([box((.205-.032*i-.006*(i>4),-.185+.002*i,.040+.010*i),(.0125,.022,.012),.007,W_) for i in range(6)],gl=.9)); L.append(G([box(m(.205-.032*i,-.238-.001*i,.036+.010*i),(.0125,.022,.012),.007,W_,R) for i in range(6)],gl=.9))
    d=m(-.055,-.104,.10)*.5+v(-.055,-.104,.10)*.5+v(.046*ds,-.010*ds,.018); L.append(G([ell(d,(.040,.0125,.040),lerpc((.15,.70,1.),(1.,.35,.1),hot),Rz(-.5*ds+a*.5))],gl=.9,em=.35+.5*hot)); return L
def jw_b(t,e): op=.5-.5*math.cos(t*5.0); L=skull(op,t); L.append(G([ell((.0,.03,0),(.33,.29,.23),SKIN),cap((.10,-.14,0),(.12,-.27-.07*op,0),.15,.12,SKIN),ell((.30,-.09,0),(.05,.045,.04),SKIN),cap((-.10,-.2,0),(-.14,-.9,0),.13,.16,SKIN)],k=.06,ghost=1,em=.10)); return studio(t,TF(L,Ry(-.25+.15*math.sin(t*.8)),(-.0,.06,0)),(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.05,cz=1.70,ay=-.01,fov=2.45)
def jw_c(t,e):
    s=e.w("phy3:slips"); pp=e.w("phy3:pops"); op=.5-.5*math.cos((t-e.w("phy3"))*2.4); ds=e.on(t,"phy3:slips",.4)*(1-ss(t,pp-.05,pp+.05)); hot=math.exp(-abs(t-pp)*(5 if t>pp else 25)); 
    if t>s: op=ss(t,pp-.25,pp+.3)*(1-ss(t,pp+.7,pp+1.3)) if t>pp-.3 else op*(1-ss(t,s,s+.3))
    z=ss(t,e.w("phy3")-.1,e.w("phy3:jaw")); L=skull(op,t,ds,1,hot); 
    if hot>.05: L.append(G([tor((-.03,-.10,.15),.05+.10*(1-hot),.005,(1.,.85,.15),Rx(math.pi/2))],em=1.4*hot))
    return studio(t,L,(.12,.06,.12),cx=-.03+.05*math.sin(t*.7),cy=-.08+.03,cz=1.55-.72*z,ax=-.03*z,ay=-.06-.07*z,fov=2.45)
def jw_d(t,e): ch=.22*abs(math.sin(t*4)); return studio(t,[],(.05,.17,.19),floorn=1,floory=0,cx=.2*math.sin(t*.6),cy=1.25,cz=3.35,ay=1.15,fov=2.35,C0=dict(yaw=.1,smile=.9,brow=.5,open=ch*(t<e.w("phy4:stop")),blink=blink(t,1),wide=.06,**Lh((-.10,1.20,.27)),**Rh((.14,1.20,.27))))
def jw_z(t,e): h=(-.13,.92,.30); s=e.on(t,"phy5:locks",.3); return endduo(t,e,pat=dict(open=max(e.talk(t,"pat"),.3*abs(math.sin(t*6))*(t>e.w("phy5"))*(1-s)),wide=.07,smile=1.-.7*s,bang=-.25*s,brow=.8,**Lh(h)),phy=dict(smile=1.3-1.*s),pt="phy5:locks",L=chips(hw(-.40,.25,.18,h)+v(.0,.05,.06),.18))
def jw_o(c,t,e,p):
    a=[w["t0"] for w in e.S["pat1"]["words"][:2]]; x=e.w("phy3")-.12; txt(c,t,"USUALLY HARMLESS",330,96,e.w("phy2:usually"),x,col=LG); txt(c,t,"VERY COMMON",440,96,e.w("phy2:very"),x,col=YEL); y=e.w("phy4")-.12; label(c,t,p,"DISC",(-.03,-.095,.14),790,560,e.w("phy3:disc")-.1,e.w("phy3:pops")-.1,88,LB); txt(c,t,"CLICK!",400,170,e.w("phy3:pops"),y,col=YEL)
    if t>e.w("phy4") and t<e.w("pat3")-.15: ticks(c,t,e,[("SOFTER FOOD","phy4:softer"),("LESS GUM","phy4:less"),("DON'T CLENCH","phy4:stop")],x=300)
M["jaw"]=dict(shots=[(0,jw_a,1500),("phy2-0.12",jw_b,1580),("phy3-0.12",jw_c,1580),("phy4-0.12",jw_d,1580),("pat3-0.15",jw_z,1500)],over=jw_o)
