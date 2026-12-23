from film import *
M={}
# ================================================================= back crack
def bc_a(t,e):
    k=spring(t,.12,20,6); tw=.75*k*(1-ss(t,.9,1.4)); s=e.on(t,"phy1",.2); wag=.06*math.sin(t*20)
    return duo(t,e,pat=dict(yaw=.15-tw,hyaw=.2+tw*.4,smile=1.4 if t<1.7 else .2,brow=.9,open=max(.2*(t<1.7),e.talk(t,"pat")),bang=-.2 if t>1.8 else 0,**Lh((-.24,.74,.10)),**Rh((.24,.74,.10))),phy=dict(point=s,**Lh(kf(t,(1.65,LD),(1.95,(-.34,.95,.38)),(3.2,(-.34,.95,.38))) if t<1.95 else (-.34+wag,.95,.38))),cam=punch(t,3.2,4.45))
def bc_b(t,e):
    o=e.on(t,"phy2",1.4); g=.012+.020*o; b=e.on(t,"phy2:bubble",.35); j=.002*math.sin(t*40)*(1-b)*o; L=[]
    for s in(-1,1):
        x=s*(g+j); L.append(bones([cap((x+s*.36,.0,0),(x+s*.11,0,0),.052,.056,BONE),ell((x+s*.075,0,0),(.070,.088,.088),BONE)],k=.05,fr=40,amp=.0012)); L.append(G([ell((x+s*.070,0,0),(.0735,.0895,.0895),CART),box((x+s*.16,0,0),(.095,.2,.2),.01,CART,sub=1)],gl=.8,ss=.5))
    if b>0: L.append(G([ell((0,.004,.0),(.016*b,.030*spring(t,e.w("phy2:bubble"),18,6),.030*b),(.85,.97,1.)),ell((.004,.047*b,.018),(.010*b,)*3,(.85,.97,1.)),ell((-.004,-.043*b,.022),(.008*b,)*3,(.85,.97,1.))],gl=1,em=.35))
    L.append(G([ell((0,0,0),(.115+g,.128,.128),(.35,.65,.95))],ghost=1,em=.16))
    return studio(t,L,(.05,.13,.27),cx=.12*math.sin(t*.5),cy=.05,cz=1.0-.12*ss(t,3.5,6),ay=.0,fov=2.5)
def bc_c(t,e):
    k=e.on(t,"phy3:before",.4); a=.5*math.sin(t*.8); m=t-e.w("phy3:manipulation"); pu=.012*math.exp(-max(0,m)*6)*math.sin(m*30) if m>0 else 0; aft=e.on(t,"phy3:manipulation",.5); L=[]
    glow=lambda:G([ell((s*.055,.060,-.040),(.014,.030,.016),(1,.75,.1)) for s in(-1,1)],em=1.1)
    L+=TF(pelvis()+[glow()],Ry(a),(0,.155+.0*k,0)); 
    if aft>0: L+=TF(pelvis()+[glow()],Ry(a),(pu,-.20-.35*(1-aft),0))
    return studio(t,L,(.10,.09,.26),cy=.02,cz=1.42,ay=-.01,fov=2.5)
def bc_d(t,e):
    r=e.on(t,"phy4:relaxing",1.0); L=TF(spine(9,.046),Ry(math.pi+.35*math.sin(t*.5)),(0,0,0)); R=Ry(.35*math.sin(t*.5)); c=tuple(a+(b-a)*r for a,b in zip((.95,.05,.03),(.72,.22,.18))); w=1.0-.22*r; q=.0015*math.sin(t*50)*(1-r)
    for s in(-1,1): L+=TF([muscle([(s*.050,-.26,.055),(s*(.066+q),0,.066),(s*.052,.26,.055)],.030*w,c,tend=.55,em=.12*(1-r))],R); n=[(s*.018,.24,.10),(s*.028,.12,.105),(s*.052,.02,.105),(s*.062,-.10,.098)]; L+=TF([nerve(n,.0040)]+[pulse(n,((t*(.9))+i*.33)%1,.0085,em=1.2) for i in range(3)],R)
    return studio(t,L,(.04,.16,.20),cy=.03,cz=1.42,ay=.02,fov=2.5)
