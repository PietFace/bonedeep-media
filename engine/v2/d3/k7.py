from h import *
from k6 import dtop,DV
M={}
# ---------------------------------------------------------------- ice
ICE=lambda x,z=.30,r=.55:[G([cyl((x,.008,z),r,.010,.008,(.62,.88,1.))],gl=1.)]
def ic_a(t,e):
    w=math.sin(t*9); a=1-ss(t,e.w("phy1")-.3,e.w("phy1")+.2); p=duo(t,e,pat=dict(roll=.16*w*a,bob=-.05*a,flz=.16*math.sin(t*9+1)*a,frz=-.16*math.sin(t*9+1)*a,flx=-.05,frx=.05,brow=1,bang=-.3,open=max(e.talk(t,"pat"),.35*a),**Lh((-.44,.95+.18*w*a,.12)),**Rh((.42,.95-.18*w*a,.12))),phy=dict(brow=.8,point=e.on(t,"phy1",.2),**Lh(seq(t,e,LD,("phy1",(-.32,.70,.40))))),cam=punch(t,3.3,4.4),L=ICE(-.42)); p.update(scene=5); return p
def ic_b(t,e): c=e.on(t,"phy2:covered",.4); return studio(t,TF(kneecu(.35+.35*math.sin(t*1.8),1),Ry(.35*math.sin(t*.8)-.1),(0,.04,0),1.05),(.05,.13,.28),cx=.1*math.sin(t*.6),cy=.10,cz=1.55-.25*c,ay=.04,fov=2.45)
def ic_c(t,e):
    w=e.w("phy3:slide")-1.0; u=max(0,t-w)%2.6 if t>w else 0; f=lambda k:(-.62+1.9*(1-math.exp(-u*k[0]))*k[1]); L=[G([box((0,-.03,z),(1.3,.03,.17),.01,c)],gl=1.) for z,c in((-.24,(.62,.86,.98)),(.24,(.45,.70,.90)))]; x1,x2=f((2.2,.26)),f((1.0,.72)); L+=[G([box((x1,.095,-.24),(.095,.09,.095),.015,(.40,.78,1.))],gl=1.,ss=.8),G([ell((x2,.115,.24),(.115,.115,.115),BONE)],tex=2,fr=26,amp=.001),G([ell((x2,.110,.24),(.125,.122,.122),(.25,.62,.95)),box((x2,.24,.24),(.2,.12,.2),.02,(.25,.62,.95),sub=1)],gl=1.,ss=.5,em=.1)]
    for x,z,r in((x1,-.24,.6),(x2,.24,1.)): L.append(G([cap((x-.16-.05*i,.06+.05*i,z),(x-.16-.05*i-.12*r*math.exp(-u*1.5)-.01,.06+.05*i,z),.006,.003,(1,1,1)) for i in range(3)],em=.8)) if u>.05 else 0
    return studio(t,L,(.05,.14,.27),floorn=0,cx=.10+.15*math.sin(t*.5),cy=1.0,cz=2.4,ay=.04,fov=2.35)
def ic_d(t,e): return studio(t,TF(kneecu(.55+.50*math.sin(t*3.0),1,1.,t),Ry(.25*math.sin(t*.7)-.1),(0,.04,0),1.05),(.05,.18,.19),cx=.1*math.sin(t*.6),cy=.10,cz=1.40,ay=.04,fov=2.45)
def ic_z(t,e): k=.5+.5*math.sin(t*6); p=endduo(t,e,pat=dict(bob=-.10*k*(t<e.w("phy5")+.4),smile=1.2),pt="phy5:just",L=[]); p.update(scene=5); return p
def ic_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"CARTILAGE",(.03,-.075,.09),270,420,e.w("phy2:cartilage")-.3,x,74,LB,maxw=470)
    y=e.w("phy4")-.12
    if e.w("phy3:healthy")<=t<y: a,b=proj(p,(.10,.36,-.24)); a2,b2=proj(p,(.10,-.08,.45)); txt(c,t,"ICE ON ICE",max(b,480),76,e.w("phy3:healthy"),y); txt(c,t,"CARTILAGE",b2+50,84,e.w("phy3:cartilage"),y,col=LG)
    txt(c,t,"LESS FRICTION",350,108,e.w("phy3:less"),y,col=YEL)
    txt(c,t,"SPREADS THE FLUID",330,92,e.w("phy4:spreads"),e.w("pat2")-.15,col=LB); txt(c,t,"FEEDS THE CARTILAGE",440,84,e.w("phy4:feeds"),e.w("pat2")-.15,col=LG)
