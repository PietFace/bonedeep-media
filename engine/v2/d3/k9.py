from h import *
M={}
# ---------------------------------------------------------------- kidneys
KID=(.62,.16,.13)
def kidney(s=1,cut=0): 
    L=[G([ell((0,.050,0),(.062,.070,.045),KID),ell((s*.006,-.045,0),(.060,.068,.045),KID),ell((-s*.062,.0,0),(.030,.045,.06),KID,sub=1)],k=.05,gl=.8,ss=.4,ks=.02)]
    if cut: L=[G([ell((0,.050,0),(.062,.070,.045),KID),ell((s*.006,-.045,0),(.060,.068,.045),KID),ell((-s*.062,.0,0),(.030,.045,.06),KID,sub=1),box((0,0,.10),(.2,.2,.092),.004,(.86,.42,.36),sub=1)],k=.05,gl=.7,ss=.5,ks=.006)]
    return L
def kidsys(t,fl=1.):
    L=[]
    for s in(-1,1): 
        L+=TF(kidney(s),Rz(-s*.18),(s*.115,.10-(.012 if s<0 else 0),0),.92); a=[v(s*.012,.115,0),v(s*.045,.115,.0),v(s*.085,.105,.0)]; b=[v(s*.012,.085,.012),v(s*.045,.085,.012),v(s*.085,.090,.010)]; u=[v(s*.080,.075,.0),v(s*.055,-.02,.0),v(s*.050,-.16,.0),v(s*.030,-.27,.0)]
        L+=[G(chain(a,.010,col=(.90,.08,.06),n=3),gl=.6),G(chain(b,.011,col=(.15,.25,.80),n=3),gl=.6),G(chain(u,.0070,col=(1.,.80,.25),n=4),gl=.6)]
        if fl>0: L+=[pulse(u,(t*.5+i/3+.15*s)%1,.011,(1.,.90,.3),em=.9*fl,n=4) for i in range(3)]+[pulse(a,(t*1.4+i/2)%1,.015,(1.,.35,.25),em=.8*fl,n=3) for i in range(2)]
    L+=[G([cap((-.012,.36,0),(-.012,-.13,0),.019,.017,(.90,.08,.06)),cap((-.012,-.13,0),(-.07,-.24,0),.014,.012,(.90,.08,.06)),cap((-.012,-.13,0),(.055,-.24,0),.014,.012,(.90,.08,.06))],k=.01,gl=.6),G([cap((.022,.36,.0),(.022,-.13,.0),.020,.018,(.15,.25,.80))],gl=.6),G([ell((0,-.31,.01),(.070,.058,.055),(1.,.72,.30))],gl=.8,ss=.6)]; return L
