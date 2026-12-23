"""3D building kit: primitives, groups, anatomy models. Units: metres-ish."""
import math, numpy as np
I3=np.eye(3)
def Rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
v=lambda *x: np.array(x,float)
def al(d):
    """rotation taking +y to direction d"""
    d=np.asarray(d,float); d=d/np.linalg.norm(d); x=np.cross(d,[0,0,1.]) if abs(d[2])<.9 else np.cross(d,[1.,0,0]); x/=np.linalg.norm(x); return np.stack([x,d,np.cross(x,d)],1)
class P:
    def __init__(s,ty,a,b,r0,r1,col,R=I3,sub=0): s.ty,s.a,s.b,s.r0,s.r1,s.col,s.R,s.sub=ty,np.asarray(a,float),np.asarray(b,float),r0,r1,col,np.asarray(R,float),sub
    def tf(s,M,t,k):
        M=np.asarray(M); q=P(s.ty,M@s.a*k+t,(M@s.b*k+t) if s.ty==0 else s.b*k,(s.r0 if s.sub==2 else s.r0*k),(s.r1 if s.sub==2 else s.r1*k),s.col,M@s.R,s.sub); return q
    def row(s): return [s.ty,s.sub,*s.col,*s.a,*s.b,s.r0,s.r1,*s.R.T.flatten(),0,0]
    def bs(s):
        if s.ty==0: return (s.a+s.b)/2,np.linalg.norm(s.a-s.b)/2+max(s.r0,s.r1)
        if s.ty==1: return s.a,max(s.b)
        if s.ty==2: return s.a,float(np.linalg.norm(s.b))
        if s.ty==3: return s.a,s.r0+s.r1
        return s.a,math.hypot(s.b[0],s.b[1])
def cap(a,b,ra,rb=None,col=(1,1,1),sub=0): return P(0,a,b,ra,ra if rb is None else rb,col,I3,sub)
def ell(c,r,col=(1,1,1),R=I3,sub=0): return P(1,c,r,0,0,col,R,sub)
def box(c,h,rd=.01,col=(1,1,1),R=I3,sub=0): return P(2,c,h,rd,0,col,R,sub)
def tor(c,R0,r,col=(1,1,1),R=I3,sub=0): return P(3,c,(0,0,0),R0,r,col,R,sub)
def paint(c,r,col,st=1.,em=.5,R=I3): return P(1,c,r,em,st,col,R,2)
def cyl(c,r,h,rd=.01,col=(1,1,1),R=I3,sub=0): return P(4,c,(r,h,0),rd,0,col,R,sub)
def spline(pts,n=5):
    pts=[np.asarray(p,float) for p in pts]; o=[]; m=len(pts)
    for j in range(m-1):
        a,b,c,d=pts[max(j-1,0)],pts[j],pts[j+1],pts[min(j+2,m-1)]
        for k in range(n): u=k/n; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o.append(pts[-1]); return o
def chain(pts,ra,rb=None,col=(1,1,1),n=5,prof=None):
    q=spline(pts,n) if n else [np.asarray(p,float) for p in pts]; rb=ra if rb is None else rb; N=len(q)-1
    f=prof or (lambda u: ra+(rb-ra)*u); return [cap(q[i],q[i+1],f(i/N),f((i+1)/N),col) for i in range(N)]
class G:
    def __init__(s,prims,k=0,tex=0,gl=.3,ss=0,em=0,ghost=0,dir=(0,1,0),fr=40,amp=.002,ks=.01):
        s.p=[p for p in prims if not p.sub]+[p for p in prims if p.sub]; s.a=(k,tex,gl,ss,em,ghost); s.dir=np.asarray(dir,float); s.t=(fr,amp,ks)
    def tf(s,M=I3,t=(0,0,0),k=1.):
        g=G.__new__(G); t=np.asarray(t,float); g.p=[p.tf(M,t,k) for p in s.p]; a=s.a; g.a=(a[0]*k,*a[1:]); g.dir=np.asarray(M)@s.dir; g.t=(s.t[0]/k,s.t[1]*k,s.t[2]*k); return g
    def head(s,i0):
        b=[p.bs() for p in s.p if not p.sub]; lo=np.min([c-r for c,r in b],0); hi=np.max([c+r for c,r in b],0); c=(lo+hi)/2; r=max(np.linalg.norm(c-q)+w for q,w in b)
        return [i0,len(s.p),*s.a[:3],s.a[3],s.a[4],s.a[5],*c,r+s.a[0]*.3+s.t[1],*s.dir,s.t[0],s.t[1],s.t[2],0]
    def rows(s): return [p.row() for p in s.p]
