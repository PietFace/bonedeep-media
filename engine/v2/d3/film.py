"""3D episode runner: python3 film.py <id> sheet out.jpg t.. | run a b out | all"""
import sys,math,json,os,re,subprocess,wave,numpy as np,cv2,cairo
sys.path[:0]=["/home/claude/v2/d3","/home/claude/v2/jan","/home/claude/v2/mascot","/home/claude/v2"]
import rr; from ana import *
W,H,FPS=1080,1920,30; BASE="/home/claude/v2/jan/ep"; OUT="/home/claude/v2/d3/out"
cl=lambda x:max(0.,min(1.,x))
def ss(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def eo(t,a,b): return 1-(1-cl((t-a)/(b-a)))**3
def kf(t,*k):
    if t<=k[0][0]: return k[0][1]
    for (a,u),(b,v_) in zip(k,k[1:]):
        if t<=b: s=ss(t,a,b); return tuple(x+(y-x)*s for x,y in zip(u,v_)) if isinstance(u,tuple) else u+(v_-u)*s
    return k[-1][1]
def spring(t,a,f=16.,d=7.): x=t-a; return 0. if x<0 else 1-math.exp(-d*x)*math.cos(f*x)
def blink(t,o): x=(t+o)%2.9; return math.exp(-((x-.12)/.05)**2)
def Lh(p): return dict(lx=p[0],ly=p[1],lz=p[2])
def Rh(p): return dict(rx=p[0],ry=p[1],rz=p[2])
LD,RD=(-.31,.62,.07),(.31,.62,.07)
def seq(t,e,p0,*ks,d=.32):
    """pose sequence: start pose, then (ref,pose) ... each blended in d seconds"""
    p=p0
    for r,q in ks: s=ss(t,(e.w(r) if isinstance(r,str) else r)-.05,(e.w(r) if isinstance(r,str) else r)-.05+d); p=tuple(a+(b-a)*s for a,b in zip(p,q)) if isinstance(q,tuple) else p+(q-p)*s
    return p
PT_=(-.34,.93,.38)
def fit(w,h,x=0.,y=0.,t=0.,sw=.10,**k): cz=max(2.5*h,2.4*w); return {**dict(ax=x,ay=y+.04*cz,cx=x+sw*math.sin(t*.6)*cz,cy=y+.09*cz,cz=cz,fov=2.5),**k}
YEL=(1,.82,.10); WH=(1,1,1); INK=(.05,.06,.10); LG=(.35,.95,.55); LR=(1,.33,.30); LB=(.45,.85,1.)
class E:
    def __init__(s,id):
        from eps import EPS; s.id=id; s.ep=EPS[id]; s.D=f"{BASE}/{id}"; T=json.load(open(s.D+"/timeline.json")); s.TL=T["segs"]; s.TOT=T["total"]; s.S={g["id"]:g for g in s.TL}
        w=wave.open(s.D+"/vo.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32); s.a_=a.reshape(-1,w.getnchannels()).mean(1); s.SR=w.getframerate(); s.PK=np.percentile([s.env(x/30) for x in range(int(s.TOT*30))],93)
    def env(s,t): i=int(t*s.SR); q=s.a_[max(0,i-s.SR//45):i+s.SR//45]; return float(np.sqrt((q**2).mean())) if len(q) else 0.
    def w(s,ref):
        off=0.
        m_=re.match(r"^(.*?)([+-][0-9.]+)$",ref)
        if m_: ref,off=m_[1],float(m_[2])
        if ref.endswith("$"): return s.S[ref[:-1]]["t1"]+off
        if ":" in ref:
            a,b=ref.split(":"); 
            for x in s.S[a]["words"]:
                if x["w"].lower().strip(",.?!:")==b.lower(): return x["t0"]+off
            raise KeyError(ref)
        return s.S[ref]["t0"]+off
    def talk(s,t,who):
        for g in s.TL:
            if g["who"]==who and g["words"] and g["t0"]-.03<=t<=g["t1"]+.05: return min(1.,.6*s.env(t)/s.PK+.4*s.env(t+.03)/s.PK)
        return 0.
    def on(s,t,a,d=.3): return ss(t,s.w(a),s.w(a)+d)
    def io(s,t,a,b,d=.3): return s.on(t,a,d)*(1-s.on(t,b,d))
def duo(t,e,pat={},phy={},cam={},look=True,**kw):
    """standard two-shot in the clinic; both look at whoever speaks"""
    op,oy=e.talk(t,"pat"),e.talk(t,"phy"); 
    pa=dict(x=-.40,z=.25,yaw=.18+.05*math.sin(t*1.3),bob=.008*math.sin(t*3),roll=.02*math.sin(t*1.7),open=op*.95,smile=.5,wide=.075+.02*op,brow=.5+.3*op,bang=0.,blink=blink(t,1.),hroll=.05*math.sin(t*2.1),hpitch=-.05*op,lkx=.26,hyaw=.24,**Rh(RD),**Lh((-.33,.66+.02*math.sin(t*4),.08)))
    ph=dict(x=.44,z=.12,yaw=-.22+.04*math.sin(t*1.1),bob=.006*math.sin(t*2.6+1),open=oy*.9,smile=.9,wide=.082,brow=.3+.4*oy,bang=.02,blink=blink(t,2.1),hroll=.04*math.sin(t*1.9+2),hpitch=.05*math.sin(t*9)*oy,lkx=-.26,hyaw=-.24,**Rh(RD),**Lh(LD))
    if oy>.03 or any(g["who"]=="phy" and g["t0"]<=t<=g["t1"] for g in e.TL): ph.update(lkx=-.12,hyaw=-.12)
    pa.update(pat); ph.update(phy); p=dict(T=t,scene=0,cx=.02,cy=1.32,cz=4.45,ax=.02,ay=1.14,fov=2.35); 
    if pat is not None and pa.get("on",1): p["C0"]=pa
    if ph.get("on",1): p["C1"]=ph
    p.update(cam); p.update(kw); return p
def punch(t,z0,z1,cx0=0.,cx1=.02): return dict(cz=z0+(z1-z0)*eo(t,0,.35),cx=cx0+(cx1-cx0)*eo(t,0,.35),croll=.05*math.exp(-t*5)*math.sin(t*30))
def studio(t,L,bg=(.05,.12,.24),**k): return dict(T=t,scene=4,bgr=bg[0],bgg=bg[1],bgb=bg[2],L=[g for g in L if g],**k)
# ------------------------------------------------------------ overlay
def font(c,s): c.select_font_face("Poppins",0,1); c.set_font_size(s)
def words(c,ws,y,size,hi=-1,al=1,pop=1,maxw=940,box=False,cx=W/2,col=WH,hc=YEL):
    if al<=0: return
    font(c,size); g=size*.27; wd=[c.text_extents(w).x_advance for w in ws]; tot=sum(wd)+g*(len(ws)-1); k=min(1,maxw/tot); c.save(); c.translate(cx,y); c.scale(k*pop,k*pop); x=-tot/2
    for i,w in enumerate(ws):
        if box and i==hi: c.new_path(); r=size*.2; X0,Y0,X1,Y1=x-size*.16,-size*.86,x+wd[i]+size*.16,size*.20; c.arc(X1-r,Y0+r,r,-1.571,0);c.arc(X1-r,Y1-r,r,0,1.571);c.arc(X0+r,Y1-r,r,1.571,3.1416);c.arc(X0+r,Y0+r,r,3.1416,4.712);c.close_path();c.set_source_rgba(*YEL,al);c.fill()
        c.move_to(x,0); c.text_path(w)
        if not(box and i==hi): c.set_source_rgba(*INK,al*.92); c.set_line_width(size*.17); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgba(*(INK if box and i==hi else hc if i==hi else col),al); c.fill(); x+=wd[i]+g
    c.restore()
def pop(t,a):
    x=cl((t-a)/.22); return .6+.4*(1+2.7*(x-1)**3+1.7*(x-1)**2) if x<1 else 1.
def txt(c,t,s,y,size,t0,t1=99,hi=-1,col=WH,hc=YEL,cx=W/2,maxw=940): 
    if t0<=t<t1: words(c,s.split(),y,size,hi,al=min(1,(t1-t)/.12),pop=pop(t,t0),col=col,hc=hc,cx=cx,maxw=maxw)
def proj(p,q):
    ro=v(p.get("cx",0),p.get("cy",1.2),p.get("cz",4)); ta=v(p.get("ax",0),p.get("ay",1.1),p.get("az",0)); f=ta-ro; f/=np.linalg.norm(f); cr=p.get("croll",0); r=np.cross(f,[math.sin(cr),math.cos(cr),0]); r/=np.linalg.norm(r); u=np.cross(r,f); d=np.asarray(q,float)-ro; z=d@f; k=p.get("fov",2.4)/z*H/2; return W/2+(d@r)*k,H/2-(d@u)*k
def label(c,t,p,s,q,x,y,t0,t1=99,size=54,col=WH,maxw=420):
    """text at x,y with a leader line to 3D point q"""
    if not t0<=t<t1: return
    a=min(1,(t1-t)/.12); k=eo(t,t0,t0+.3); X,Y=proj(p,q); font(c,size); w=min(maxw,c.text_extents(s).x_advance); sx=x+(w/2+14 if X>x+w/2 else -w/2-14 if X<x-w/2 else 0); sy=y-size*.33 if sx!=x else (y+22 if Y>y else y-size); X,Y=sx+(X-sx)*k,sy+(Y-sy)*k
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw,cc in((11,INK),(5.5,col)): c.move_to(sx,sy); c.line_to(X,Y); c.set_source_rgba(*cc,a); c.set_line_width(lw); c.stroke(); c.arc(X,Y,lw*1.25,0,6.29); c.fill()
    words(c,s.split(),y,size,al=a,pop=pop(t,t0),col=col,cx=x,maxw=maxw)
def mark(c,ok,x,y,r,a=1,pp=1):
    c.save(); c.translate(x,y); c.scale(pp,pp); c.arc(0,0,r,0,6.29); c.set_source_rgba(*((.10,.75,.35) if ok else (.92,.16,.18)),a); c.fill(); c.set_source_rgba(1,1,1,a); c.set_line_width(r*.24); c.set_line_cap(1); c.set_line_join(1); q=r*.42
    if ok: c.move_to(-q,0); c.line_to(-q*.2,q*.8); c.line_to(q*1.1,-q*.8)
    else: c.move_to(-q,-q); c.line_to(q,q); c.move_to(q,-q); c.line_to(-q,q)
    c.stroke(); c.restore()
def overlay(t,e,sh,p):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); ep=e.ep; M=e.m
    he=M.get("hook_end") or e.w("phy1")+.0; he=e.w(he) if isinstance(he,str) else he
    if t<he:
        l1,l2,hl,hi=ep["hook"]; al=1-ss(t,he-.15,he); a,b=l1.split(),l2.split(); words(c,a,330,104,hi if hl==1 else -1,al=al,pop=pop(t,-.12)); words(c,b,450,104,hi if hl==2 else -1,al=al,pop=pop(t,-.05))
    if M.get("over"): M["over"](c,t,e,p)
    for ref,x,col,end in ep.get("stamps",[]):
        a=e.w(ref); b=min([e.w(end) if end else 99]+[q[0] for q in e.shots if q[0]>a+.3])
        if a<=t<b:
            y=M.get("stampy",400); k=pop(t,a)*(1+.5*(1-eo(t,a,a+.18))); c.save(); c.translate(W/2,y); c.rotate(-.06); c.scale(k,k); font(c,96); w=c.text_extents(x).x_advance; al=min(1,(b-t)/.12); q=min(1,820/w); c.scale(q,q)
            c.rectangle(-w/2-34,-94,w+68,128); c.set_source_rgba(*INK,.55*al); c.fill_preserve(); cc=LG if col[1]>col[0] else LR; c.set_source_rgba(*cc,al); c.set_line_width(11); c.stroke(); c.move_to(-w/2,8); c.show_text(x); c.restore()
    en=ep.get("end",[]); 
    for i,(ref,x,col,end) in enumerate(en):
        a=e.w(ref); b=e.w(end) if end else (e.w(en[i+1][0]) if i+1<len(en) else 99)
        if a<=t<b: words(c,x.split(),330,112,al=min(1,(b-t)/.1),pop=pop(t,a),col=(LG if col[1]>.75 and col[0]<.7 else LR if col[0]>.8 and col[1]<.5 else YEL))
    u=e.TOT-1.5
    if t>u:
        k=pop(t,u); c.save(); c.translate(W/2,M.get("follow",450)); c.scale(k,k); c.new_path(); r=46; c.arc(270-r,0,r,-1.571,1.571); c.arc(-270+r,0,r,1.571,4.712); c.close_path(); c.set_source_rgb(1,.16,.28); c.fill(); font(c,42); x=c.text_extents("+ FOLLOW FOR MORE").x_advance; q=min(1,460/x); c.scale(q,q); c.move_to(-x/2,15); c.set_source_rgb(1,1,1); c.show_text("+ FOLLOW FOR MORE"); c.restore()
    cy=sh[2] if len(sh)>2 else 1500
    for g in [q for q in e.TL if q["words"] and q["t0"]-.05<=t<=q["t1"]+.2][-1:]:
        ws=g["words"]; i=max([j for j,x in enumerate(ws) if x["t0"]<=t] or [0]); n=len(ws); st=[0]
        for j in range(1,n):
            if j-st[-1]>=3 or ws[j-1]["w"][-1] in ".?!" or sum(len(x["w"])+1 for x in ws[st[-1]:j+1])>19: st.append(j)
        b=[q for q in st if q<=i][-1]; f=([q for q in st if q>b]+[n])[0]; words(c,[x["w"].upper() for x in ws[b:f]],cy,88,hi=i-b,box=True,pop=pop(t,ws[b]["t0"]-.08))
    return np.ndarray((H,W,4),np.uint8,s.get_data()).copy()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.28*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2)-.35,0,1))[...,None]