def kd_a(t,e): w=math.sin(t*9); return patA(t,e,pat=dict(flx=.075,frx=-.075,bob=-.05+.012*abs(w),roll=.07*w,bend=.10,hup=1,kout=-.1,bang=-.4,smile=-.6,wide=.09,brow=.9,**Lh((-.07,.66,.24)),**Rh((.07,.66,.24))),phy=dict(point=e.on(t,"phy1",.2),smile=1.3,**Lh(seq(t,e,LD,("phy1",PT_)))))
def kd_b(t,e): return studio(t,TF(kidsys(t),Ry(.25*math.sin(t*.8)),(0,-.02,0),1.35)+[G([box((0,.10,0),(.25,.40,.15),.11,SKIN),cap((-.26,.46,0),(.26,.46,0),.085,.085,SKIN),cap((0,.5,0),(0,.75,0),.075,.07,SKIN),box((0,-.40,0),(.24,.16,.14),.10,SKIN)]+[cap((s*.33,.45,0),(s*.40,-.35,0),.075,.058,SKIN) for s in(-1,1)],k=.06,ghost=1,em=.09)],(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.06,cz=2.05,ay=-.03,fov=2.45)
def tub(t,f):
    W_=(.96,.97,.99); L=[G([box((0,.20,0),(.52,.17,.27),.10,W_),box((0,.36,0),(.455,.27,.215),.09,W_,sub=1)],gl=.9,ks=.03),G([tor((0,.0,0),.01,.001,W_)]) if 0 else None,G([ell((x,.03,z),(.035,.035,.035),(.85,.70,.30)) for x in(-.38,.38) for z in(-.18,.18)],gl=1.),G([cap((-.62,.0,0),(-.62,.62,0),.018,.018,(.85,.70,.30)),cap((-.62,.62,0),(-.42,.62,0),.018,.018,(.85,.70,.30)),cap((-.42,.62,0),(-.42,.56,0),.020,.022,(.85,.70,.30))],k=.02,gl=1.)]
    y=.12+.215*f; L.append(G([box((0,(y+.09)/2,0),(.445,(y-.09)/2,.205),.05,(.98,.86,.35))],gl=1.,em=.12,ss=.5)); L.append(G([cap((-.42,.56,0),(-.42,y,0),.017,.022,(.98,.88,.40))],gl=1.,em=.2)); L.append(G([ell((-.42+.05*math.cos(i*2.+t*6),y+.01,.05*math.sin(i*2.+t*6)),(.022,.014,.022),(1.,.96,.75)) for i in range(5)],gl=.8))
    if f>=.99: L.append(G([cap((x,.375,.275),(x+.01,.12-.05*math.sin(t*3+x*9),.300),.020,.012,(.98,.88,.40)) for x in(-.25,-.05,.18,.33)],k=.02,gl=1.,em=.2)); L.append(G([ell((.03,.008,.42),(.44,.010,.16),(.98,.88,.40))],gl=1.,em=.1))
    return [g for g in L if g]
def kd_b2(t,e): f=ss(t,e.w("phy2:more")-.2,e.w("phy2:bathtub")+.2); return studio(t,tub(t,f),(.05,.15,.26),floorn=1,floory=0,cx=.4*math.sin(t*.7),cy=1.0,cz=2.95,ax=-.03,ay=.30,fov=2.4)
def kd_c(t,e):
    L=TF(kidney(1,1),I3,(.10,.02,0),2.5); I_=[v(-.62,.20,.05),v(-.25,.16,.05),v(.02,.10,.05),v(.18,.10,.04)]; O=[v(.18,.0,.04),v(.02,-.02,.06),v(-.25,-.06,.06),v(-.62,-.08,.06)]; U=[v(.14,-.04,.04),v(-.02,-.14,.06),v(-.08,-.30,.06),v(-.09,-.62,.06)]
    L+=[G([ell((.10+.105*math.cos(a),.02+.125*math.sin(a),.022),(.034,.030,.014),(.72,.20,.17)) for a in np.linspace(-1.9,1.9,7)],gl=.7),G(chain(I_[:3],.036,col=(.90,.08,.06),n=4),ghost=1,em=.35),G(chain(O[1:],.040,col=(.20,.35,.95),n=4),ghost=1,em=.35),G(chain(U[1:],.028,col=(1.,.80,.25),n=4),ghost=1,em=.35)]
    L+=[pulse(I_,(t*.55+i/9)%1,.021,(1.,.30,.22),em=.7) for i in range(9)]+[pulse(O,(t*.55+i/9)%1,.021,(.45,.75,1.),em=.8) for i in range(9)]+[pulse(U,(t*.30)%1,.022,(1.,.88,.25),em=.9)]; return studio(t,L,(.05,.13,.27),cx=-.05+.12*math.sin(t*.7),cy=.02,cz=1.75,ax=-.06,ay=-.05,fov=2.45)
def kd_d(t,e): 
    f=.96*ss(t,e.w("phy4")-.1,e.w("phy4")+.7); g=.045*ss(t,e.w("phy4:two")-.2,e.w("phy4:pee")); r=e.on(t,"phy4:recycled",.4); L=tube(-.20,f,lerpc((.98,.86,.35),(.20,.85,.45),r),h=.42,r=.12)+tube(.20,g,(1.,.80,.15),h=.42,r=.12)
    if r>0: L+=[G([cap(v(-.20,.0,.13)+.10*v(math.cos(a),math.sin(a),0),v(-.20,.0,.13)+.10*v(math.cos(a+.2),math.sin(a+.2),0),.013,.013,(1,1,1)) for a in np.arange(t*3+o,t*3+o+1.8,.2)]+[cap(v(-.20,.0,.13)+.10*v(math.cos(t*3+o+1.95),math.sin(t*3+o+1.95),0),v(-.20,0,.13)+.10*v(math.cos(t*3+o+2.4),math.sin(t*3+o+2.4),0),.032,.004,(1,1,1))],em=.8*r) for o in(0,math.pi)]
    return studio(t,L,(.05,.17,.20),cx=.12*math.sin(t*.7),cy=.12,cz=2.15,ay=.05,fov=2.45)
def kd_z(t,e): w=math.sin(t*11); return endduo(t,e,pat=dict(flx=.075,frx=-.075,bob=-.05+.02*abs(w),roll=.06*w,smile=.6,**Lh((-.07,.66,.24)),**Rh((.07,.66,.24))),phy=dict(smile=1.4),pt="phy5:now")
def kd_o(c,t,e,p):
    x=e.w("phy2:more")-.12; txt(c,t,"180 LITERS",330,130,e.w("phy2:one"),e.w("phy3")-.12,col=YEL); txt(c,t,"EVERY DAY",450,90,e.w("phy2:day"),e.w("phy3")-.12); label(c,t,p,"KIDNEYS",(.155,.11,.05),850,560,e.w("phy2")+.1,e.w("phy2:one")-.1,70)
    y=e.w("phy4")-.12; label(c,t,p,"BLOOD IN",(-.42,.18,.08),260,560,e.w("phy3")+.05,y,62,LR); label(c,t,p,"BACK TO YOUR BLOOD",(-.42,-.07,.09),290,1270,e.w("phy3:straight"),y,62,LB,maxw=480); label(c,t,p,"PEE",(-.09,-.42,.08),760,1400,e.w("phy3:almost"),y,66,YEL)
    z=e.w("pat2")-.15; txt(c,t,"FILTERED",330,70,e.w("phy4"),z,cx=285,maxw=430); txt(c,t,"180 L",420,96,e.w("phy4"),z,cx=285); txt(c,t,"PEE",330,70,e.w("phy4:one"),z,cx=795); txt(c,t,"1-2 L",420,96,e.w("phy4:two")-.1,z,col=YEL,cx=795)
S5(M,"kidneys",kd_a,kd_b,kd_c,kd_d,kd_z,kd_o,extra=(("phy2:more-0.12",kd_b2,1580),))
# ---------------------------------------------------------------- steps
def walk(t,X,sp=.62,**k): return runner(t,X,sp,0.,2.6,**k)
def wph(t,e,X,**k): return dict(x=X,z=-.25,yaw=-.45,smile=1.,open=e.talk(t,"phy")*.9,brow=.5+.3*e.talk(t,"phy"),blink=blink(t,2),hyaw=-.1,**{**Rh(RD),**Lh(LD),**k})
def st_a(t,e):
    s=ss(t,e.w("phy1")-.5,e.w("phy1")); a=e.w("phy1")-.2; X=.75*min(t,a)-1.6; pat=walk(t,X,.62*(1-s),open=e.talk(t,"pat"),smile=.8-.9*s,brow=.8,bang=.2*(1-s)); return dict(T=t,scene=5,C0=pat,C1=wph(t,e,X+.95+.25*(1-s),point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.36,.92,.38))))),cx=X+.42,cy=1.2,cz=3.4+.9*eo(t,0,.4),ax=X+.42,ay=1.05,fov=2.25,croll=.04*math.exp(-t*5)*math.sin(t*30))