S5(M,"ice",ic_a,ic_b,ic_c,ic_d,ic_z,ic_o)
# ---------------------------------------------------------------- kidslift
def kl_a(t,e): K_,L=kidlift(t,.05,.42); K_.update(lkx=-.2,hyaw=-.3,hpitch=-.15,brow=.9,smile=1. if t>1.8 else .2); return patA(t,e,pat=dict(x=-.52,brow=.3,bang=.4 if t<1.8 else 0,smile=-.7,lky=-.35,hpitch=.22,point=1,**Rh((.24,1.02,.34)),lkx=.2),phy=dict(x=.56,smile=1.2,lky=-.15 if t<e.w("phy1") else 0,**Lh((-.34,1.0,.30)) if t>e.w("phy1") else {}),C2=K_,L=L)
def gbone(t,k,g): 
    s=1+.10*k; L=femurbone(.9); q=[paint((x,y,0),(.13,.032,.13),(.10,.75,1.),.95*g,.9*g*(.75+.25*math.sin(t*6))) for x,y in((0,-.345),(-.09,.395))]; 
    for h in L: h.p+=q
    return TF(L,np.diag([1,1,1.]),(0,0,0),s)
def kl_b(t,e): g=e.on(t,"phy2:soft",.4); k=ss(t,e.w("phy2"),e.w("phy2$")); return studio(t,TF(gbone(t,k,g),Ry(.5*math.sin(t*.8)))+([arrow3((.17,.40,0),(.17,.56,0),.012,(.2,.95,1.),em=.7),arrow3((.17,-.40,0),(.17,-.56,0),.012,(.2,.95,1.),em=.7)] if t>e.w("phy2:grow") else []),(.05,.13,.27),cx=.1*math.sin(t*.6),cy=.0,cz=2.25,ay=-.03,fov=2.45)
def kl_c(t,e): K_,L=kidlift(t,0,0,1.,.08*math.sin(t),2.6); return studio(t,L,(.05,.16,.22),floorn=1,floory=0,cx=.35*math.sin(t*.5),cy=1.15,cz=4.1,ay=.98,fov=2.4,C0=K_)
def kl_d(t,e): K_,L=kidlift(t,-.36,.3,.80,.12,2.4); return studio(t,L,(.05,.18,.18),floorn=1,floory=0,cx=.2*math.sin(t*.5),cy=1.2,cz=4.3,ay=1.05,fov=2.35,C0=K_,C1=dict(x=.40,z=.0,yaw=-.30,smile=1.2,brow=.6,open=e.talk(t,"phy")*.9,blink=blink(t,2),lkx=-.2,lky=-.15,hyaw=-.2,hpitch=.12,**Lh((-.34,.93,.34)),**Rh(RD)))
def kl_z(t,e):
    K_,L=kidlift(t,.05,.42); j=e.on(t,"phy5:you",.4); k=.5-.5*math.cos(t*3.); hl=tuple(a+(b-a)*j for a,b in zip(LD,(-.36,.86+.36*k,.22))); hr=tuple(a+(b-a)*j for a,b in zip(RD,(.30,.86+.36*k,.22)))
    if j>.3: L=L+dumb(hw(-.54,.15,.15,hl)+v(0,0,.03),Ry(.15),.75)+dumb(hw(-.54,.15,.15,hr)+v(0,0,.03),Ry(.15),.75)
    return duo(t,e,pat=dict(x=-.54,z=.15,yaw=.15,smile=1.1,brow=.8,**Lh(hl),**Rh(hr)),phy=dict(smile=1.4,x=.56),C2=K_,L=L,cam=dict(cz=4.5))