def bc_e(t,e): return duo(t,e,pat=dict(brow=.8,**Lh(kf(t,(19.8,(-.33,.66,.08)),(20.1,(-.40,.92,.26))))),phy=dict(smile=1.3,point=0,**Lh(kf(t,(21.1,LD),(21.4,(-.42,.95,.26)),(23,(-.42,.95,.26)))),**Rh(kf(t,(21.1,RD),(21.4,(.42,.95,.26)),(23,(.42,.95,.26))))),cam=dict(cz=4.45-.2*ss(t,19.6,23.5)))
def bc_o(c,t,e,p):
    if p["scene"]!=4: return
    b=e.w("phy2:bubble")
    if t<e.w("phy3"): txt(c,t,"GAS BUBBLE",330,120,b); label(c,t,p,"JOINT FLUID",(.05,-.108,.06),540,1330,e.w("phy2:fluid"),size=60,col=LB)
    elif t<e.w("phy4"):
        txt(c,t,"BEFORE",300,96,e.w("phy3:before")-.3); txt(c,t,"AFTER",1010,96,e.w("phy3:after")); label(c,t,p,"PELVIC JOINT",(.055*math.cos(.5*math.sin(t*.8)),.215,-.04),880,300,e.w("phy3:joint"),size=42,col=YEL,maxw=300); txt(c,t,"SAME POSITION",1650,84,e.w("phy3:didn't"),col=LG); txt(c,t,"Tullberg et al., 1998 · 10 patients",1720,34,e.w("phy3:researchers"))
    else: txt(c,t,"MUSCLES TENSE",330,100,e.w("phy4")+.2,e.w("phy4:relaxing"),hi=1,hc=LR); txt(c,t,"MUSCLES RELAX",330,100,e.w("phy4:relaxing"),hi=1,hc=LG); txt(c,t,"for a while",420,60,e.w("phy4:while"))
M["backcrack"]=dict(shots=[(0,bc_a),("phy2-0.1",bc_b,1560),("phy3-0.12",bc_c,1545),("phy4-0.12",bc_d,1560),("pat2-0.15",bc_e)],over=bc_o,stampy=360)
# ================================================================= palmaris
def forearm(J,flex=0.,ghost=0,em=.12,tendon=0.,skin=True,inner=(),col=SKIN):
    """hand + forearm, forearm fixed vertical, hand flexed toward camera by flex"""
    W_=Rx(-flex); g=[]
    if skin:
        h=hand_skin(J,col,ghost,em,W=W_)
        if tendon>0: q=[W_@v(.0,-y,.0175+.0085*tendon*math.sin(math.pi*min(1,(y+.012)/.12))) for y in(-.010,.012,.04,.07,.10,.125)]; h.p+=[cap(a,b,.0058,.0058,col) for a,b in zip(q,q[1:])]
        g.append(h)
    return TF(g+list(inner),W_.T)
def pl_a(t,e): k=ss(t,.1,.6); return duo(t,e,pat=dict(lky=-.2,**Rh((.16,.98+.02*math.sin(t*9),.34)),**Lh((-.05,.86,.32)),hpitch=.12),phy=dict(point=1,**Lh((-.34,.93,.38))),cam=punch(t,3.2,4.2))
def pl_b(t,e):
    o=e.on(t,"phy1:little-0.45",.55); f=.75*e.on(t,"phy1:bend",.55); tn=e.on(t,"phy1:wrist",.4); J=handpose((.06,.10,.12,.10+.85*o),opp=o); hl=e.io(t,"pat1:what's","phy2",.3)
    L=forearm(J,f,tendon=tn); 
    if hl>0: q=[v(0,-y,.0290+.0065*math.sin(math.pi*min(1,y/.12))) for y in(.01,.04,.07,.10,.125)]; L.append(G([cap(a,b,.0046,.0046,(1,.80,.1)) for a,b in zip(q,q[1:])],em=.9*hl))
    return studio(t,L,(.05,.17,.24),cx=.12-.10*ss(t,1,5),cy=.02,cz=1.02-.16*e.on(t,"pat1",.6),ay=.045-.06*e.on(t,"pat1",.6),fov=2.55)