def TF(gs,M=I3,t=(0,0,0),k=1.): return [g.tf(M,t,k) for g in gs]
# palette
BONE=(.90,.83,.68); CART=(.62,.80,.90); MUS=(.70,.09,.07); MUSD=(.42,.04,.05); TEN=(.93,.90,.84); NRV=(1.0,.78,.10); ART=(.85,.06,.05); VEIN=(.14,.20,.62); SKIN=(.93,.62,.45); FAT=(.96,.76,.35); BRAIN=(.92,.52,.50); GRN=(.10,.72,.35); RED=(.90,.08,.08); BLU=(.10,.45,.90); WHT=(.94,.95,.96)
def bones(p,**k): return G(p,**{**dict(k=.02,tex=2,gl=.3,ss=.25,fr=30,amp=.0015),**k})
def muscle(pts,r,col=MUS,peak=.45,tend=.25,dir=None,n=4,fr=None,k=.02,**kw):
    """spindle shaped belly with tendon ends"""
    q=spline(pts,n); N=len(q)-1
    def f(u): b=math.sin(math.pi*min(1,max(0,u))**(math.log(.5)/math.log(peak)))**.9 if 0<u<1 else 0; return r*(tend+(1-tend)*b)
    pr=[]
    for i in range(N):
        a,b=i/N,(i+1)/N; w=min(1,max(0,(min((a+b)/2,1-(a+b)/2)-.03)/.12)); c=tuple(TEN[j]+(col[j]-TEN[j])*w for j in range(3)); pr.append(cap(q[i],q[i+1],f(a),f(b),c))
    d=np.asarray(pts[-1],float)-np.asarray(pts[0],float); return G(pr,k=k,tex=1,gl=.55,ss=.4,dir=dir if dir is not None else d,fr=fr or 15./r,amp=r*.022,**kw)
def nerve(pts,r=.012,col=NRV,n=5,em=.12,**k): return G(chain(pts,r,col=col,n=n),k=.0,gl=.5,em=em,**k)
def pulse(pts,u,r=.03,col=(1,.95,.55),em=1.6,n=5):
    q=spline(pts,n); x=max(0,min(1,u))*(len(q)-1); i=min(int(x),len(q)-2); c=q[i]+(q[i+1]-q[i])*(x-i); return G([ell(c,(r,r,r),col)],em=em,gl=.1)
def pathpt(pts,u,n=5):
    q=spline(pts,n); x=max(0,min(1,u))*(len(q)-1); i=min(int(x),len(q)-2); return q[i]+(q[i+1]-q[i])*(x-i)
def longbone(a,b,r,e0,e1,col=BONE):
    a,b=np.asarray(a,float),np.asarray(b,float); return [cap(a,b,r,r,col),ell(a,(e0,)*3,col),ell(b,(e1,)*3,col)]