def kl_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"GROWTH PLATE",(-.06,.42,.06),290,300,e.w("phy2:growth")-.4,x,70,LB,maxw=490); label(c,t,p,"GROWTH PLATE",(.05,-.36,.06),815,1230,e.w("phy2:growth"),x,60,LB,maxw=430)
    if t>e.w("phy4")-.12 and t<e.w("pat2")-.15: ticks(c,t,e,[("LIGHT WEIGHTS","phy4:light"),("GOOD TECHNIQUE","phy4:good"),("SUPERVISION","phy4:supervision")],x=230,y0=250,dy=92,size=66)
S5(M,"kidslift",kl_a,kl_b,kl_c,kl_d,kl_z,kl_o,y=(1640,1620,1660,1640,1640),stampy=360)
# ---------------------------------------------------------------- ankletest
WALL=lambda x,h=2.4:[G([box((x,h/2,.2),(.05,h/2,.75),.01,(.95,.70,.25))],gl=.2),G([box((x+.052,.07,.2),(.012,.07,.75),.005,(.96,.96,.96))],gl=.3)]
def tape(x0,x1,z,k=1.):
    L=[G([box(((x0+x1)/2,.006,z),(abs(x1-x0)/2,.006,.045),.002,(1.,.85,.10))],gl=.5)]; return L+[G([box((x0+(x1-x0)*i/10,.013,z+(.012 if i%5 else .0)),(.0022,.002,.030 if i%5 else .043),.001,(.05,.05,.08)) for i in range(11)])]
def lunge(k,t,up=0.):
    """facing the wall, k knee forward"""
    return dict(yaw=-math.pi/2,hz=.0,z=.25,flz=.20,frz=-.34,frp=.35,flp=.0+.45*up,fly=.02*up,bob=-.10-.10*k,lean=0.,bend=.12+.10*k,hup=.6,**Lh((-.18,1.05,.42)),**Rh((.18,1.12,.42)))
def an_a(t,e):
    k=ss(t,.4,1.4)*(.75+.25*math.sin(t*3)); u=e.on(t,"pat1:heel",.25); q=e.on(t,"pat1",.3); x=-.34+.06*(1-k)-.05*k; return duo(t,e,pat=dict(x=x,hyaw=1.0*q,lkx=.2*q,bang=.25*(t<e.w("pat1:heel")),smile=.2,**lunge(k,t,u)),phy=dict(x=.50,point=1,lky=-.2,**Lh((-.34,.80,.38))),cam=dict(cz=punch(t,3.5,4.5)["cz"],cy=1.2,ay=1.02),L=WALL(-.94))
def shank(k,x=0.,lift=0.,irr=0.,bg=1):
    """lower leg with flat foot facing +x; ankle at (x,.075); k 0..1 dorsiflexion"""
    a=.06+.62*k; A=v(x,.075+.05*lift,0); K=A+.44*v(math.sin(a),math.cos(a),0); H_=K+.42*v(-.80,.60+.1*k,0); f=v(1,-.28*lift,0); L=[sk(H_,K,A,f,ghost=1,em=.11)]+legbones(H_,K,A,f)
    for g in L[1:]: g.p.append(paint(A+v(.01,.0,0),(.045,.040,.05),(.2,1.,.5),.8,.6))
    return L,K,A