def pl_in(lift=0.,mv=None,gl=0.):
    q=[v(-.004,-.245,.012),v(-.004,-.19,.018),v(-.001,-.13,.020)]; T_=[v(-.001,-.135,.020),v(0,-.07,.018),v(0,-.01,.018),v(.0,.030,.018)]; m=muscle(q,.013,tend=.45,peak=.45); tn=G(chain(T_,.0032,.0036,(1,.86,.35)),k=.002,gl=.7,em=.25+gl); fan=G([cap((0,.028,.018),(x,.075,.016),.003,.0016,(1,.86,.35)) for x in(-.026,-.009,.009,.026)],k=.004,gl=.6,em=.2); return m,tn,fan
def pl_c(t,e):
    if t<e.w("phy2:but")-.05:
        J=handpose((.06,.10,.12,.95),opp=1.); J=handpose((.05,.06,.08,.1),opp=.2); L=forearm(J,0,ghost=1,em=.14)+hand_bones(J)+list(pl_in(gl=.25*math.sin(t*6)))
        return studio(t,L,(.05,.10,.28),cx=.25*math.sin(t*.5),cy=0,cz=1.0,ay=.035,fov=2.5)
    L=[]
    for i in range(5):
        a=spring(t,e.w("phy2:but")+i*.10,16,7); no=i==3; J=handpose((.05,.06,.08,.1),opp=.2); s=.72; gone=no and t>e.w("phy2:don't")-.1; m=pl_in(gl=.35); L+=TF(forearm(J,0,ghost=1,em=.30,col=(.95,.35,.30) if gone else SKIN)+([] if gone else list(m)),I3,((i-2)*.150*.66,.04-.6*(1-a)+(.035 if i%2 else 0),0),s*.80)
    return studio(t,L,(.12,.09,.26),cy=0,cz=1.12,ay=0,fov=2.45)
def pl_d(t,e):
    h=.30*spring(t,e.w("phy3:studies"),9,5); g=lambda x,c:G([cyl((x,-.16+h/2+.004,0),.065,h/2+.004,.012,c)],gl=.6); J=handpose((1.15,1.15,1.15,1.15),opp=.85,thumb=.3); L=[g(-.13,(.10,.62,.35)),g(.13,(.12,.45,.85))]
    for i,x in enumerate((-.13,.13)): L+=TF(forearm(J,0),Ry(.25*(1-2*i)),(x,h-.16+.17+.008*math.sin(t*9+i),0),.72)
    return studio(t,L,(.05,.17,.24),floorn=1,floory=-.17,cy=.15,cz=1.45,ay=.11,fov=2.4)
def pl_f(t,e):
    k=e.on(t,"phy4:spare",.8); r=e.on(t,"phy4:repair",.8); J=handpose((.05,.06,.08,.1),opp=.1); m,tn,fan=pl_in(gl=.4); A=J[2]; q0=A[0]+v(0,-.03,.010); q1=A[1]+v(0,.0,.009); fix=[G([cap(v(.010,-.06,.012),q0,.0032,.0032,TEN),cap(q1,A[3]+v(0,0,.006),.0030,.0026,TEN)],gl=.6)]
    of=v(.0,0,.10)*k*(1-r)+(((q0+q1)/2-v(0,-.052,.018))*r); sc=1-.55*r; c=v(0,-.052,.018); tn2=tn.tf(Rz(-.0*r),c-c*sc+of,sc)
    return studio(t,forearm(J,0,ghost=1,em=.14)+hand_bones(J)+fix+[m,tn2],(.05,.10,.28),cx=.30-.25*ss(t,14.6,18),cy=.02,cz=.98-.12*r,ay=.04+.0*r,fov=2.5)