def st_b(t,e):
    m=e.on(t,"phy2:marketing",.3); a=t*2.2; L=[G([cyl((0,0,0),.30,.055,.030,(.85,.87,.90),Rx(math.pi/2)),cyl((0,.33,0),.045,.030,.012,(.85,.87,.90),Rx(math.pi/2)),tor((0,.42,0),.055,.012,(.85,.87,.90),Rx(math.pi/2))],k=.01,gl=1.),G([cyl((0,0,.052),.255,.008,.004,(.97,.95,.88),Rx(math.pi/2))],gl=.3),G([box((.215*math.sin(i*math.pi/10),.215*math.cos(i*math.pi/10),.063),(.004,.020 if i%5==0 else .012,.003),.001,(.08,.08,.1),Rz(-i*math.pi/10)) for i in range(20)],gl=.3),G([cap((0,0,.075),v(0,0,.075)+Rz(-a)@v(0,.17,0),.010,.005,(.9,.08,.06)),ell((0,0,.075),(.022,.022,.016),(.08,.08,.1))],gl=.7)]
    return studio(t,TF(L,Ry(.45*math.sin(t*1.1))@Rx(-.08),(0,-.06,0),1.15),(.14,.07,.10) if m>.5 else (.05,.13,.27),cx=.1*math.sin(t*.6),cy=.05,cz=1.75,ay=.03,fov=2.45)