def an_b(t,e): k=.5-.5*math.cos((t-e.w("phy2"))*2.2); L,K,A=shank(k); a=.06+.62*k; L.append(G([cap(A+.30*v(math.sin(a*i/10),math.cos(a*i/10),0)+v(0,0,.07),A+.30*v(math.sin(a*(i+1)/10),math.cos(a*(i+1)/10),0)+v(0,0,.07),.007,.007,(.25,1.,.5)) for i in range(10)],em=.9)); return studio(t,L,(.05,.13,.27),floorn=1,floory=0,cx=.15*math.sin(t*.6),cy=.45,cz=1.9,ax=.0,ay=.40,fov=2.45)
def an_c(t,e): k=ss(t,e.w("phy3")-.1,e.w("phy3:ten")+.3); wx=.31; x=wx-.178-.10; L,K,A=shank(.52+.17*k,x); L+=[G([box((wx+.05,.5,0),(.05,.5,.35),.008,(.95,.70,.25))],gl=.2)]+tape(wx,wx-.10*max(.05,k),.13); return studio(t,L,(.05,.17,.19),floorn=1,floory=0,cx=.12+.1*math.sin(t*.6),cy=.45,cz=1.75,ax=.10,ay=.36,fov=2.45)
def an_d(t,e):
    L=[]
    for i,(z,kk,r,w) in enumerate(((-.05,.595,"phy4:left",.06),(.05,.80,"phy4:right",.11))):
        q=e.on(t,r,.5); S,K,A=shank(.1+(kk-.1)*q,0); L+=TF(S,Ry(0) if i else Ry(0),((-.25 if i==0 else .35),0,0),.92); L+=[g.tf(I3,(-.25 if i==0 else .35,0,0)) for g in [G([box(((.190+w)*.92+.018,.28,0),(.018,.28,.16),.006,(.95,.70,.25))],gl=.2)]+tape((.190+w)*.92,(.190+w)*.92-w*.92*max(.05,q),.12)]
    return studio(t,L,(.05,.13,.27),floorn=1,floory=0,cx=.1*math.sin(t*.6),cy=.5,cz=2.8,ax=0,ay=.42,fov=2.45)
def an_z(t,e): return endduo(t,e,pt="phy5",pat=dict(brow=1.,bang=-.3 if t<e.w("phy5") else 0,smile=.2 if t<e.w("phy5") else 1.,lky=-.3 if t<e.w("phy5") else 0,fly=.10*(t<e.w("phy5"))*abs(math.sin(t*5))))
def an_o(c,t,e,p):
    x=e.w("phy3")-.12
    if t<x: ticks(c,t,e,[("SQUATS","phy2:squats"),("STAIRS","phy2:stairs"),("RUNNING","phy2:running")],x=330)
    txt(c,t,"~10 CM",360,190,e.w("phy3:ten"),e.w("phy4")-.12,col=YEL); txt(c,t,"4 INCHES",460,76,e.w("phy3:goal")-.2,e.w("phy4")-.12)
    y=e.w("pat2")-.15; txt(c,t,"COMPARE!",330,112,e.w("phy4:compare"),y,col=YEL); txt(c,t,"LEFT",560,84,e.w("phy4:left"),y,cx=270,maxw=420); txt(c,t,"RIGHT",560,84,e.w("phy4:right"),y,cx=800,maxw=420)
S5(M,"ankletest",an_a,an_b,an_c,an_d,an_z,an_o,hook_end="phy1:knee",y=(1600,1640,1640,1600,1500))
# ---------------------------------------------------------------- phantom
def ph_a(t,e): return patA(t,e,pat=dict(brow=.9,bang=-.2,**Lh((-.10,1.10,.22)),hroll=.10),phy=dict(brow=.7,point=0,smile=.4,bang=-.05))
def ph_b(t,e): return ten(t,e,"phy2:six",6,(1.,.22,.12),(.12,.62,.80))
MAP=[((-.02,.25,.22),(1.,.18,.10),"LEG"),((.02,.17,.30),(1.,.75,.10),"BODY"),((.05,.06,.35),(.2,.95,.4),"HAND"),((.09,-.07,.36),(.1,.75,1.),"FACE")]
def ph_c(t,e):
    B=TF(brain(amp=.016),BRX,(0,.03,0),.80); q=[]; g=e.on(t,"phy3:gone",.3)
    for i,((x,y,z),c_,n) in enumerate(MAP):
        k=ss(t,e.w("phy3:map")-.3+.22*i,e.w("phy3:map")+.05+.22*i); r=.125+.035*(i==0)*g*(1+math.sin(t*8)); q.append(paint((x*.92,y*.88+.02,z*.92),(r,r*.8,r*1.1),c_,.95*k,(.5+.8*(i==0)*g*(.6+.4*math.sin(t*8)))*k*(1 if i==0 else 1-.6*g)))
    for h in B[:3]: h.p.extend(q)
    return studio(t,B+[headghost()],(.06,.08,.24),cx=.4*math.sin(t*.7),cy=.05,cz=2.5,ay=-.08,fov=2.45)
