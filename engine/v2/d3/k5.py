from h import *
M={}
# ---------------------------------------------------------------- lungs
def tree(k=1.,dep=6,t=0.):
    o=[];tips=[]; rnd=np.random.default_rng(5)
    def rec(p,d,l,r,n):
        q=p+d*l*min(1,max(0,k*dep-(dep-n)+1)); 
        if k*dep-(dep-n)+1<=0.02: return
        o.append(cap(p,q,r,r*.8,(.93,.80,.74))); 
        if n==0: tips.append(q); return
        s=np.cross(d,rnd.normal(0,1,3)); s/=np.linalg.norm(s); a=.62+.12*rnd.random()
        for g in(-1,1): e_=d*math.cos(a)+s*g*math.sin(a); rec(q,e_,l*.78,r*.74,n-1)
    top=v(0,.42,0); c=v(0,.16,0); o.append(cap(top,c,.026,.024,(.93,.80,.74)))
    for s in(-1,1): rec(c,v(s*.80,-.60,0)/1.,.115,.018,dep-1)
    return o,tips
def lungs3(t,k=1.,al_=1.,br=0.):
    o,tp=tree(k,6,t); L=[G(o[i:i+24],k=.006,gl=.5,ss=.4) for i in range(0,len(o),24)]
    if al_>0:
        for j in range(0,len(tp),12): L.append(G([ell(p+d,(.021*al_*(1+.2*br),)*3,(.98,.50,.52)) for p in tp[j:j+12] for d in(v(0,0,0),v(.016,-.010,.008),v(-.012,-.014,-.006))],k=.004,gl=.6,ss=.6))
    return L
def lu_a(t,e): 
    b=math.sin(t*6.5); h=(-.10,1.12,.20); return patA(t,e,pat=dict(open=max(e.talk(t,"pat"),.25+.2*b),bob=.018*b,bang=-.3,smile=-.2,wide=.06,**Lh(h)),phy=dict(point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))))
def lu_b(t,e):
    k=ss(t,e.w("phy2")-.2,e.w("phy2:millions")); a=e.on(t,"phy2:tiny-0.4",.5); br=.5+.5*math.sin(t*2.4); g=G([box((0,.12,0),(.175,.23,.11),.09,SKIN),cap((-.16,.34,0),(.16,.34,0),.065,.065,SKIN),cap((0,.36,0),(0,.60,0),.055,.05,SKIN),box((0,-.16,0),(.16,.12,.10),.08,SKIN)]+[cap((s*.21,.33,0),(s*.26,-.30,0),.055,.045,SKIN) for s in(-1,1)],k=.05,ghost=1,em=.10)
    z=1.75-.85*ss(t,e.w("phy2:hundreds"),e.w("phy2$")); return studio(t,TF(lungs3(t,k,a,br),Ry(.35*math.sin(t*.8)),(0,.05,0),1.12)+[g],(.05,.13,.28),cx=.12*math.sin(t)+.10*(1.75-z),cy=.12,cz=z,ax=.10*(1.75-z),ay=.13-.08*(1.75-z),fov=2.4)
def court():
    W_=(.96,.97,.98); l=lambda x,z,a,b:box((x,.008,z),(a,.0035,b),.001,W_); return [G([box((0,-.03,0),(1.0,.034,1.55),.01,(.10,.30,.52))],gl=.3),G([box((0,.003,0),(.55,.003,1.19),.001,(.10,.48,.30))],gl=.3),G([l(0,1.19,.55,.010),l(0,-1.19,.55,.010),l(.55,0,.010,1.19),l(-.55,0,.010,1.19),l(.41,0,.008,1.19),l(-.41,0,.008,1.19),l(0,.64,.41,.008),l(0,-.64,.41,.008),l(0,0,.008,.64)],gl=.3),G([cap((-.62,0,0),(-.62,.12,0),.012,.012,(.1,.1,.12)),cap((.62,0,0),(.62,.12,0),.012,.012,(.1,.1,.12)),box((0,.108,0),(.62,.009,.004),.002,W_)]+[box((x,.055,0),(.0015,.05,.0015),.0005,(.8,.82,.85)) for x in np.linspace(-.58,.58,24)]+[box((0,y,0),(.62,.0015,.0015),.0005,(.8,.82,.85)) for y in(.025,.05,.075)],gl=.3)]