def pl_g(t,e): return duo(t,e,pat=dict(brow=1,smile=.9,**Rh((.16,.98+.02*math.sin(t*9),.34)),**Lh((-.05,.86,.32))),phy=dict(smile=1.3,point=e.on(t,"phy5:tell",.2),**Lh(kf(t,(21,LD),(21.4,(-.34,.93,.38)),(24,(-.34,.93,.38))))),cam=dict(cz=4.4))
def pl_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy2")-.12: txt(c,t,"1. THUMB TO PINKY",300,72,1.3,hi=0); txt(c,t,"2. BEND WRIST",390,72,e.w("phy1:bend"),hi=0)
    elif t<e.w("phy2:but")-.05: txt(c,t,"PALMARIS LONGUS",330,104,e.w("phy2:palmaris")); label(c,t,p,"TENDON",(0,-.05,.02),830,1240,e.w("phy2:tendon"),size=58,col=YEL)
    elif t<e.w("phy3")-.12:
        txt(c,t,"~1 IN 5",330,140,e.w("phy2:one"),hi=2); txt(c,t,"DON'T HAVE IT",440,84,e.w("phy2:don't"))
        if t>e.w("phy2:don't"): mark(c,0,*proj(p,(.099,-.03,.05)),54,pp=pop(t,e.w("phy2:don't")))
        txt(c,t,"varies between populations",1700,36,e.w("phy2:one"))
    elif t<e.w("phy4")-.12: txt(c,t,"GRIP STRENGTH",330,104,e.w("phy3:studies")); txt(c,t,"NO DIFFERENCE",440,84,e.w("phy3:no")if 0 else e.w("phy3:difference"),col=LG); [words(c,[s],proj(p,(x,-.09,.07))[1],50,cx=proj(p,(x,-.2,.07))[0]) for s,x in(("WITH",-.13),("WITHOUT",.13))]
    else: txt(c,t,"SPARE PART",330,120,e.w("phy4:spare")); txt(c,t,"REPAIRS OTHER TENDONS",440,66,e.w("phy4:repair"),col=LG)
M["palmaris"]=dict(shots=[(0,pl_a),(1.15,pl_b,1560),("phy2-0.12",pl_c,1560),("phy2:but-0.05",pl_c,1560),("phy3-0.12",pl_d,1560),("phy4-0.12",pl_f,1560),("pat2-0.15",pl_g)],over=pl_o,hook_end=1.15)
# ================================================================= baby bones
def baby(t,e,**k): return dict(x=.02,z=.75,sc=.50,bob=-.43+.015*abs(math.sin(t*5)),flz=.42,frz=.42,flp=-1.2+.2*math.sin(t*6),frp=-1.2+.2*math.sin(t*7+1),kout=.7,open=.35+.3*max(0,math.sin(t*3)),smile=1.4,wide=.09,brow=.8,blink=blink(t,.5),hroll=.12*math.sin(t*2.4),lkx=-.2*math.cos(t),lky=.25,hpitch=-.25,**{**Lh((-.34,.62+.14*math.sin(t*7),.25)),**Rh((.34,.62+.14*math.sin(t*7+1.5),.25)),**k})
def bb_a(t,e): return duo(t,e,pat=dict(lkx=.10,lky=-.42,hpitch=.30,hyaw=.25,brow=1,bang=-.35,smile=-.3,point=1,**Rh((.25,.72,.36))),phy=dict(smile=1.2,lky=-.1),cam=punch(t,3.3,4.35),C2=baby(t,e))
def bb_b(t,e):
    a=spring(t,e.w("phy2")-.05,12,7); b=spring(t,e.w("phy2:you")-.1,12,7); L=TF(skeleton(baby=1.),Ry(.35*math.sin(t*.9)),(-.30,-1.2*(1-a),.25),.62)+TF(skeleton(),Ry(.35*math.sin(t*.9+.5)),(.30,-2.2*(1-b),0),.95)
    return studio(t,L,(.05,.18,.25),floorn=1,cy=.95,cz=4.0,ay=.74,fov=2.35)