# ------------------------------------------------------------ hand + forearm. palm faces +z, fingers +y, wrist at origin, thumb on +x
def handpose(curl=(0,0,0,0),thumb=0.,opp=0.,spread=1.):
    """returns joint chains for 5 digits: thumb first"""
    base=[v(.036,.095,0),v(.012,.100,.0),v(-.012,.097,0),v(-.034,.088,0)]; L=[(.044,.027,.021),(.049,.030,.022),(.045,.028,.021),(.035,.021,.019)]; out=[]
    fan=[-.10,-.02,.07,.17]
    for b,l,c,fa in zip(base,L,curl,fan):
        p=[b]; a=0
        for i,s in enumerate(l): a+=c*(1.25 if i<2 else .8); d=v(0,math.cos(a),math.sin(a)); d=Rz(fa*spread*(1 if c<.4 else .3))@d; p.append(p[-1]+d*s)
        out.append(p)
    # thumb: opp 0 = out to the side, 1 = across the palm
    t0=v(.030,.022,.008); d1=v(.75-.55*opp,.62,.25+.75*opp); d1/=np.linalg.norm(d1); d2=v(.45-1.15*opp,.85-.10*opp,.10+.45*opp+.0); d2/=np.linalg.norm(d2)
    d3=v(.32-1.35*opp,.92-.35*opp,.05+.1*opp+thumb*.6); d3/=np.linalg.norm(d3); p=[t0,t0+d1*.042,t0+d1*.042+d2*.034,t0+d1*.042+d2*.034+d3*.027]
    return [p]+out
def hand_skin(J,col=SKIN,ghost=0,em=0,forearm=.26,W=I3,elbow=True,**kw):
    """hand primitives; forearm goes from wrist by -y in frame W (wrist flexion)"""
    p=[box((.0,.052,0),(.042,.046,.0135),.013,col),ell((-.024,.045,.008),(.018,.036,.014),col),ell((.026,.034,.010),(.020,.032,.017),col),cap((0,0,0),(0,.03,0),.023,.026,col)]
    for i,f in enumerate(J):
        r=(.0125,.0095,.0098,.0094,.0083)[i]; 
        for a,b in zip(f,f[1:]): p.append(cap(a,b,r,r*.93,col))
    W=np.asarray(W); fw=[cap((0,0,0),W@v(0,-.05,0),.0215,.024,col),cap(W@v(0,-.05,0),W@v(0,-forearm*.62,0),.024,.037,col),cap(W@v(0,-forearm*.62,0),W@v(0,-forearm,0),.037,.034,col)]
    return G(p+fw,k=.0065,gl=.22,ss=.7,em=em,ghost=ghost,**kw)
def nails(J,col=(.98,.78,.70)):
    o=[]
    for i,f in enumerate(J):
        d=f[-1]-f[-2]; d/=np.linalg.norm(d); n=np.cross([1,0,0],d) if i else np.cross(v(.3,0,1),d); n/=np.linalg.norm(n); R=np.stack([np.cross(d,n),d,n],1); s=-1 if n[2]>0 and i else 1
        o.append(ell(f[-1]+d*.003+n*s*.0072*(1.2 if i==0 else 1),(.0058,.0078,.0028),col,R))
    return G(o,gl=.7)
def hand_bones(J,W=I3,forearm=.26):
    W=np.asarray(W); p=[]
    for i,f in enumerate(J):
        if i: p+= [cap(v((.022,.007,-.008,-.022)[i-1],.026,0),f[0]*v(1,.97,1),.0042,.0045,BONE),ell(f[0],(.0068,)*3,BONE)]
        for a,b in zip(f,f[1:]): p+=[cap(a+(b-a)*.12,a+(b-a)*.88,.0040,.0036,BONE),ell(a+(b-a)*.93,(.0056,)*3,BONE),ell(a+(b-a)*.10,(.0055,)*3,BONE)]
    c=[ell((x,y,0),(.0085,.0075,.0075),BONE) for x,y in((.017,.006),(.004,.004),(-.010,.005),(.020,.018),(.007,.019),(-.005,.019),(-.017,.017))]
    fa=[cap(W@v(.013,-.012,0),W@v(.016,-forearm*.95,0),.0085,.0075,BONE),ell(W@v(.013,-.010,0),(.013,.011,.010),BONE),cap(W@v(-.014,-.014,0),W@v(-.014,-forearm,0),.0060,.0095,BONE),ell(W@v(-.014,-.012,0),(.008,.008,.008),BONE)]
    return [bones(p,k=.003,fr=160,amp=.0002),bones(c,k=.001,fr=160,amp=.0002),bones(fa,k=.004,fr=160,amp=.0002)]