def lu_c(t,e):
    k=ss(t,e.w("phy3")+.1,e.w("phy3:half")+.1); L=court(); L.append(G([box((0,.022,.04+.575*k),(.55*min(1,k*2.2)+.01,.008,.575*k+.01),.006,(.98,.45,.48))],tex=2,gl=.6,ss=.6,fr=22,amp=.006))
    if k<.6: L+=TF(lungs3(t,1.,1.),Ry(t),(0,.42*(1-k*1.6)+.18,.15),.8*(1-k*1.5))
    a=.35*math.sin(t*.4); return studio(t,L,(.06,.16,.30),floorn=0,cx=2.0*math.sin(a),cy=2.3,cz=3.3*math.cos(a),ax=0,ay=.02,az=.10,fov=2.35)
def lu_d(t,e):
    L=[]; br=.5+.5*math.sin(t*2.2); r=.205+.018*br; c=v(-.03,.06,0); L.append(G([ell(c,(r,r,r),(1.,.62,.62)),ell(c+v(.24,.11,-.10),(.15,.15,.15),(1.,.62,.62)),ell(c+v(-.23,.14,-.12),(.15,.15,.15),(1.,.62,.62)),cap(c+v(0,.18,0),c+v(.02,.62,0),.075,.09,(1.,.72,.68))],k=.03,ghost=1,em=.16,ss=.6))
    q=[c+(r+.032)*v(math.cos(a),math.sin(a),.25*math.sin(2*a)+.18) for a in np.linspace(math.pi*1.02,math.pi*2.02,15)]; P_=[v(-.75,c[1]+.02,.05)]+q+[v(.75,c[1]+.02,.05)]; L.append(G(chain(P_,.040,col=(.85,.30,.30),n=2),ghost=1,em=.20))
    for i in range(9):
        u=(t*.16+i/9)%1; p=pathpt(P_,u,2); ox=ss(u,.35,.65); L.append(G([cyl(p,.030,.009,.009,lerpc((.35,.10,.45),(1.,.10,.06),ox),Rz(1.+t+i)@Rx(.9))],gl=.6,ss=.5,em=.15))
    for i in range(14):
        u=(t*.45+i*.377)%1; a=math.pi*(1.15+.7*((i*.618)%1)); d=v(math.cos(a),math.sin(a),.2); p=c+v(.02,.5,0)*(1-min(1,u*2))+d*(.04+.18*max(0,u*2-1)*1.05); L.append(G([ell(p,(.013,)*3,(.45,.92,1.))],em=1.3))
    return studio(t,L,(.16,.07,.12),cx=.12*math.sin(t*.7),cy=.06,cz=1.40,ay=.02,fov=2.45)
def lu_z(t,e): return endduo(t,e,pat=dict(open=max(e.talk(t,"pat"),.12+.1*math.sin(t*6)),bob=.012*math.sin(t*6),smile=.4+.8*e.on(t,"phy5:keep",.3)))
def lu_o(c,t,e,p):
    a,b=e.w("phy2")-.05,e.w("phy3")-.12
    txt(c,t,"~480 MILLION",330,110,e.w("phy2:hundreds"),b,col=YEL); txt(c,t,"AIR SACS",440,92,e.w("phy2:tiny"),b)
    txt(c,t,"AROUND HALF",330,104,e.w("phy3:around"),e.w("phy4")-.12); txt(c,t,"A TENNIS COURT",440,96,e.w("phy3:half"),e.w("phy4")-.12,col=YEL)
    x=e.w("pat2")-.15; label(c,t,p,"OXYGEN",(0,.30,.05),250,420,e.w("phy4:oxygen"),x,66,LB); label(c,t,p,"BLOOD",(.12,-.17,.14),820,1230,e.w("phy4:blood"),x,66,LR)