_r=np.random.default_rng(3); GR=[cv2.GaussianBlur(_r.normal(0,1,(H,W)).astype(np.float32),(0,0),.9)[...,None]*.007 for _ in range(4)]
def zoomblur(im,s,n=14):
    o=np.zeros_like(im)
    for i in range(n): k=1+s*i/(n-1); o+=cv2.warpAffine(im,np.float32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return o/n
def shotat(t,e):
    r=e.shots[0]
    for s in e.shots:
        if t>=s[0]: r=s
    return r
def frame(t,e,scale=1.):
    sh=shotat(t,e); p=sh[1](t,e)
    if p["scene"]==0 and not p.get("nodof"): p["aafar"]=p["cz"]+p.get("dof",.7)+.95
    im,d=rr.render(p,int(W*scale),int(H*scale),1)
    if scale!=1: im=cv2.resize(im,(W,H)); d=cv2.resize(d,(W,H))
    im=im[...,::-1].copy(); sc=p["scene"]
    if sc in(0,5) and not p.get("nodof"):
        f=p["cz"]+p.get("dof",.7 if sc==0 else 1.5); w=1.1 if sc==0 else 3.; m=np.clip((d-f)/w,0,1); m=cv2.GaussianBlur(cv2.resize(m,(W//2,H//2)),(0,0),1.6); sm=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA); wt=np.clip(m,.02,1)[...,None]
        bl=cv2.GaussianBlur(sm*wt,(0,0),4.2)/cv2.GaussianBlur(wt,(0,0),4.2)[...,None]; M=np.minimum(cv2.resize(m,(W,H))[...,None],np.clip((d-f)/.25,0,1)[...,None]); im=im*(1-M)+cv2.resize(bl.astype(np.float32),(W,H))*M
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); im=im+cv2.resize(cv2.GaussianBlur(np.clip(q-.80,0,1),(0,0),9),(W,H))*.55
    zb=p.get("zb",0.)
    for s in e.shots[1:]:
        if len(s)>3 and s[3]=="hard": continue
        if 0<=t-s[0]<.2: zb=max(zb,.15*(1-(t-s[0])/.2))
        if 0<s[0]-t<.10: zb=max(zb,.12*(1-(s[0]-t)/.10))
    if zb>.004: im=zoomblur(im,zb)
    im=im*VG+GR[int(round(t*FPS))%4]; o=np.clip(im*255,0,255).astype(np.uint8); ov=overlay(t,e,sh,p); a=ov[...,3:].astype(np.uint16); return ((o.astype(np.uint16)*(255-a)+127)//255+ov[...,:3]).clip(0,255).astype(np.uint8)
def load(id):
    import importlib; M={}
    for n in range(1,13):
        if os.path.exists(f'/home/claude/v2/d3/k{n}.py'): M.update(importlib.import_module(f'k{n}').M)
    e=E(id); e.m=M[id]; e.shots=[((0. if i==0 else e.w(s[0]) if isinstance(s[0],str) else s[0]),*s[1:]) for i,s in enumerate(e.m["shots"])]; e.shots.sort(key=lambda s:s[0]); return e
def mix(e):
    import common as C, duomix as D_, soundfile, shutil; D=f"{OUT}/{e.id}"; os.makedirs(D,exist_ok=True)
    for f in("vo.wav","timeline.json"): shutil.copy(e.D+"/"+f,D)
    TL=C.Timeline(D+"/timeline.json"); ep=e.ep; mo={"G":(D_.G,"light"),"E":(D_.Em,"tense"),"W":(D_.WARN,"tense"),"U":(D_.G,"up")}
    sec=[(0 if i==0 else e.w(r),*mo[m]) for i,(r,m) in enumerate(ep["music"])]; ev=[(0.,"thud",.9),(0.,"whoosh",.7,.6)]+[(max(0,s[0]-.1),"whoosh",.55,.5) for s in e.shots[1:]]
    for r,*x in ep.get("sfx",[])+e.m.get("sfx",[]): ev.append((e.w(r) if isinstance(r,str) else r,*x))
    ev+=[(e.w(r),"thud",.45) for r,*_ in ep.get("stamps",[])]+[(e.w(r),"thud",.6) for r,*_ in ep.get("end",[])]+[(e.TOT-1.5,"pop",.4)]
    C.make_mix(TL,D,dict(bpm=112,seed=ep["seed"],arp_step=1,sections=sec,drops=[],sfx=ev))
if __name__=="__main__":
    e=load(sys.argv[1]); cmd=sys.argv[2]
    if cmd=="sheet": cv2.imwrite(sys.argv[3],np.hstack([cv2.resize(frame(float(x),e,.5),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[4:]]))
    elif cmd=="run":
        a,b,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; pr=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p {o}.tmp.mp4".split(),stdin=subprocess.PIPE)
        for i in range(a,b): pr.stdin.write(frame(i/FPS,e).tobytes())
        pr.stdin.close(); assert pr.wait()==0; os.rename(o+".tmp.mp4",o)
    elif cmd=="all":
        mix(e); D=f"{OUT}/{e.id}"; n=int(e.TOT*FPS); K=8; cs=[(i,n*i//K,n*(i+1)//K) for i in range(K)]
        from concurrent.futures import ThreadPoolExecutor
        new=max(os.path.getmtime(q) for q in __import__('glob').glob('/home/claude/v2/d3/[khfar]*.py'))
        def one(c):
            o=f"{D}/p{c[0]}.mp4"
            if os.path.exists(o) and os.path.getmtime(o)>new: return 0
            return subprocess.call([sys.executable,"film.py",e.id,"run",str(c[1]),str(c[2]),f"{D}/p{c[0]}.mp4"])
        with ThreadPoolExecutor(2) as ex: assert all(r==0 for r in ex.map(one,cs))
        open(D+"/l.txt","w").write("".join(f"file p{i}.mp4\n" for i in range(K))); f=f"{OUT}/{e.ep['date']}-{e.id}-3d.mp4"
        subprocess.run(f"ffmpeg -y -v error -f concat -safe 0 -i {D}/l.txt -i {D}/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -af loudnorm=I=-14:TP=-1.5:LRA=11 -shortest -movflags +faststart {f}.tmp.mp4",shell=True,check=True); os.rename(f+".tmp.mp4",f); print("built",f,round(os.path.getsize(f)/1e6,1),"MB",flush=True)