# ------------------------------------------------------------ skeleton (standing, feet at y=0, height ~1.75) as groups
def skeleton(col=BONE,ribs=True,baby=0.):
    b=lambda p,k=.02,**kw: bones(p,k=k,fr=40,amp=.0008,**kw); g=[]
    hs=1+.75*baby; hy=1.60
    g.append(b([ell((0,hy+.02*baby,-.01),(.075*hs,.090*hs,.095*hs),col),box((0,hy-.075*hs,.040*hs),(.042*hs,.035*hs,.038*hs),.018,col),ell((.030*hs,hy-.008,.085*hs),(.020*hs,.020*hs,.03*hs),col,sub=1),ell((-.030*hs,hy-.008,.085*hs),(.020*hs,.020*hs,.03*hs),col,sub=1),ell((0,hy-.040*hs,.090*hs),(.009*hs,.014*hs,.03*hs),col,sub=1)],.025,ks=.008))
    sp=[cyl((0,.98+i*.0235,-.03-.02*math.sin(i*.29)),.017,.0085,.004,col) for i in range(23)]; g.append(b(sp,.004)); g.append(b([cap((0,.98+i*.0235,-.05-.02*math.sin(i*.29)),(0,.972+i*.0235,-.075-.02*math.sin(i*.29)),.005,.004,col) for i in range(23)],.004))
    if ribs:
        for h in range(2):
            r=[]
            for i in range(h*5,h*5+5):
                w=.088+.034*math.sin((i+1)*.30); y=1.42-i*.030
                for s in(-1,1):
                    q=[v(s*.015,y+.02,-.055),v(s*w*.75,y+.022,-.075),v(s*w,y,-.01),v(s*w*.80,y-.026,.062),v(s*.018,y-.022+.012*(i>5),.082)]; r+=chain(q,.0062,.0058,col,n=2)
            g.append(b(r,.002))
        g.append(b([box((0,1.33,.082),(.014,.085,.006),.006,col)],.01))
    for s in(-1,1):
        g.append(b([*chain([(s*.012,1.425,.07),(s*.08,1.44,.05),(s*.155,1.435,-.01)],.0075,col=col,n=2),box((s*.095,1.34,-.085),(.045,.065,.005),.005,col,Rz(s*.2)@Ry(-s*.3))],.008))
        g.append(b([*longbone((s*.165,1.41,-.02),(s*.20,1.12,-.015),.0125,.024,.020,col)],.02)); g.append(b([cap((s*.194,1.10,-.015),(s*.232,.865,.02),.0075,.007,col),cap((s*.21,1.105,-.015),(s*.25,.86,.02),.008,.009,col)],.004))
        h=[ell((s*.243,.845,.024),(.018,.014,.010),col)]
        for f in range(4): x=.232+f*.009; h+=[cap((s*x,.835,.026),(s*(x+.002+f*.002),.755-abs(f-1.3)*.008,.034),.0042,.003,col)]
        h.append(cap((s*.232,.84,.03),(s*.222,.79,.055),.0042,.0035,col)); g.append(b(h,.004))
        g.append(b([ell((s*.065,.955,-.01),(.062,.055,.022),col,Rz(s*.5)@Ry(-s*.5)),ell((s*.045,.875,.012),(.030,.028,.018),col)],.02))
        g.append(b([ell((s*.092,.905,-.0),(.023,)*3,col),cap((s*.092,.905,0),(s*.125,.875,0),.012,.014,col),cap((s*.125,.875,0),(s*.088,.50,.01),.0165,.0145,col),ell((s*.100,.49,.008),(.022,.022,.024),col),ell((s*.074,.49,.008),(.020,.022,.024),col)],.02))
        g.append(b([ell((s*.086,.445,.008),(.038,.016,.026),col),cap((s*.084,.44,.008),(s*.082,.085,0),.0145,.011,col),cap((s*.112,.425,-.008),(s*.100,.075,-.005),.006,.0065,col),ell((s*.086,.505,.042),(.017,.019,.008),col)],.012))
        g.append(b([ell((s*.086,.045,-.015),(.020,.022,.038),col),*[cap((s*(.072+.012*i),.035,.03),(s*(.068+.017*i),.014,.135-.012*i),.007,.0055,col) for i in range(5)]],.010))
    g.append(b([box((0,.945,-.045),(.036,.045,.014),.012,col,Rx(-.3)),cap((0,.90,-.055),(0,.865,-.035),.010,.005,col)],.01))
    return g