S5(M,"lungs",lu_a,lu_b,lu_c,lu_d,lu_z,lu_o)
# ---------------------------------------------------------------- stretch
def sr_a(t,e):
    k=kf(t,(0,.70),(.9,.92),(1.8,.70),(2.6,.92),(3.4,.6)); b=ss(t,e.w("phy1")-.1,e.w("phy1")+.4); k*=1-b*.9; return patA(t,e,3.4,4.5,pat=dict(x=-.52+.12*b,yaw=1.05-.6*b,lkx=0,hyaw=-.6*k,brow=.6,bang=.3*(1-b),smile=-.3,**bend_(k,t)),phy=dict(x=.55,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.30,.93,.40))))))
def bend_(k,t): 
    from k2 import bendpose; return bendpose(k,t)
def sr_b(t,e): return studio(t,crowd(t,e.w("phy2")-.05),(.05,.13,.28),**CROWD(t))
def sr_c(t,e):
    a=.62*spring(t,e.w("phy3")-.05,10,6); b=.597*spring(t,e.w("phy3:stretching"),10,6); c=.62-.425*ss(t,e.w("phy3:strength"),e.w("phy3:lot")); d=spring(t,e.w("phy3:strength")-.1,10,6); L=[bar3(-.34,a,(.55,.60,.70)),bar3(0,b,(1.,.70,.10)),bar3(.34,c*d,(.10,.80,.40),em=.15)]
    return studio(t,L,(.05,.15,.24),floorn=1,floory=0,cx=.35*math.sin(t*.5),cy=.75,cz=2.1,ay=.33,fov=2.4)
def sr_d(t,e):
    k=.5+.5*math.sin((t-e.w("phy4"))*1.7-1.5); L,*_=bodyside(1.05+.85*k,.6,t,lerpc((.95,.10,.06),(.40,.80,.40),k)); return studio(t,L,(.05,.18,.18),floorn=1,cx=.25-.2*math.sin(t*.4),cy=.75,cz=2.75,ax=.18,ay=.52,fov=2.5)
def sr_z(t,e):
    h=seq(t,e,LD,("phy5:strength",(-.36,.98,.24))); u=e.on(t,"phy5:strength",.3); h=v(*h)+v(0,.14*u*max(0,math.sin((t-e.w("phy5:strength"))*5)),0); L=[dumb_(hw(-.40,.25,.10,h)+v(0,.0,.03),.95*u)] if u>.1 else []; return endduo(t,e,pat=dict(yaw=.10,**Lh(tuple(h))),pt="phy5:year",L=sum(L,[]))
def dumb_(p,k): return dumb(p,Ry(.1),.75*k)
def sr_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"26,000+ PEOPLE",330,108,e.w("phy2:twenty-six"),x,col=YEL); txt(c,t,"25 TRIALS",440,92,e.w("phy2:pooled"),x)
    y=e.w("phy4")-.12; q=y if t<e.w("phy3:prevent") else y
    if t>=e.w("phy3")-.05 and t<y:
        for X_,s,r,cc in((-.34,"NOTHING","phy3",WH),(0,"STRETCHING","phy3:stretching",YEL),(.34,"STRENGTH","phy3:strength",LG)):
            a,b=proj(p,(X_,-.05,.12)); txt(c,t,s,min(1400,b+48),50,e.w(r),y,col=cc,cx=a,maxw=290)
        txt(c,t,"INJURIES",640,64,e.w("phy3")+.2,y)
        a,b=proj(p,(.34,.24,.1)); txt(c,t,"LESS THAN 1/3",b-20,56,e.w("phy3:lot")-.1,y,col=LG,cx=min(a,860),maxw=330)
    txt(c,t,"MORE FLEXIBLE",360,104,e.w("phy4:flexible")-.2,e.w("pat2")-.15,col=LG)
S5(M,"stretch",sr_a,sr_b,sr_c,sr_d,sr_z,sr_o,stampy=430)
# ---------------------------------------------------------------- floortest
def ft_k(t,e): return kf(t,(0,1.),(.35,1.),(1.4,0.),(e.w("phy1:stand")-.1,0.),(e.w("phy1:using")+.3,.52),(e.w("phy1$")+.2,.42))
FC=dict(cy=1.15,cz=4.7,ay=.93)
def ft_a(t,e):
    k=ft_k(t,e); w=.05*math.sin(t*9)*(k>.2)*(k<.8); return duo(t,e,pat=dict(brow=.8,bang=.2,smile=-.2,roll=w,**floorpose(k)),phy=dict(point=1,**Lh((-.34,.86,.38))),cam={**punch(t,3.6,4.6),"cy":1.15,"ay":.93})