def bb_c(t,e):
    f=ss(t,e.w("phy3:fused")-.1,e.w("phy3:fused")+.5); k=1-f if t<e.w("phy3:your") else 1.; f2=ss(t,e.w("phy3:plates")+.1,e.w("phy3$")+.25); g=.0045+.028*(k if t<e.w("phy3:your") else (ss(t,e.w("phy3:your"),e.w("phy3:started"))*(1-f2))); c=(.93,.86,.72)
    p=[ell((0,0,0),(.30,.30,.37),c),ell((0,-.02,0),(.262,.262,.332),(.35,.20,.18),sub=1),box((0,.2,.10),(g,.4,.26),.001,c,sub=1),box((0,.2,.10),(.4,.4,g),.001,c,Rx(.0),sub=1),box((-.18,.15,-.19),(.24,.4,g),.001,c,Ry(.45),sub=1),box((.18,.15,-.19),(.24,.4,g),.001,c,Ry(-.45),sub=1),box((0,.2,-.07),(g,.4,.12),.001,c,sub=1)]
    sku=G(p,k=.0,tex=2,gl=.35,ss=.3,fr=14,amp=.0015,ks=.012+.01*k); br=TF(brain(),I3,(0,-.03,0),.50)
    return studio(t,TF([sku]+br,Rx(.75)@Ry(.35*math.sin(t*.8)),(0,0,0)),(.13,.09,.24),cy=.08,cz=1.55,ay=0,fov=2.5)
def bb_d(t,e):
    k=ss(t,e.w("phy4:became")-.35,e.w("phy4:became")+.3); th=.004*math.exp(-abs(t-e.w("phy4:became")-.3)*8)*math.sin(t*60); p=[]; y=.17
    for i in range(5):
        s=1-.155*i; h=.040*s**.5; y-=h; p.append(box((th,y,-.012*i),(.105*s,h*.86,.045*s),.018*s,BONE,Rx(-.06*i)))
        for q in(-1,1): p.append(ell((q*(.105*s+.022*s),y,-.01-.012*i),(.050*s,h*.80,.034*s),BONE)); 
        y-=h*(.9+0)+.034*(1-k)-.012*k
    for i in range(4): p+=[ell((q*.052*(1-.15*i),.095-.058*i-.030*(1-k)*(i+1),.035-.012*i),(.010,.010,.05),BONE,sub=1) for q in(-1,1)]
    return studio(t,TF([bones(p,k=.004+.045*k,fr=45,amp=.001,ks=.01)],Ry(.4*math.sin(t*1.1)),(0,.05*(1-k)-.03,0)),(.05,.18,.25),cy=.03,cz=1.12,ay=-.02,fov=2.5)
def bb_e(t,e): return duo(t,e,pat=dict(brow=1,**Lh(kf(t,(18,LD),(18.3,(-.40,.92,.26)))),**Rh(kf(t,(18,RD),(18.3,(.36,.92,.26))))),phy=dict(smile=1.4),C2=baby(t,e),cam=dict(cz=4.35))
def bb_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy3")-.12:
        n=int(300*eo(t,e.w("phy2:three"),e.w("phy2:three")+.8)); 
        if n: words(c,["~"+str(n)],620,140,cx=290,hi=0); words(c,["BABY"],700,56,cx=290)
        if t>e.w("phy2:two"): words(c,["206"],300,140,cx=780,pop=pop(t,e.w("phy2:two")),hi=0,hc=LB); words(c,["YOU"],375,56,cx=780)
        txt(c,t,"bones and bone parts",1700,38,e.w("phy2:bones"))
    elif t<e.w("phy4")-.12:
        txt(c,t,"THEY FUSED",330,120,e.w("phy3:fused"),e.w("phy3:your"),hi=1,hc=LG); txt(c,t,"SKULL PLATES",330,110,e.w("phy3:your"),e.w("phy3:plates")+.45,hc=LB,hi=1); txt(c,t,"FUSED",330,130,e.w("phy3:plates")+.45,col=LG)
    else: txt(c,t,"SACRUM",330,120,e.w("phy4")+.2); txt(c,t,"5 BONES",450,96,e.w("phy4:five"),e.w("phy4:became"),hi=0); txt(c,t,"5 BECAME 1",450,96,e.w("phy4:became"),hi=2,hc=LG)