def brain(c=BRAIN,cc=(.80,.42,.42),amp=.022,seg=None):
    """facing -x... front = +z ; radius about .5. seg: optional list of (centre, radius, colour) hot spots as separate groups"""
    hem=[]
    for s in(-1,1):
        hem.append(G([ell((s*.185,.06,.02),(.205,.29,.44),c),ell((s*.20,-.06,.22),(.19,.21,.22),c),ell((s*.25,-.13,.03),(.13,.13,.30),c),ell((s*.17,.02,-.27),(.18,.24,.20),c)],k=.10,tex=3,gl=.6,ss=.6,fr=16,amp=amp))
    return hem+[G([ell((-.13,-.25,-.26),(.16,.11,.14),cc),ell((.13,-.25,-.26),(.16,.11,.14),cc)],k=.04,tex=5,gl=.5,ss=.5,dir=(0,1,.2),fr=95,amp=.004),G([cap((0,-.10,-.05),(0,-.30,-.12),.075,.07,(.88,.62,.55)),cap((0,-.30,-.12),(0,-.62,-.20),.065,.045,(.88,.62,.55))],k=.05,gl=.5,ss=.5)]

def sk(H,K,A,foot=(1,0,0),ghost=0,em=.10,col=SKIN,calf=.055):
    """leg skin. H hip K knee A ankle; foot = toe direction"""
    H,K,A=[np.asarray(x,float) for x in(H,K,A)]; f=np.asarray(foot,float); f/=np.linalg.norm(f); d=(A-K)/np.linalg.norm(A-K); b=-f+d*np.dot(f,d); b/=max(1e-6,np.linalg.norm(b)); lat=np.cross(d,b)
    s=[cap(H,(H+K)/2,.088,.076,col),cap((H+K)/2,K,.076,.056,col),cap(K,K+(A-K)*.3,.052,.050,col),cap(K+(A-K)*.12+b*.012,K+(A-K)*.45+b*.016,.046,.046,col),cap(K+(A-K)*.45+b*.01,A,.046,.030,col)]
    u=np.cross(f,lat); u=u if np.dot(u,d)>0 else -u; hl=A-f*.030+u*.030; to=A+f*.150+u*.044
    s+=[ell(hl,(.034,.034,.034),col),cap(A+u*.01,A+f*.085+u*.034,.032,.026,col)]
    for i in range(5): w=(i-2)*.0165; s.append(cap(A+f*.06+u*.040+lat*w*.8,to+f*(.018-abs(i-.6)*.009)+lat*w*1.15,.017,.0105 if i else .014,col))
    return G(s,k=.022,gl=.22,ss=.7,em=em,ghost=ghost)