def ft_b(t,e):
    h=e.on(t,"phy2:hand",.25); n=e.on(t,"phy2:knee",.25); w=e.on(t,"phy2:wobble",.2); q=floorpose(.30+.12*n); q.update(**Lh((-.36,.12*h+.5*(1-h),.10))); 
    if n>.2: q.update(flz=-.28*n,fly=.02,flp=.9*n)
    return duo(t,e,pat=dict(brow=.8,bang=.3,smile=-.4,roll=.10*h+.12*w*math.sin(t*16),**q),phy=dict(point=1,**Lh((-.34,.86,.38))),cam=FC)
def ft_c(t,e):
    k=.5-.5*math.cos((t-e.w("phy3")+.1)*2.3); return studio(t,[],(.05,.14,.27),floorn=1,floory=0,cx=.4*math.sin(t*.5),cy=1.1,cz=4.0,ax=0,ay=1.02,fov=2.35,C0=dict(yaw=.35,brow=.7,bang=.2,smile=.4,blink=blink(t,1),**floorpose(k)))
def ft_d(t,e): h=e.on(t,"phy4:higher",.8); return studio(t,crowd(t,e.w("phy4")-.05,col=lambda i:lerpc((.95,.50,.12),(.15,.80,.42),h*(1 if (i*5)%9>2 else .15))),(.05,.12,.26),**CROWD(t))
def ft_z(t,e): return endduo(t,e,pt="phy5:what's",pat=dict(**Lh((-.42,1.15,.10)),**Rh((.42,1.15,.10))) if t<e.w("pat2$")+.2 else {})
def ft_o(c,t,e,p):
    x=e.w("phy3")-.12
    if e.w("phy2")-.1<=t<x:
        s=10-(t>e.w("phy2:hand"))-(t>e.w("phy2:knee"))-.5*(t>e.w("phy2:half")); a=max([e.w(r) for r in("phy2","phy2:hand","phy2:knee","phy2:half") if t>=e.w(r)-.1] or [0]); txt(c,t,f"{s:g}",430,230,a-.05,x,cx=640,col=LG if s==10 else YEL if s>8 else LR); txt(c,t,"POINTS",510,60,e.w("phy2"),x,cx=640)
        for i,(q,r) in enumerate((("HAND  -1","phy2:hand"),("KNEE  -1","phy2:knee"),("WOBBLE  -0.5","phy2:wobble"))): txt(c,t,q,400+i*84,60,e.w(r),x,col=WH,cx=225,maxw=360)
    if t<e.w("phy4")-.12: ticks(c,t,e,[("STRENGTH","phy3:strength"),("BALANCE","phy3:balance"),("FLEXIBILITY","phy3:flexibility")])
    txt(c,t,"4,282 ADULTS",330,108,e.w("phy4:four"),e.w("phy4:link"),col=YEL); txt(c,t,"HIGHER SCORE, LONGER LIFE",440,70,e.w("phy4:higher"),e.w("phy4:link")); txt(c,t,"A LINK, NOT PROOF",360,92,e.w("phy4:link"),e.w("pat2")-.15,col=YEL)