def st_c(t,e):
    H_=(.03,.36,.47,.48); s=e.w("phy3:found")-.2; L=[bar3(-.45+.30*i,h_*1.35*spring(t,s+.18*i,10,6),(.10,.80,.40) if i==2 else (.12,.62,.85),r=.105,em=.22*(i==2)*e.on(t,"phy3:seven",.3)) for i,h_ in enumerate(H_)]; return studio(t,L,(.05,.15,.24),floorn=1,floory=0,cx=.3*math.sin(t*.5),cy=.80,cz=2.45,ay=.37,fov=2.4)
def st_d(t,e): X=.75*(t-10)-1.; return dict(T=t,scene=5,C0=walk(t,X,.62,open=.15,smile=1.3,brow=.8),cx=X+.05,cy=1.2,cz=3.9,ax=X+.05,ay=1.10,fov=2.25)
def st_z(t,e): p=endduo(t,e,pat=dict(fly=.10*max(0,math.sin(t*9))*(t>e.w("phy5:every")),fry=.10*max(0,-math.sin(t*9))*(t>e.w("phy5:every")),bob=.02*abs(math.sin(t*9))*(t>e.w("phy5:every")),smile=1.2),pt="phy5:every"); p.update(scene=5); return p
def st_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"JAPAN, 1960s",330,110,e.w("phy2:japanese"),e.w("phy2:marketing")-.05,col=YEL); 
    if e.w("phy2")<=t<x: a,b=proj(p,(0,-.12,.09)); txt(c,t,"10,000",b+30,70,e.w("phy2")+.1,x,cx=a,col=(1,.35,.3),maxw=300)
    y=e.w("phy4")-.12; txt(c,t,"HEALTH BENEFIT",330,90,e.w("phy3"),y); 
    for i,s in enumerate(("2,000","4,000","7,000","10,000")):
        if e.w("phy3")<=t<y: a,b=proj(p,(-.45+.30*i,-.05,.1)); txt(c,t,s,b+48,50,e.w("phy3:found")-.2+.18*i,y,cx=a,col=LG if i==2 and t>e.w("phy3:seven") else WH,maxw=230)
    txt(c,t,"AROUND 7,000",440,100,e.w("phy3:seven"),y,col=LG)
    a,b=e.w("phy4:two"),e.w("pat2")-.15
    if a<=t<b: n=int(2000+2000*ss(t,a+.3,e.w("phy4:four")+.3)); txt(c,t,f"{n:,}",370,170,a,b,col=YEL); txt(c,t,"STEPS A DAY",470,76,a,b)