def mleg(t,k): H_,K,A=v(-.27,.10,-.42),v(-.27,.18,.02),v(-.27,-.14,.30); an=.25*math.sin(t*4)*k; f=Rx(-an)@v(0,-.35,1.); return H_,K,A,f
def ph_d(t,e):
    k=e.on(t,"phy4:mirror",.4); H_,K,A,f=mleg(t,1.); R_=np.diag([-1.,1,1]); L=[sk(H_,K,A,f,ghost=0)]; r=sk(R_@H_,R_@K,R_@A,R_@f,ghost=1,em=.25+.10*math.sin(t*5)); L.append(r)
    if k>0: L.append(G([box((0,.02,-.02+.9*(1-k)*0),(.012,.34*k+.001,.48),.006,(.75,.88,.98))],gl=1.)); L.append(G([box((0,.02-.34*k,-.02),(.022,.014,.50),.006,(.45,.27,.14)),box((0,.02+.34*k,-.02),(.022,.014,.50),.006,(.45,.27,.14)),box((0,.02,.47),(.022,.35*k+.001,.014),.006,(.45,.27,.14))],gl=.4))
    return studio(t,L,(.05,.17,.20),cx=-.35+.12*math.sin(t*.6),cy=.75,cz=2.05,ax=0,ay=.06,fov=2.4)
def ph_z(t,e): return endduo(t,e,pat=dict(brow=1.,smile=1.2,**Rh((.36,1.24,.14))),pt="phy5:amazing")
def ph_o(c,t,e,p):
    x=e.w("phy3")-.12; txt(c,t,"6 IN 10",340,150,e.w("phy2:six"),x,col=YEL); txt(c,t,"FEEL PHANTOM PAIN",450,80,e.w("phy2:feel"),x)
    y=e.w("phy4")-.12; 
    for i,((a,b,z),cc,n) in enumerate(MAP[1:]): label(c,t,p,n,(a*.92,b*.88+.02,z*.92),(930,960,960)[i],(640,860,1080)[i],e.w("phy3:map")+.22*(i+1),y,60,cc,maxw=230)
    label(c,t,p,"LEG",(-.02,.27,.18),190,560,e.w("phy3:map"),y,100 if t>e.w("phy3:gone") else 76,LR); txt(c,t,"STILL ON THE MAP",330,96,e.w("phy3:place"),y,col=YEL)
    txt(c,t,"THE PAIN IS REAL",350,100,e.w("phy4:pain"),e.w("phy4:mirror")-.15,col=LR); txt(c,t,"MIRROR THERAPY",350,104,e.w("phy4:mirror"),e.w("pat2")-.15,col=LG)
S5(M,"phantom",ph_a,ph_b,ph_c,ph_d,ph_z,ph_o)
# ---------------------------------------------------------------- sciatica
def sc_a(t,e):
    L=[]; ya=.35; pt=[(-.05,.86,-.12),(-.10,.62,-.09),(-.10,.38,-.08),(-.10,.12,-.02)]
    for i in range(3): u=(t*1.3+i/3)%1; q=hw(-.40,.25,ya,pathpt([v(*a) for a in pt],u)); L.append(G([ell(q,(.065,.085,.065),(1,.14,.05))],ghost=1,em=.65*math.sin(math.pi*u)**.5))
    return patA(t,e,pat=dict(yaw=ya,hyaw=.08,bend=.22,hup=.8,roll=-.07,fly=.05,flz=.06,bang=-.45,smile=-.9,open=max(e.talk(t,"pat"),.2),**Lh((-.17,.80,-.06))),phy=dict(bang=.04,brow=.6),L=L)