S5(M,"floortest",ft_a,ft_b,ft_c,ft_d,ft_z,ft_o,y=(1640,1640,1620,1580,1500),hook_end="phy1:stand")
# ---------------------------------------------------------------- goosebumps
def hairblock(t,k,n=3,cold=0.,fur=0.,W=.46):
    """skin cut-away; k hair erection 0..1"""
    L=[G([box((0,-.05,0),(W,.05,.16),.012,(.95,.66,.52))]+[ell((x,-.008,.06),(.085,.045*k+.002,.085),(.95,.66,.52)) for x in (np.linspace(-W*.62,W*.62,n) if n>1 else (-.05,))],k=.035,gl=.3,ss=.7),G([box((0,-.20,0),(W,.10,.16),.008,(.98,.80,.72))],gl=.3,ss=.6),G([box((0,-.36,0),(W,.06,.16),.01,(.98,.80,.35))],tex=2,gl=.4,fr=22,amp=.010)]
    for i,x in enumerate(np.linspace(-W*.62,W*.62,n) if n>1 else (-.05,)):
        a=-.75*(1-k)-.02; d=v(math.sin(-a),math.cos(a),0); r=v(x-.03,-.255,.165)+v(.0,0,0); s0=r+(v(x,.0,.12)-r); base=v(x+.0,-.01+.035*k,.155); rt=base-d*.25; j=v(.004*math.sin(t*30+i),0,0)*cold
        L.append(G([cap(rt,base+d*.012,.030,.024,(.90,.55,.45))],gl=.4,ss=.4,ghost=0)); L.append(G([ell(rt,(.034,.030,.03),(.80,.35,.30))],gl=.4)); L.append(G([cap(rt+v(0,0,.02),base+v(0,0,.012),.011,.011,(.30,.14,.05)),cap(base,base+d*.17+j,.012,.009,(.30,.14,.05)),cap(base+d*.17+j,base+d*.34+j*2+v(.02,-.005,0),.009,.003,(.30,.14,.05))],k=.004,gl=.7))
        L.append(muscle([base-d*.19+v(.012,0,.008),(base-d*.13+v(x+.13,-.035,.165))/2+v(.0,-.012,.005),v(x+.135,-.030,.160)],.016+.012*k,(.95,.08,.06),tend=.45,em=.15+.5*k))
    return L
def go_a(t,e): s=.012*math.sin(t*45)*(t<e.w("phy1")); return patA(t,e,pat=dict(x=-.40+s,bang=-.4,smile=-.7,wide=.09,hroll=.03*math.sin(t*40),bob=-.03,**XARM),phy=dict(point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))),bgtint=0) if 0 else patA(t,e,pat=dict(x=-.40+s,bang=-.4,smile=-.7,wide=.09,hroll=.03*math.sin(t*40),bob=-.03,**XARM),phy=dict(point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",PT_)))))
def go_b(t,e): k=e.on(t,"phy2:pulls",.4); return studio(t,hairblock(t,k*.9,1,0,W=.30),(.05,.13,.27),cx=.15*math.sin(t*.7),cy=.05,cz=1.42-.10*ss(t,e.w("phy2"),e.w("phy2$")),ay=-.03,fov=2.45)
def go_c(t,e): k=.5-.5*math.cos((t-e.w("phy3"))*3.1+.0); k=max(k,e.on(t,"phy3:bumps",.3)); return studio(t,hairblock(t,k,3,.3),(.05,.13,.27),cx=.2*math.sin(t*.7),cy=.12,cz=1.75,ay=-.0,fov=2.45)
def go_d(t,e):
    k=e.on(t,"phy4:traps",.5); l=1-.86*e.on(t,"phy4:lost",.5); rn=np.random.default_rng(3); L=[G([ell((0,-.50,0),(.62,.52,.40),(.93,.62,.45))],gl=.3,ss=.7)]; H_=[]
    for i in range(420):
        a,b=rn.uniform(-1.05,1.05),rn.uniform(-.55,1.1); n=v(math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)); p=v(0,-.50,0)+n*v(.62,.52,.40)
        if p[1]<-.42: continue
        n=n/v(.62,.52,.40); n/=np.linalg.norm(n); d=n*(.45+.55*k)+v(.8,-.25,.1)*(1-k)+rn.normal(0,.10,3); d/=np.linalg.norm(d); q=(.20+.05*rn.random())*l; H_.append(cap(p,p+d*q,.0085*(.5+.5*l),.003,(.42,.20,.06)))
    L+=[G(H_[i:i+16],gl=.4) for i in range(0,len(H_),16)]
    if k>0 and l>.3: L.append(G([ell((0,-.44,0),(.74,.62,.52),(1.,.55,.15))],ghost=1,em=.22*k*(l-.2)))
    return studio(t,L,(.05,.12,.28),cx=.35*math.sin(t*.6),cy=.15,cz=1.95,ay=-.12,fov=2.4)
def go_z(t,e): u=e.on(t,"pat2",.4)*(1-e.on(t,"phy5",.3)); return endduo(t,e,pt="phy5:put",pat=dict(sc=1+.05*u,bang=.25*u,**Lh(tuple(a+(b-a)*u for a,b in zip(XY(XARM,"l"),(-.46,1.12,.05)))),**Rh(tuple(a+(b-a)*u for a,b in zip(XY(XARM,"r"),(.46,1.12,.05))))))
XY=lambda d,s:tuple(d[s+q] for q in "xyz")
def go_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"HAIR",(.02,.12,.16),830,520,e.w("phy2:hair"),x,72); label(c,t,p,"TINY MUSCLE",(-.03,-.11,.18),300,1300,e.w("phy2:tiny"),x,72,LR,maxw=440)
    txt(c,t,"GOOSEBUMP!",350,118,e.w("phy3:bumps")-.1,e.w("phy4")-.12,col=YEL)
    y=e.w("phy4:lost")-.1; txt(c,t,"TRAPS WARM AIR",330,98,e.w("phy4:traps"),y,col=YEL); txt(c,t,"LOOKS BIGGER",440,92,e.w("phy4:bigger")-.3,y); txt(c,t,"WE LOST THE FUR",350,96,y,e.w("pat2")-.15)