M["babybones"]=dict(shots=[(0,bb_a,1120),("phy2-0.12",bb_b,1560),("phy3-0.12",bb_c,1560),("phy4-0.12",bb_d,1560),("pat2-0.15",bb_e,1120)],over=bb_o)
# ================================================================= foot asleep
def fa_a(t,e):
    h=abs(math.sin(t*7)); return duo(t,e,pat=dict(yaw=.35,bob=.05*h,fry=.05*h*0+.0,flx=.0,fly=.26+.03*math.sin(t*14),flz=.26,flp=-.5+.3*math.sin(t*18),smile=-.8,brow=1,bang=-.5,open=max(.35*(t<1.5),e.talk(t,"pat")),**Lh((-.16,.52+.02*math.sin(t*14),.34)),**Rh((.36,.88+.05*math.sin(t*12),.24)),roll=.10*math.sin(t*7),lky=-.25,hpitch=.15),phy=dict(brow=.7),cam=punch(t,3.2,4.35))
NP=[(-.62,.045,.0),(-.42,-.030,.0),(-.20,-.045,.0),(-.04,-.03,.0)]
def fleg(t,e,ext=0.,ghost=1,num=0.):
    """seated leg from the side; ext 0..1 straightens the knee"""
    H_=v(-.60,.0,0); K=v(0,0.02,0); a=ext*1.0; A=K+.52*v(math.sin(a),-math.cos(a),0); f=v(math.cos(a),math.sin(a),0); u=v(math.sin(a),-math.cos(a),0); b=-f
    N=NP[:-1]+[tuple(K+b*.045+v(-.005,-.01,0)),tuple(K+u*.16+b*.038),tuple(K+u*.34+b*.034),tuple(A+b*.022-u*.02),tuple(A+u*.045+f*.0),tuple(A+u*.052+f*.13)]
    c=tuple(x+(y-x)*num for x,y in zip(SKIN,(.42,.55,.80))); return H_,K,A,f,u,N,[sk(H_,K,A,f,ghost=ghost,em=.13)]+legbones(H_,K,A,f)+([G([ell(A+f*.05+u*.04,(.12,.06,.06),(.25,.45,.95),al(f)@np.array([[0,1,0],[1,0,0],[0,0,1.]]))],ghost=1,em=.45*num)] if num>.02 else [])