def legbones(H,K,A,foot=(1,0,0)):
    H,K,A=[np.asarray(x,float) for x in(H,K,A)]; f=np.asarray(foot,float); f/=np.linalg.norm(f); d=(A-K)/np.linalg.norm(A-K); b=-f+d*np.dot(f,d); b/=max(1e-6,np.linalg.norm(b)); lat=np.cross(d,b); u=np.cross(f,lat); u=u if np.dot(u,d)>0 else -u; o=K-H; o/=np.linalg.norm(o)
    p=[cap(H,K-o*.03,.0165,.0165,BONE),ell(K-o*.02+lat*.017,(.024,.024,.024),BONE),ell(K-o*.02-lat*.017,(.024,.024,.024),BONE)]
    q=[ell(K+d*.022,(.036,.017,.036),BONE,al(d)),cap(K+d*.03,A-d*.015,.0145,.0115,BONE),ell(A-d*.010,(.021,.015,.021),BONE,al(d)),cap(K+d*.045+lat*.028+b*.01,A+lat*.022,.0062,.0070,BONE)]
    kn=np.cross(lat,o); kn=kn if np.dot(kn,b)<0 else -kn; q2=[ell(K+kn*.046-o*.006,(.018,.021,.011),BONE,np.stack([lat,o,kn],1))]
    F=[ell(A-f*.028+u*.030,(.021,.021,.034),BONE,al(-u)),ell(A+u*.012+f*.006,(.020,.018,.022),BONE)]
    for i in range(5): w=(i-2)*.0145; a=A+f*.040+u*.026+lat*w*.8; m=A+f*(.108-.006*i)+u*.044+lat*w*1.1; F+=[cap(a,m,.0065,.0055,BONE),cap(m,m+f*.040,.0056,.0045,BONE)]
    return [bones(p,k=.02,fr=60,amp=.0006),bones(q,k=.012,fr=60,amp=.0006),bones(q2,fr=60,amp=.0004),bones(F,k=.007,fr=60,amp=.0004)]
def pelvis(col=BONE):
    p=[]
    for s in(-1,1): p+=[ell((s*.105,.055,-.01),(.082,.088,.022),col,Rz(s*.45)@Ry(-s*.65)),ell((s*.118,.112,-.015),(.075,.024,.022),col,Rz(-s*.32)@Ry(-s*.6)),cap((s*.085,-.01,.0),(s*.088,-.055,.012),.036,.032,col),cap((s*.085,-.055,.02),(s*.018,-.070,.055),.018,.015,col),cap((s*.080,-.07,.0),(s*.062,-.13,-.005),.024,.022,col),cap((s*.062,-.13,.0),(s*.016,-.085,.05),.015,.012,col)]
    A=bones(p,k=.022,fr=45,amp=.0008); S=bones([box((0,.075,-.055),(.048,.026,.026),.018,col,Rx(-.25)),box((0,.025,-.072),(.036,.032,.018),.015,col,Rx(-.35)),box((0,-.025,-.078),(.022,.026,.013),.011,col,Rx(-.1)),cap((0,-.05,-.075),(0,-.085,-.055),.011,.005,col)],k=.02,fr=45,amp=.0008)
    pub=G([ell((0,-.077,.055),(.012,.020,.012),CART)],gl=.6,ss=.4); return [A,S,pub]
def vertebra(y=0,k=1.,col=BONE,z=0,R=I3):
    p=[cyl((0,0,.0),.030,.016,.007,col),cap((-.018,0,-.03),(-.018,0,-.05),.008,.008,col),cap((.018,0,-.03),(.018,0,-.05),.008,.008,col),cap((-.02,0,-.052),(.02,0,-.052),.008,.008,col),cap((0,0,-.055),(0,-.014,-.098),.0075,.006,col),cap((-.02,0,-.048),(-.058,.006,-.055),.007,.005,col),cap((.02,0,-.048),(.058,.006,-.055),.007,.005,col)]
    return bones(p,k=.007,fr=70,amp=.0005).tf(R,(0,y,z),k)
def spine(n=6,gap=.046,col=BONE,curve=lambda u:0.,disc=True):
    o=[]
    for i in range(n):
        y=(i-(n-1)/2)*gap; o.append(vertebra(y,1.,col,curve(y)))
        if disc and i<n-1: o.append(G([cyl((0,y+gap/2,curve(y+gap/2)),.0285,.0065,.005,CART)],gl=.6,ss=.4))
    return o
def arrow3(a,b,r=.012,col=RED,em=.4):
    a,b=np.asarray(a,float),np.asarray(b,float); d=(b-a)/np.linalg.norm(b-a); h=b-d*r*4; return G([cap(a,h,r,r,col),cap(h,b-d*r*.4,r*2.3,r*.25,col)],em=em,gl=.5)
def seat(c,h,col=(.45,.27,.14)): return G([box(c,h,.012,col)],tex=6,gl=.4,dir=(1,0,0))
