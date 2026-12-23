import ctypes, numpy as np, subprocess, os, math
D="/home/claude/v2/d3"
ch="on x y z sc yaw lean roll bob hyaw hpitch hroll lx ly lz rx ry rz fly flz fry frz open wide smile brow bang blink lkx lky glow point".split()
N="scene T cx cy cz ax ay az croll fov expo gobo plant".split()+["C0_"+c for c in ch]+["C1_"+c for c in ch]+"hs hx hy hz hrx hry hrz beat atri hface hlegs hblink hlx hly flow boty fill tfill tfill0 pfill lead ldax lday ldaz ldbx ldby ldbz".split()
h="enum{"+",".join(N)+",NP};\n"
if not os.path.exists(D+"/params.h") or open(D+"/params.h").read()!=h: open(D+"/params.h","w").write(h)
def build(): subprocess.run(f"g++ -O3 -ffast-math -fsingle-precision-constant -march=native -mprefer-vector-width=512 -Wno-psabi -Wno-ignored-attributes -shared -fPIC -o {D}/r.so {D}/r.cpp",shell=True,check=True)
_l=None
CD=dict(on=1,sc=1,lx=-.30,ly=.62,lz=.06,rx=.30,ry=.62,rz=.06,wide=.085,smile=.8,lkx=0,lky=0)
BD=dict(cx=0,cy=1.2,cz=4,ay=1.1,fov=2.4,expo=.78,gobo=1,plant=1,boty=-9)
def render(p,w=1080,h=1920,aa=1):
    global _l
    if _l is None: _l=ctypes.CDLL(D+"/r.so")
    q=dict(BD)
    for k,v in p.items():
        if k in("C0","C1"):
            for a,b in {**CD,**v}.items(): q[k+"_"+a]=b
        else: q[k]=v
    a=np.zeros(len(N),np.float32)
    for k,v in q.items(): a[N.index(k)]=v
    o=np.zeros((h,w,3),np.float32); d=np.zeros((h,w),np.float32)
    f=lambda x:x.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
    _l.render(f(a),w,h,f(o),f(d),aa); return o,d