S5(M,"goosebumps",go_a,go_b,go_c,go_d,go_z,go_o)
# ---------------------------------------------------------------- shin splints
def sp_a(t,e):
    st=ss(t,1.0,1.6); X=1.5*min(t,1.2)+.22*(1-math.exp(-max(0,t-1.2)*4)); op=e.talk(t,"pat"); oy=e.talk(t,"phy"); h=ss(t,.9,1.5); pat=runner(t,X,1-st,0,open=max(op,.45*(t<1.3)),smile=-.9,brow=.9,bang=.1,wide=.08); hop=abs(math.sin(t*8))*st*(t<4); pat["bob"]+=.05*hop
    if st>0: pat.update(fly=pat["fly"]*(1-st)+.20*st,flz=pat["flz"]*(1-st)+.10*st,bend=.25*st,hup=1); 
    ya=pat["yaw"]; q=hw(X,0,ya,(-.09,.30+.15*st,.10+.06*st)); g=.6+.4*math.sin(t*12); ph=dict(x=X+1.10-.18*st,z=-.25,yaw=-.45,open=oy*.9,smile=1.,brow=.5+.3*oy,blink=blink(t,2),hyaw=-.1,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.36,.90,.38)))),**Rh(RD))
    return dict(T=t,scene=5,C0=pat,C1=ph,L=[G([ell(q,(.07*g,.13*g,.07),(1,.10,.05))],ghost=1,em=.5)],cx=X+.40,cy=1.15,cz=3.7+.8*eo(t,0,.4),ax=X+.40,ay=.92,fov=2.25,croll=.04*math.exp(-t*5)*math.sin(t*30))
def legup(t,irr=0.,foot=0.,ck=0.):
    H_,K,A=v(0,.62,-.02),v(0,.20,.0),v(0,-.25,-.01); f=v(.0,-.10,1.); f=v(.55,-.05,.85); L=[sk(H_,K,A,f,ghost=1,em=.10)]+legbones(H_,K,A,f); 
    for g in L[1:]: g.p+=[paint((-.005,-.10-.028*i,.018),(.022,.035,.030),(1.,.10,.04),.95*irr,.7*irr*(.7+.3*math.sin(t*9))) for i in range(4)] if irr>0 else []
    L.append(muscle([K+v(-.03,.02,-.05),v(-.025,.08,-.085),v(-.01,-.05,-.075),A+v(0,.03,-.045)],.045,(.75,.24,.20),peak=.36,tend=.2,em=.3*ck)); return L
