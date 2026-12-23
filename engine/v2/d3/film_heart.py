import sys,math,json,numpy as np,cv2,cairo,subprocess,wave
sys.path.insert(0,"/home/claude/v2/d3"); import rr
W,H,FPS=1080,1920,30
D="/home/claude/v2/jan/ep/heart"; TL=json.load(open(D+"/timeline.json")); TOT=TL["total"]; SG={s["id"]:s for s in TL["segs"]}
w_=wave.open(D+"/vo.wav"); a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32); a_=a_.reshape(-1,w_.getnchannels()).mean(1); SR=w_.getframerate()
def env(t):
    i=int(t*SR); s=a_[max(0,i-SR//45):i+SR//45]; return float(np.sqrt((s**2).mean())) if len(s) else 0.
PK=np.percentile([env(x/30) for x in range(int(TOT*30))],93)
def talk(t,who):
    for s in TL["segs"]:
        if s["who"]==who and s["t0"]-.03<=t<=s["t1"]+.05: return min(1,.6*env(t)/PK+.4*env(t+.03)/PK)
    return 0.
cl=lambda x:max(0.,min(1.,x))
def ss(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def eo(t,a,b): return 1-(1-cl((t-a)/(b-a)))**3
def kf(t,*k):
    if t<=k[0][0]: return k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<=b: s=ss(t,a,b); return tuple(x+(y-x)*s for x,y in zip(u,v)) if isinstance(u,tuple) else u+(v-u)*s
    return k[-1][1]
def blink(t,o): x=(t+o)%2.7; return math.exp(-((x-.12)/.05)**2)
BP=.85
OF=lambda t:4.0 if 3.9<t<T_C else .8
def beat(t): x=(t-OF(t)+.03)%BP; return cl(x/.11)**2*(3-2*cl(x/.11))*(1-ss(x,.17,.48))
def atri(t): x=(t-OF(t)+.16)%BP; return math.exp(-((x-.05)/.06)**2)
def H3(p): return dict(zip(("lx","ly","lz"),p))
def R3(p): return dict(zip(("rx","ry","rz"),p))
T_DIVE,T_B,T_C,T_D,T_E,T_F=3.35,3.98,8.76,12.88,16.42,18.62
def params(t):
    p=dict(T=t)
    if t<T_B or T_E<=t<T_F:
        e=t>=T_E; op=talk(t,"pat"); oy=talk(t,"phy"); b=beat(t)
        pat=dict(x=-.40,z=.25,yaw=.18+.05*math.sin(t*1.3),bob=.008*math.sin(t*3)+.010*b,roll=.02*math.sin(t*1.7),open=op*.95,smile=-.5 if not e else .1,wide=.075+.02*op,brow=.9,bang=-.45,blink=blink(t,1.0),glow=.35+.75*b,hroll=.05*math.sin(t*2.1),hpitch=-.05*op)
        lk=kf(t,(.0,.0),(1.0,.0),(1.25,.32),(3.2,.34)) if not e else .34
        pat.update(lkx=lk,hyaw=lk*1.1,**R3((.075-.0*b,.80+.01*b,.235+.018*b)),**H3((-.33,.66+.02*math.sin(t*4),.08)))
        if e: pat.update(**H3(kf(t,(16.6,(-.33,.66,.08)),(16.95,(-.38,.92,.26)),(18.1,(-.38,.90,.26)),(18.5,(-.33,.66,.08)))))
        phy=dict(x=.44,z=.12,yaw=-.22+.04*math.sin(t*1.1),bob=.006*math.sin(t*2.6+1),open=oy*.9,smile=.9,wide=.082,brow=.3+.4*oy,bang=.04,blink=blink(t,2.1),hroll=.04*math.sin(t*1.9+2),hpitch=.05*math.sin(t*9)*oy)
        lp=kf(t,(0,-.34),(2.35,-.34),(2.6,-.05),(3.4,-.30)) if not e else kf(t,(16.4,-.34),(18.0,-.34),(18.2,.0))
        phy.update(lkx=lp,hyaw=lp*.9,**R3((.31,.62,.07)))
        if not e: phy.update(point=ss(t,2.4,2.6),**H3(kf(t,(2.3,(-.30,.62,.08)),(2.62,(-.36,1.00,.30)),(3.6,(-.40,.95,.32)))))
        else:
            wag=.05*math.sin(t*22)*ss(t,18.05,18.2); phy.update(point=ss(t,17.95,18.15),**H3(kf(t,(17.9,(-.30,.62,.08)),(18.2,(-.43+wag,1.02,.30)),(19,(-.43+wag,1.02,.30)))))
        z=kf(t,(0,3.35),(.32,4.55),(3.2,4.15)) if not e else kf(t,(T_E,4.5),(T_F,4.0))
        k=ss(t,T_DIVE,T_B)**1.6 if not e else 0
        cx=kf(t,(0,-.22),(.35,0.02),(9,.02)); cx+=(-.36-cx)*min(1,k*2.2); cy=1.32+(.80-1.32)*min(1,k*2.0); ay=1.16+(.80-1.16)*min(1,k*2.0); ax=.02+(-.355-.02)*min(1,k*2.0); z=z+(.42-z)*k
        p.update(scene=0,C0=pat,C1=phy,cx=cx,cy=cy,cz=z,ax=ax,ay=ay,fov=2.35,croll=.05*math.exp(-t*5)*math.sin(t*30))
    elif t<T_C:
        u=eo(t,T_B,T_B+1.0); fi=kf(t,(5.35,0.),(7.35,5.)); by=-1.16-1.6*(1-eo(t,4.9,5.5))
        a=-.30+.60*ss(t,T_B,T_C)
        p.update(scene=1,hs=.80,hy=.20,hry=a,hrx=.04*math.sin(t),beat=beat(t),atri=atri(t),flow=(t-T_B)*.55-2.5*(1-u),boty=by if t>4.85 else -9,fill=fi,cx=.25*math.sin(t*.6),cy=.05,cz=1.7+4.5*u,ax=0,ay=.32-.42*eo(t,4.1,4.8),fov=2.45,croll=.25*(1-u))
    elif t<T_D:
        oy=talk(t,"phy"); k=ss(t,10.55,12.25)
        phy=dict(x=.95,z=.95,yaw=-.28,open=oy*.9,smile=1,brow=.3+.4*oy,bang=.04,blink=blink(t,.4),lkx=kf(t,(9,.05),(9.6,.05),(9.9,-.35),(10.8,-.35)),hyaw=kf(t,(9,.1),(9.6,.1),(9.9,-.35),(10.8,-.3)),bob=.006*math.sin(t*3),hpitch=.05*math.sin(t*9)*oy,point=1,**H3((-.38,.93+.015*math.sin(t*5),.24)),**R3((.31,.62,.07)))
        p.update(scene=2,C1=phy,tfill0=.95*ss(t,8.5,10.3),tfill=kf(t,(10.6,.15),(12.55,9.2)),cx=.42-.42*k+.05*math.sin(t),cy=2.35+8.65*k,cz=5.15+6.0*k-.3*ss(t,8.76,10.5),ax=.27-.27*k,ay=.98-.98*k,az=.2-6.0*k,fov=2.15-.32*k)
    elif t<T_E:
        k=ss(t,13.3,15.6); pa=dict(x=-.13,z=3.05,yaw=.1,sc=.17,smile=-.3,open=.9,brow=1,bang=-.4,lkx=.0,lky=-.2,**H3((-.30,1.12,.18)),**R3((.30,1.12,.18))); 
        ph=dict(x=.16,z=3.05,yaw=-.2,sc=.17,open=talk(t,"phy")*.9,smile=1,brow=.6,point=1,blink=blink(t,1),**H3((-.42,.95,.15)),**R3((.42,.95,.15)))
        p.update(scene=3,C0=pa,C1=ph,pfill=kf(t,(12.9,.3),(13.5,.55),(15.5,4.9)),cx=.05+4.5*k,cy=.62+30*k,cz=4.75+15.5*k,ax=0,ay=.10,az=2.2-24.5*k,fov=2.1-.1*k)
    else:
        x=-.55+.88*(t-T_F); ph=(t-T_F)*2*math.pi*1.10; ya=1.02; A=.2; oy=talk(t,"phy")
        f=lambda q:(.13*max(0,-math.sin(q)),A*math.cos(q))
        l,r=f(ph),f(ph+math.pi); hand=(-.25,.80+.02*math.sin(ph*2),.33); bob=.018*abs(math.sin(ph))-.01
        pat=dict(x=x,z=.35,yaw=ya,fly=l[0],flz=l[1],fry=r[0],frz=r[1],bob=bob,lean=.05,open=.55+.15*math.sin(ph),smile=1.5,wide=.10,brow=.7,bang=.12,blink=blink(t,1.5),hyaw=-.55,lkx=-.05,hroll=.05*math.sin(ph),**H3(hand),**R3((.27,.70,.20*math.cos(ph))))
        phy=dict(x=-1.02,z=-.42,yaw=.35,open=oy*.9,smile=1.2,brow=.6,bang=.14,blink=blink(t,.3),lkx=.3,hyaw=.3,**R3((.42+.05*math.sin(t*13),1.27,.12)),**H3((-.31,.62,.07)),bob=.006*math.sin(t*3))
        hs=.25; hp=(t-T_F)*2*math.pi*2.2; hx=x+.74; hy=1.50*hs+.012+.03*abs(math.cos(hp)); hz=.50
        c,s=math.cos(ya),math.sin(ya); hw=(x+c*hand[0]+s*hand[2],hand[1]+bob*.5,.35-s*hand[0]+c*hand[2])
        p.update(scene=0,C0=pat,C1=phy,hs=hs,hx=hx,hy=hy,hz=hz,hry=.72,hrz=.06*math.sin(hp),hface=1,hlegs=hp,hblink=blink(t,.8),hlx=-.12,hly=.12,beat=beat(t)*.8,atri=atri(t),lead=1,ldax=hw[0],lday=hw[1],ldaz=hw[2],ldbx=hx-.06,ldby=hy+.20,ldbz=hz,
          cx=-.28+.84*(t-T_F),cy=1.12,cz=4.95-.10*(t-T_F),ax=-.24+.84*(t-T_F),ay=.98,fov=2.35)
    return p
# ---------- overlay
YEL=(1,.82,.10); WH=(1,1,1); INK=(.05,.06,.10)
def font(c,s): c.select_font_face("Montserrat Black",0,0) if MB else c.select_font_face("Poppins",0,1); c.set_font_size(s)
MB="Montserrat Black" in subprocess.run("fc-list : family",shell=True,capture_output=True,text=True).stdout
def words(c,ws,y,size,hi=-1,al=1,pop=1,maxw=940,box=False):
    font(c,size); g=size*.27; wd=[c.text_extents(w).x_advance for w in ws]; tot=sum(wd)+g*(len(ws)-1)
    k=min(1,maxw/tot); c.save(); c.translate(W/2,y); c.scale(k*pop,k*pop); x=-tot/2
    for i,w in enumerate(ws):
        if box and i==hi: c.new_path(); r=size*.2; X0,Y0,X1,Y1=x-size*.16,-size*.86,x+wd[i]+size*.16,size*.20; c.arc(X1-r,Y0+r,r,-1.571,0);c.arc(X1-r,Y1-r,r,0,1.571);c.arc(X0+r,Y1-r,r,1.571,3.1416);c.arc(X0+r,Y0+r,r,3.1416,4.712);c.close_path();c.set_source_rgba(*YEL,al);c.fill()
        c.move_to(x,0); c.text_path(w); 
        if not(box and i==hi): c.set_source_rgba(*INK,al*.92); c.set_line_width(size*.17); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgba(*(INK if box and i==hi else YEL if i==hi else WH),al); c.fill(); x+=wd[i]+g
    c.restore()
def pop(t,a): x=cl((t-a)/.22); return .6+.4*(1+1.7*(x-1)**3*1+.7*(x-1)**2) if x<1 else 1
def overlay(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    if t<2.45: al=1-ss(t,2.3,2.45); words(c,["YOUR","HEART","FILLS"],330,104,al=al,pop=pop(t,-.12)); words(c,["50","BATHTUBS","A","DAY"],450,104,hi=0,al=al,pop=pop(t,-.05))
    if 5.28<t<T_C: words(c,["5","LITERS"],270,150,hi=0,pop=pop(t,5.28),al=1-ss(t,8.6,8.74))
    if 6.45<t<T_C: words(c,["EVERY","MINUTE"],365,66,pop=pop(t,6.45),al=1-ss(t,8.6,8.74))
    if 9.25<t<T_D:
        n=int(round(7200*eo(t,9.25,10.9)/10)*10) if t<10.9 else 7200
        words(c,[f"{n:,}","LITERS"],270,132,hi=0,pop=pop(t,9.25)); words(c,["EVERY","DAY"],360,66,pop=pop(t,10.3)) if 10.3<t<11.65 else None
        if t>=11.67: words(c,["≈","50","BATHTUBS"],375,88,hi=1,pop=pop(t,11.67))
    if 13.0<t<T_E: words(c,["IN","80","YEARS"],270,100,hi=1,pop=pop(t,13.15)) if t>13.15 else None
    if 14.3<t<T_E: words(c,["80+","OLYMPIC","POOLS"],385,108,hi=0,pop=pop(t,14.3))
    if t>19.45: words(c,["KEEP","IT","MOVING"],330,120,hi=2,pop=pop(t,19.45))
    if t>TOT-1.5:
        k=pop(t,TOT-1.5); c.save(); c.translate(W/2,450); c.scale(k,k); c.new_path(); r=46; c.arc(270-r,0,r,-1.571,1.571); c.arc(-270+r,0,r,1.571,4.712); c.close_path(); c.set_source_rgb(1,.16,.28); c.fill(); font(c,42); e=c.text_extents("+ FOLLOW FOR MORE"); q=min(1,460/e.x_advance); c.scale(q,q); c.move_to(-e.x_advance/2,15); c.set_source_rgb(1,1,1); c.show_text("+ FOLLOW FOR MORE"); c.restore()
    for g in [q for q in TL["segs"] if q["t0"]-.05<=t<=q["t1"]+.2][-1:]:
        ws=g["words"]; i=max([j for j,x in enumerate(ws) if x["t0"]<=t] or [0]); n=len(ws); st=[0]
        for j in range(1,n):
            if j-st[-1]>=3 or ws[j-1]["w"][-1] in ".?!": st.append(j)
        b=[q for q in st if q<=i][-1]; e=([q for q in st if q>b]+[n])[0]; words(c,[x["w"].upper() for x in ws[b:e]],1235 if T_B<=t<T_C else 1610 if t>=T_F else 1500,88,hi=i-b,box=True,pop=pop(t,ws[b]["t0"]-.08))
    return np.ndarray((H,W,4),np.uint8,s.get_data()).copy()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.30*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2)-.35,0,1))[...,None]
rng=np.random.default_rng(3); GR=[cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None]*.012 for _ in range(4)]
CUTS=[T_B,T_C,T_D,T_E,T_F]
def zoomblur(im,s,n=16):
    o=np.zeros_like(im)
    for i in range(n): k=1+s*i/(n-1); o+=cv2.warpAffine(im,np.float32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return o/n
def frame(t,scale=1.0):
    p=params(t); w,h=int(W*scale),int(H*scale); im,d=rr.render(p,w,h,1)
    if scale!=1: im=cv2.resize(im,(W,H)); d=cv2.resize(d,(W,H))
    im=im[...,::-1].copy(); sc=p["scene"]
    if sc in(0,2) and not(T_DIVE<t<T_B):
        f=p["cz"]+(.7 if sc==0 else 1.6+5*ss(t,10.55,12.25)); m=np.clip((d-f)/(1.1 if sc==0 else 9),0,1); m=cv2.GaussianBlur(cv2.resize(m,(W//2,H//2)),(0,0),1.6)
        sm=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA); wt=np.clip(m,0.02,1)[...,None]; bl=cv2.GaussianBlur(sm*wt,(0,0),4.2 if sc==0 else 3)/cv2.GaussianBlur(wt,(0,0),4.2 if sc==0 else 3)[...,None]
        M=cv2.resize(m,(W,H))[...,None]; M=np.minimum(M,np.clip((d-f)/.25,0,1)[...,None]) ; im=im*(1-M)+cv2.resize(bl.astype(np.float32),(W,H))*M
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); br=np.clip(q-.80,0,1); im=im+cv2.resize(cv2.GaussianBlur(br,(0,0),9),(W,H))*.55
    zb=.0
    if T_DIVE<t<T_B: zb=.22*ss(t,T_DIVE+.15,T_B)
    for c in CUTS:
        if 0<=t-c<.2: zb=max(zb,.16*(1-(t-c)/.2))
        if 0<c-t<.10 and c!=T_B: zb=max(zb,.12*(1-(c-t)/.10))
    if zb>.004: im=zoomblur(im,zb)
    r=max(ss(t,T_B-.22,T_B)*(t<T_B),(1-ss(t,T_B,T_B+.25))*(t>=T_B)); 
    if r>0: im=im*(1-r*.92)+np.float32([.03,.01,.38])*r*.92
    im=im*VG+GR[int(t*FPS)%4]; o=np.clip(im*255,0,255).astype(np.uint8)
    ov=overlay(t); a=ov[...,3:].astype(np.uint16); return ((o.astype(np.uint16)*(255-a)+127)//255+ov[...,:3]).clip(0,255).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        ts=[float(x) for x in sys.argv[3:]]; cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(frame(t,.5),(432,768),interpolation=cv2.INTER_AREA) for t in ts]))
    elif sys.argv[1]=="still": cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])))
    else:
        out,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); pr=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p tmp_{out}".split(),stdin=subprocess.PIPE)
        for i in range(a,b): pr.stdin.write(frame(i/FPS).tobytes())
        pr.stdin.close(); assert pr.wait()==0; import os; os.rename("tmp_"+out,out); print("ok",out,flush=True)