S5(M,"steps",st_a,st_b,st_c,st_d,st_z,st_o,stampy=350)
# ---------------------------------------------------------------- necktest
def nk_a(t,e):
    a=e.w("pat1:left"); r=e.w("pat1:right"); y=seq(t,e,0.,(.05,-1.15),(1.0,1.15),(2.3,0.),(3.2,-1.15),(4.4,1.1)); y=y if t<a-.3 else seq(t,e,1.1,(a-.2,-1.25),(r-.2,.45)); s=.06*math.sin(t*20)*(t>r); return duo(t,e,pat=dict(yaw=.0,hyaw=y+s,lkx=.25*np.sign(y)*min(1,abs(y)),brow=.8,bang=-.3*(t>r),smile=.6-1.*(t>r)),phy=dict(point=1,**Lh((-.34,.90,.38))),cam=punch(t,2.9,4.2))
def nbust(y,hl=0.,pitch=0.):
    L,hp=bust(yaw=y,pitch=pitch); o=[]
    for i,g in enumerate(L): o.append(recol(g,lerpc(BONE,(1.,.70,.05),hl),.55*hl) if i in(8,9) else g)
    return o
def nk_b(t,e): h=e.on(t,"phy2:two",.3); y=.95*math.sin(t*2.1); L=[g for i,g in enumerate(nbust(y,h)) if i<=16]; return studio(t,TF(L,Ry(math.pi+.35)),(.05,.13,.27),cx=.08*math.sin(t*.6),cy=.10,cz=1.35-.35*h,ay=.03+.02*h,fov=2.45)
def nk_c(t,e):
    y=.70*math.sin((t-e.w("phy3:spins"))*3.) if t>e.w("phy3:spins") else .10*math.sin(t*2); pg=e.on(t,"phy3:peg",.3); B=lambda p,**k:bones(p,**{**dict(k=.03,fr=22,amp=.0014),**k})
    ax=[cyl((0,-.13,0),.135,.060,.030,BONE),ell((-.17,-.10,-.03),(.085,.035,.08),BONE),ell((.17,-.10,-.03),(.085,.035,.08),BONE),cap((-.12,-.12,-.10),(0,-.13,-.24),.036,.036,BONE),cap((.12,-.12,-.10),(0,-.13,-.24),.036,.036,BONE),cap((0,-.13,-.22),(0,-.16,-.33),.042,.034,BONE)]
    L=[B(ax),bones([cap((0,-.10,.075),(0,.115,.070),.050,.044,lerpc(BONE,(1.,.70,.05),pg)),ell((0,.13,.068),(.040,.040,.040),lerpc(BONE,(1.,.70,.05),pg))],k=.02,fr=22,amp=.0012,em=.35*pg)]
    c=v(0,0,.072); at=[tor((0,.03,-.045),.185,.032,BONE),ell((-.185,.03,-.03),(.070,.045,.095),BONE),ell((.185,.03,-.03),(.070,.045,.095),BONE),cap((-.20,.03,-.03),(-.335,.02,-.04),.036,.026,BONE),cap((.20,.03,-.03),(.335,.02,-.04),.036,.026,BONE),ell((0,.03,.145),(.05,.036,.026),BONE)]; g=B(at); R=Ry(y); g=g.tf(R,c-R@c); L.append(g)
    a=e.on(t,"phy3:spins",.3); 
    if a>0: s=1 if math.cos((t-e.w("phy3:spins"))*3.)>0 else -1; q=[v(.30*math.sin(u*s),.21,.30*math.cos(u*s)) for u in np.linspace(-.7,.7,9)]; L.append(G([cap(x_,z_,.013,.013,(.25,1.,.5)) for x_,z_ in zip(q[:-2],q[1:-1])]+[cap(q[-2],q[-1],.034,.003,(.25,1.,.5))],em=.8*a))
    return studio(t,L,(.05,.17,.20),cx=.15*math.sin(t*.7),cy=.62,cz=1.35,ay=-.03,fov=2.45)