def sc_b(t,e):
    L,hm,pts,hand,hd=bodyside(.02,0,t,(.62,.22,.18)); L=[g for i,g in enumerate(L) if g is not L[-1]]; H_=v(0,.88,0); r=v(-.045,1.02,.045); N=[r,v(-.085,.90,.05),v(-.082,.78,.05),v(-.055,.60,.05),v(-.045,.48,.05),v(-.035,.30,.05),v(-.02,.10,.05),v(.05,.045,.05),v(.13,.02,.04)]; k=ss(t,e.w("phy2:lower")-.5,e.w("phy2:foot")+.1); q=spline(N,5); n=max(2,int(len(q)*k)+1); L.append(G([cap(a,b,.014-.007*i/len(q),.014-.007*i/len(q),NRV) for i,(a,b) in enumerate(zip(q[:n],q[1:n]))],em=.55)); L+=[nerve([v(-.035,y,.03),v(-.045,y-.02,.04),r+v(0,-.03,0)],.007) for y in(1.10,1.055,1.01)]
    if k>.95: L+=[pulse(N,(t*.8+i/3)%1,.016) for i in range(3)]
    return studio(t,L,(.05,.13,.27),floorn=1,cx=.35*math.sin(t*.5)-.1,cy=.95,cz=2.9-.5*(1-k),ax=.0,ay=.72+.15*(1-k),fov=2.45)
def sc_c(t,e):
    b=ss(t,e.w("phy3:irritated")-.2,e.w("phy3:disc")+.1); i=e.on(t,"phy3:disc",.3); L=dtop(t,b,0,i); N=[v(.10,.045,.345),v(.24,.045,.33),v(.46,.015,.42)]
    if i>0: L+=[pulse(N,(t*1.5+j/3)%1,.036,(1.,.35,.1)) for j in range(3)]
    return studio(t,L,(.13,.06,.12),cx=.12*math.sin(t*.7),**DV)
def sc_d(t,e):
    X=.55*(t-14)+2.; hp=1-ss(t,e.w("phy4:settles")-.3,e.w("phy4:months")+.3); pat=runner(t,X,.42,.40*hp,1.5,smile=.0+1.2*(1-hp),brow=.7,bang=-.2*hp); g=.6+.4*math.sin(t*8); q=hw(X,0,pat["yaw"],(-.09,.62,-.05)); L=[G([ell(q,(.08,.22,.08),(1,.10,.05))],ghost=1,em=.45*hp*g)] if hp>.05 else []; return dict(T=t,scene=5,C0=pat,L=L,cx=X+.05,cy=1.2,cz=3.9,ax=X+.05,ay=1.10,fov=2.25)
def sc_z(t,e): s=e.on(t,"phy5",.3); return endduo(t,e,pt="phy5",phy=dict(smile=1.-1.1*s,bang=.14*s),pat=dict(smile=.4-.6*s,bang=-.35))
def sc_o(c,t,e,p):
    x=e.w("phy3")-.12; label(c,t,p,"LOWER BACK",(-.045,1.03,.05),270,560,e.w("phy2:lower"),x,66,maxw=450); label(c,t,p,"SCIATIC NERVE",(-.06,.62,.05),260,980,e.w("phy2:down")-.3,x,64,YEL,maxw=430)
    y=e.w("phy4")-.12; label(c,t,p,"DISC",(-.15,.06,.02),200,430,e.w("phy3:disc")-.2,y,84,LB); txt(c,t,"FELT IN YOUR LEG",330,96,e.w("phy3:feel"),y,col=LR)
    txt(c,t,"WEEKS TO MONTHS",330,100,e.w("phy4:weeks"),e.w("pat2")-.15,col=YEL); txt(c,t,"KEEP MOVING",440,100,e.w("phy4:keep"),e.w("pat2")-.15,col=LG)
S5(M,"sciatica",sc_a,sc_b,sc_c,sc_d,sc_z,sc_o,y=(1500,1690,1580,1580,1500))
