import ctypes, numpy as np, subprocess, os, math
D="/home/claude/v2/d3"
ch="on x y z sc yaw lean roll bob hyaw hpitch hroll lx ly lz rx ry rz fly flz fry frz open wide smile brow bang blink lkx lky glow point bend hz hup frx flx frp flp kout leh reh kid suit".split()
N="scene T cx cy cz ax ay az croll fov expo gobo plant".split()+["C0_"+c for c in ch]+["C1_"+c for c in ch]+["C2_"+c for c in ch]+"hs hx hy hz hrx hry hrz beat atri hface hlegs hblink hlx hly flow boty fill tfill tfill0 pfill lead ldax lday ldaz ldbx ldby ldbz bare bgr bgg bgb floorn floory nocell nobench noskel night lpx lpy lpz aafar".split()
h="enum{"+",".join(N)+",NP};\n"
if not os.path.exists(D+"/params2.h") or open(D+"/params2.h").read()!=h: open(D+"/params2.h","w").write(h)
def build(): subprocess.run(f"g++ -O3 -ffast-math -fsingle-precision-constant -march=native -mprefer-vector-width=512 -Wno-psabi -Wno-ignored-attributes -shared -fPIC -o {D}/r2_new.so {D}/r2.cpp",shell=True,check=True); os.replace(D+"/r2_new.so",D+"/r2.so")
_l=None
CD=dict(on=1,sc=1,lx=-.30,ly=.62,lz=.06,rx=.30,ry=.62,rz=.06,wide=.085,smile=.8,lkx=0,lky=0,leh=-.5,reh=-.5)
BD=dict(cx=0,cy=1.2,cz=4,ay=1.1,fov=2.4,expo=.78,gobo=1,plant=1,boty=-9,bgr=.05,bgg=.10,bgb=.17,floorn=0,floory=0,lpx=0,lpy=1,lpz=0)
def render(p,w=1080,h=1920,aa=1):
    global _l
    if _l is None: _l=ctypes.CDLL(D+"/r2.so")
    q=dict(BD)
    for k,v in p.items():
        if k=="L": continue
        if k in("C0","C1","C2"):
            for a,b in {**CD,**v}.items(): q[k+"_"+a]=b
        else: q[k]=v
    a=np.zeros(len(N),np.float32)
    for k,v in q.items():
        if k in("nodof","dof","zb"): continue
        a[N.index(k)]=v
    o=np.zeros((h,w,3),np.float32); d=np.zeros((h,w),np.float32)
    f=lambda x:x.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
    gs=p.get('L') or []; G=np.zeros((max(1,len(gs)),20),np.float32); pr=[]
    for i,g in enumerate(gs): G[i,:19]=g.head(len(pr)); pr+=g.rows()
    PL=np.asarray(pr if pr else [[0]*24],np.float32)
    _l.render(f(G),len(gs),f(PL),f(a),w,h,f(o),f(d),aa); return o,d