def fa_b(t,e):
    num=e.on(t,"phy3:numb",.5); sq=e.on(t,"phy2:squeeze",.4); H_,K,A,f,u,N,L=fleg(t,e,0,num=num); L.append(seat((-.42,-.125,0),(.28,.030,.17))); L.append(seat((-.60,-.36,.0),(.025,.21,.14))); L.append(seat((-.20,-.36,.0),(.025,.21,.14)))
    L.append(nerve(N,.0085)); ar=[v(*q)+v(.0,.020,.022) for q in N]; L.append(G(chain(ar[:6],.0065,.005,ART),k=.003,gl=.7))
    P_=v(-.19,-.052,.0); 
    if sq>0: q=1+.2*math.sin(t*8); L.append(G([ell(P_+v(0,.0,.03),(.045*q*sq,.026*q*sq,.04),(1,.10,.05))],ghost=1,em=.75)); L+=[arrow3((x,-.27-.02*math.sin(t*8),.18),(x,-.165-.02*math.sin(t*8),.18),.010,(1,.15,.1)) for x in(-.25,-.14)] if t<e.w("phy3") else []
    sc=e.on(t,"phy3",.3)
    for i in range(5):
        x=1-((t*.42+i/5)%1); blocked=sq>.5 and x<.40
        if not blocked: q=pathpt(N,x)+v(0,.012*math.sin(t*40+i*9)*sc,.012*math.cos(t*33+i)*sc); 
        if not blocked and (sc<.5 or math.sin(t*17+i*2.7)>-.2) and t<e.w("phy3:numb")+.3: L.append(G([ell(q,(.017,)*3,(1,.95,.5))],em=1.5))
    return studio(t,L,(.06,.13,.25),cx=-.10+.14*math.sin(t*.5),cy=-.02,cz=2.1,ax=-.17,ay=-.18,fov=2.6)
def fa_c(t,e):
    x=e.on(t,"phy4",.8); w=e.on(t,"phy4:wakes",.4); H_,K,A,f,u,N,L=fleg(t,e,.55*x+.05*math.sin(t*9)*w,num=1-w); L.append(seat((-.42,-.125-.0,0),(.28,.030,.17))); L.append(seat((-.60,-.36,.0),(.025,.21,.14))); L.append(seat((-.20,-.36,.0),(.025,.21,.14))); L.append(nerve(N,.0085,em=.12+.5*w))
    if w>0:
        for i in range(9): L.append(pulse(N,1-((t*1.5+i/9)%1),.016,em=1.6))
        if t>e.w("phy4:pins")-1.2:
            for i in range(14): r=np.random.default_rng(int(t*12)*31+i); d=r.normal(size=3); d/=np.linalg.norm(d); c=A+f*r.uniform(-.02,.17)+u*.035; L.append(G([cap(c+d*.055,c+d*.105,.0045,.0012,(1,.9,.25))],em=1.6))
    return studio(t,L,(.16,.10,.22),cx=-.05,cy=-.02,cz=2.35-.35*e.on(t,"phy4:pins",.8),ax=-.10+.14*e.on(t,"phy4:pins",.8),ay=-.14,fov=2.6)
def fa_d(t,e): return duo(t,e,pat=dict(brow=.8,smile=.6),phy=dict(point=e.on(t,"phy5:checked-0.3",.2),**Lh(kf(t,(21.0,LD),(21.5,(-.34,.93,.38)),(24,(-.34,.93,.38))))),cam=dict(cz=4.4))
def fa_o(c,t,e,p):
    if p["scene"]!=4: return
    if t<e.w("phy4")-.12:
        label(c,t,p,"NERVE",(-.33,-.04,.01),330,420,e.w("phy2:nerve"),e.w("phy3:numb"),size=64,col=YEL); label(c,t,p,"BLOOD SUPPLY",(-.02,-.10,.02),760,520,e.w("phy2:blood"),e.w("phy3:numb"),size=54,col=LR); txt(c,t,"PRESSURE",1400,72,e.w("phy2:squeeze"),e.w("phy3"),col=LR,cx=330); txt(c,t,"SCRAMBLED SIGNALS",330,80,e.w("phy3:scrambled"),e.w("phy3:numb"),hi=0) if 0 else None; txt(c,t,"NUMB",340,150,e.w("phy3:numb"),col=LB)
    else: txt(c,t,"NERVE WAKES UP",330,100,e.w("phy4:wakes"),e.w("phy4:pins"),hi=0); txt(c,t,"PINS & NEEDLES",330,110,e.w("phy4:pins"),col=YEL)
M["footasleep"]=dict(shots=[(0,fa_a,1620),("phy2-0.12",fa_b,1570),("phy4-0.12",fa_c,1570),("pat2-0.15",fa_d)],over=fa_o)