def nk_d(t,e):
    y=-1.25*ss(t,e.w("phy4:adults"),e.w("phy4:seventy")+.3)*(1-.12*e.on(t,"phy4:less",.5)); L=[]; q=[v(.62*math.sin(u),1.02,.62*math.cos(u)+.05) for u in np.linspace(0,-1.22,15)]; f=min(1,abs(y)/1.22); n=int(14*f); L.append(G([cap(a,b,.016,.016,(.25,1.,.5)) for a,b in zip(q[:n+1],q[1:n+1])],em=.8)) if n>0 else 0
    L.append(G([cap(v(0,1.0,.05)+.52*v(math.sin(u),0,math.cos(u)),v(0,1.0,.05)+.60*v(math.sin(u),0,math.cos(u)),.007,.007,(1,1,1)) for u in np.linspace(-1.571,1.571,19)],em=.5)); return studio(t,L,(.05,.13,.27),floorn=1,floory=0,cx=.0,cy=3.5,cz=1.55,ax=0,ay=1.0,az=.12,fov=2.45,C0=dict(hyaw=y,blink=blink(t,1),smile=.8,brow=.6,lkx=0))
def nk_z(t,e): return endduo(t,e,pt="phy5",pat=dict(hyaw=.24 if t>e.w("phy5")+.3 else .24-1.4*math.sin((t-e.w("pat2"))*2.2),brow=1.,smile=1.1))
def nk_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"ABOUT HALF",330,110,e.w("phy2:half"),e.w("phy2:two")-.05,col=YEL); txt(c,t,"JUST 2 BONES",330,110,e.w("phy2:two"),x,col=YEL); y=e.w("phy4")-.12; label(c,t,p,"RING",(-.05,.03,.24),240,480,e.w("phy3:ring"),y,84); label(c,t,p,"PEG",(0,.16,.09),800,430,e.w("phy3:peg"),y,84,YEL)
    txt(c,t,"70 DEGREES OR MORE",340,96,e.w("phy4:seventy"),e.w("phy4:less")-.1,col=LG); txt(c,t,"LESS WITH AGE",340,100,e.w("phy4:less")-.1,e.w("pat2")-.15)
S5(M,"necktest",nk_a,nk_b,nk_c,nk_d,nk_z,nk_o,hook_end="phy1:is")
# ---------------------------------------------------------------- growl
def gr_a(t,e): g=math.exp(-t*.9)*math.sin(t*34)*(t<2.2); return patA(t,e,pat=dict(lky=-.35*(t<1.6),hpitch=.25*(t<1.6),brow=1,bang=-.3,smile=-.2,x=-.40+.01*g,**Lh((-.13,.80,.25)),**Rh((.13,.80,.25))),phy=dict(brow=.9,smile=1.2,point=e.on(t,"phy1:that",.2),**Lh(seq(t,e,LD,("phy1:that",(-.34,.80,.40))))),L=[G([tor(hw(-.40,.25,.18,(0,.86,.20)),.06+.30*((t*1.6+i/3)%1),.007,(1.,.80,.15),Ry(.18)@Rx(math.pi/2))],em=1.2*(1-(t*1.6+i/3)%1)) for i in range(3)] if t<1.9 else [])
def gutpipe(t,food=1.,sp=.62,air=0.):
    L=[]; N=34; WL=.62; C_=[-1.55+WL*(q+(t*sp)%1.) for q in range(6)]; f=lambda x:.150-.095*max(math.exp(-((x-c)/.075)**2) for c in C_); X=np.linspace(-1.1,1.1,N); L.append(G([cap((a,0,0),(b,0,0),f(a),f(b),(.98,.55,.52)) for a,b in zip(X,X[1:])],k=.01,ghost=1,em=.20,ss=.6)); L.append(G([tor((x,0,0),f(x)+.002,.008,(.92,.35,.32),Rz(math.pi/2)) for x in X[::2]],gl=.6,em=.1))
    for j,c in enumerate(C_):
        c+=.24
        if abs(c)>1.: continue
        if food: L.append(G([ell((c+dx,dy,dz),(.080,.075,.075),col) for dx,dy,dz,col in((0,0,0,(.95,.60,.15)),(.08,.03,.03,(.30,.70,.15)),(.05,-.04,-.02,(.85,.20,.10)))],k=.03,gl=.6))
        if air: L.append(G([ell((c+.12*math.sin(i*2.3+t*3),.07*math.cos(i*1.7+t*4),.06*math.sin(i*3.1)),(.024+.010*(i%3),)*3,(.65,.92,1.)) for i in range(8)],gl=1.,em=.4))
    return TF(L,I3,(0,0,0),.92)