def sp_b(t,e): i=e.on(t,"phy2:shin",.4); return studio(t,TF(legup(t,i),Ry(.45+.30*math.sin(t*.7))),(.05,.13,.27),cx=0,cy=.14,cz=2.0-.30*ss(t,e.w("phy2:surface"),e.w("phy2$")),ay=.10,fov=2.45)
def sp_c(t,e):
    w=e.w("phy3:too"); hs=(.18,.23,.29,.70); L=[]; 
    for i,h_ in enumerate(hs): k=spring(t,(w-.5+.20*i) if i<3 else w+.05,10,6); r=e.on(t,"phy3:soon",.2) if i==3 else 0; L.append(bar3(-.42+.28*i,h_*k,lerpc((.12,.62,.85),(1.,.14,.08),1. if i==3 else 0.),r=.095,em=.25*r))
    q=e.on(t,"phy3:bone",.8); 
    for i in range(12): 
        if i/12<q: x=-.55+i*.10; y=.27+.012*i; L.append(G([cap((x,y,.13),(x+.05,y+.006,.13),.010,.010,(.35,1.,.5))],em=.9))
    return studio(t,L,(.10,.09,.24),floorn=1,floory=0,cx=.3*math.sin(t*.5),cy=.80,cz=2.5,ay=.38,fov=2.4)
def sp_d(t,e):
    q=e.w("phy4:stronger")-.12
    if t<q:
        ph=-t*7; B,pd=bike(ph); X=0.; lp=[(p-v(X,0,0)) for p in pd]; P_=dict(x=-.13,z=0,yaw=math.pi/2,bob=-.135,hz=-.02,bend=.42,hup=1,smile=1.1,brow=.7,blink=blink(t,1),hyaw=-.55,**Lh((-.17,.80,.42)),**Rh((.17,.80,.42))); P_.update(fly=pd[1][1]-.02,flz=pd[1][0]+.13-.03,fry=pd[0][1]-.02,frz=pd[0][0]+.13-.03,flx=-.02,frx=.02)
        return dict(T=t,scene=5,C0=P_,L=B,cx=.5+.2*math.sin(t*.5),cy=1.05,cz=4.0,ax=.05,ay=.86,fov=2.35)
    k=.5-.5*math.cos((t-q)*4.2); H_,K,A=v(0,.62+.07*k,-.02),v(0,.20+.07*k,.0),v(0,-.25+.07*k,-.01); f=v(.45,-.05-.75*k,.9); L=[sk(H_,K,A,f,ghost=1,em=.10)]+legbones(H_,K,A,f)+[muscle([K+v(-.03,.02,-.05),K+v(-.03,-.10,-.098-.012*k),K+v(-.01,-.24,-.080),A+v(0,.02,-.05)],.046+.008*k,(1.,.10,.06),peak=.36,tend=.2,em=.15+.35*k)]; return studio(t,TF(L,Ry(1.0)),(.05,.18,.18),cx=.1,cy=.03,cz=1.85,ay=-.02,fov=2.45)
def sp_z(t,e): s=e.on(t,"phy5:one",.3); return endduo(t,e,pt="phy5:get",phy=dict(smile=.9-.9*s,bang=.10*s),pat=dict(bang=-.35,smile=.3))
def sp_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"SHIN SPLINTS",340,116,e.w("phy2:shin"),x,col=YEL); label(c,t,p,"IRRITATED",(-.0,-.15,.03),800,1330,e.w("phy2:irritated")-.1,x,66,LR)
    y=e.w("phy4")-.12; txt(c,t,"TOO MUCH,",330,108,e.w("phy3:too"),y); txt(c,t,"TOO SOON",440,108,e.w("phy3:soon")-.15,y,col=LR)
    for i in range(4):
        a,b=proj(p,(-.42+.28*i,-.05,.1)); txt(c,t,f"WEEK {i+1}",b+44,42,e.w("phy3:too")-.5+.2*i if i<3 else e.w("phy3:too")+.05,y,cx=a,maxw=200)
    label(c,t,p,"YOUR BONE",(-.25,.30,.13),240,760,e.w("phy3:bone"),y,58,LG)
    q=e.w("phy4:stronger")-.12; txt(c,t,"CUT BACK",330,100,e.w("phy4"),q,col=WH); txt(c,t,"TRY CYCLING",440,100,e.w("phy4:cycling")-.2,q,col=LG); txt(c,t,"STRONGER CALVES",350,96,q+.12,e.w("pat2")-.15,col=LG)
S5(M,"shinsplints",sp_a,sp_b,sp_c,sp_d,sp_z,sp_o)