def gr_b(t,e): return studio(t,TF(gutpipe(t),Rz(.28)@Ry(-.25)),(.12,.06,.10),cx=.12*math.sin(t*.7),cy=.06,cz=1.75,ay=0,fov=2.45)
def gr_c(t,e):
    w=e.w("phy3:sweep"); L=torso(t); u=((t-w+.3)*.55)%1 if t>w-.3 else -1; pts=[]
    for i in range(5): y=-.085-.028*i; s=.066; pts+=[v(-s if i%2 else s,y,.04+.012*(i%2)),v(s if i%2 else -s,y-.006,.05)]
    P_=[v(.06,.0,.05),v(.03,-.04,.05)]+pts
    if u>=0: L+=[pulse(P_,max(0,u-.03*j),.024-.003*j,(.40,1.,.65),em=1.2,n=3) for j in range(4)]
    n=e.on(t,"phy3:ninety",.3); L+=TF(clock3((0,0,0),1.5*ss(t,e.w("phy3:every")-.1,e.w("phy3$")),1.0),I3,(.0,.17+.6*(1-n),.20)) if n>0 else []
    return studio(t,L,(.05,.14,.25),cx=.12*math.sin(t*.6),cy=.05,cz=1.60,ay=.06,fov=2.5)
def gr_d(t,e): L=gutpipe(t,0,.8,1); g=e.on(t,"phy4:hear",.2); L+=[G([tor((0,0,0),.20+.55*((t*1.5+i/3)%1),.010,(1.,.85,.2),Rx(math.pi/2))],em=1.3*g*(1-(t*1.5+i/3)%1)) for i in range(3)] if g>0 else []; return studio(t,TF(L,Rz(.28)@Ry(-.25)),(.06,.09,.24),cx=.12*math.sin(t*.7),cy=.06,cz=1.85,ay=0,fov=2.45)
def gr_z(t,e): return endduo(t,e,pat=dict(lky=-.2*(t<e.w("phy5")),smile=.9,**Lh((-.13,.80,.25))),phy=dict(smile=1.4),pt="phy5:cleaning")
def gr_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"SQUEEZE, SQUEEZE",340,100,e.w("phy2:squeezes"),x,col=YEL); y=e.w("phy4")-.12; txt(c,t,"CLEANING WAVES",330,100,e.w("phy3:waves")-.2,e.w("phy3:roughly")-.05,col=LG); txt(c,t,"EVERY ~90 MIN",330,104,e.w("phy3:roughly"),y,col=YEL); txt(c,t,"AIR + FLUID",340,110,e.w("phy4:air"),e.w("phy4:growl")-.05,col=LB); txt(c,t,"GROWL!",400,170,e.w("phy4:growl"),e.w("pat2")-.15,col=YEL)
S5(M,"growl",gr_a,gr_b,gr_c,gr_d,gr_z,gr_o)
# ---------------------------------------------------------------- frozen shoulder
SHELF=lambda x,y,z:[G([box((x,y,z),(.30,.018,.13),.008,(.62,.40,.20))],tex=6,gl=.4,dir=(1,0,0)),G([cyl((x-.15,y+.085,z),.050,.066,.010,(.90,.25,.20)),cyl((x,y+.075,z),.045,.056,.010,(.20,.65,.90))],gl=.8),G([box((x+.15,y+.09,z),(.05,.07,.04),.008,(.95,.80,.20))],gl=.4)]
def fz_a(t,e): k=.5+.5*math.sin(t*2.6); s=.012*math.sin(t*34)*(k>.6); return patA(t,e,pat=dict(x=-.36,yaw=-.15,hyaw=.0 if t<e.w("phy1") else .5,lkx=-.2 if t<e.w("phy1") else .25,lky=.25*(t<e.w("phy1")),bang=-.4,smile=-.9,roll=-.05,**Lh((-.40+s,.98+.13*k,.16)),**Rh((-.05,1.05,.20))),phy=dict(brow=.6,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))),L=SHELF(-.74,1.58,.12)+[G([ell(hw(-.36,.25,-.15,(-.17,1.08,.02)),(.10,.10,.09),(1.,.10,.05))],ghost=1,em=.35+.15*math.sin(t*9))])
def fz_b(t,e): a=1.15+1.05*math.sin(t*2.2); return studio(t,TF(shoulder(el=a,rot=.2*math.sin(t*2),cap_=1.+.4*math.sin(t*5)*e.on(t,"phy2:capsule",.2),tight=0,upr=max(0,a-.5)*.33),Ry(.2*math.sin(t*.8)),(-.02,.0,0)),(.05,.13,.27),cx=.08*math.sin(t*.8),cy=-.02,cz=1.6,ax=.04,ay=-.07,fov=2.45)
def fz_c(t,e): k=ss(t,e.w("phy3:irritated")-.2,e.w("phy3:tight")+.2); A=1-.80*k; a=(1.15+1.05*math.sin(t*2.2))*A+.42*k; a+=.010*math.sin(t*40)*k; return studio(t,TF(shoulder(el=a,rot=0,cap_=1.+.5*k,tight=k,upr=max(0,a-.5)*.33),Ry(.2*math.sin(t*.8)),(-.02,.0,0)),(.05+.10*k,.13-.06*k,.27-.17*k),cx=.08*math.sin(t*.8),cy=-.02,cz=1.6,ax=.04,ay=-.07,fov=2.45)
def fz_d(t,e): k=ss(t,e.w("phy4:better")-.2,e.w("phy4:years")+.2); a=.42+1.9*k; return studio(t,TF(shoulder(el=a,rot=0,cap_=1.5-.5*k,tight=1-k,upr=max(0,a-.5)*.33),Ry(.2*math.sin(t*.8)),(-.02,.0,0)),(.15-.10*k,.07+.10*k,.10+.09*k),cx=.08*math.sin(t*.8),cy=-.02,cz=1.6,ax=.04,ay=-.07,fov=2.45)
def fz_z(t,e): return endduo(t,e,pat=dict(brow=1.,bang=-.4 if t<e.w("phy5:don't") else -.1,smile=-.5 if t<e.w("phy5") else .5,**Rh((-.05,1.05,.20))),pt="phy5:get")
def fz_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"CAPSULE",(.03,-.03,.07),830,1330,e.w("phy2:flexible"),x,72,LB); y=e.w("phy4")-.12; txt(c,t,"THICK AND TIGHT",340,104,e.w("phy3:thick"),y,col=LR); m=e.w("phy4:usually")-.1; txt(c,t,"MOSTLY 40 TO 60",330,100,e.w("phy4:forty"),m,col=YEL)
    if m<=t<e.w("pat2")-.15:
        n=ss(t,e.w("phy4:better"),e.w("phy4:years")+.2); txt(c,t,"USUALLY GETS BETTER",330,86,m,e.w("pat2")-.15,col=LG); txt(c,t,"IT TAKES 1 TO 3 YEARS",430,80,e.w("phy4:one"),e.w("pat2")-.15,col=YEL)
S5(M,"frozen",fz_a,fz_b,fz_c,fz_d,fz_z,fz_o)
