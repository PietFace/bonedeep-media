#include <cstdlib>
// Packet (16 rays) signed-distance renderer for Bone Deep 3D
#include <immintrin.h>
#include <math.h>
#include <string.h>
#include <vector>
#include <algorithm>
#include "params2.h"
typedef float V __attribute__((vector_size(64)));
typedef int I __attribute__((vector_size(64)));
#define IN static inline __attribute__((always_inline))
IN V S(float f){return _mm512_set1_ps(f);}
IN V vmin(V a,V b){return _mm512_min_ps(a,b);} IN V vmax(V a,V b){return _mm512_max_ps(a,b);}
IN V vmin(V a,float b){return vmin(a,S(b));} IN V vmax(V a,float b){return vmax(a,S(b));}
IN V vabs(V a){return _mm512_abs_ps(a);} IN V vsqrt(V a){return _mm512_sqrt_ps(vmax(a,1e-12f));}
IN V sat(V a){return vmin(vmax(a,0.f),1.f);} IN V vfl(V a){return _mm512_roundscale_ps(a,1);}
IN V vround(V a){return _mm512_roundscale_ps(a,0);}
IN V mix(V a,V b,V k){return a+(b-a)*k;} IN V sst(float a,float b,V x){V k=sat((x-a)/(b-a));return k*k*(3.f-2.f*k);}
IN V vsin(V x){x=x*(1.f/6.2831853f);x=x-vround(x);V y=x*(8.f-16.f*vabs(x));return y*(.775f+.225f*vabs(y));}
IN V vcos(V x){return vsin(x+1.5707963f);}
IN V vexp(V x){return _mm512_scalef_ps(({V z=x*1.442695f;V f=z-vfl(z);1.f+f*(.6951f+f*(.2276f+f*.0773f));}),vfl(x*1.442695f));}
IN bool any(V a,float lim){return _mm512_cmp_ps_mask(a,S(lim),_CMP_LT_OQ)!=0;}
struct F3{float x,y,z;}; struct V3{V x,y,z;};
IN F3 operator+(F3 a,F3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};} IN F3 operator-(F3 a,F3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};} IN F3 operator*(F3 a,float k){return{a.x*k,a.y*k,a.z*k};}
IN float dot(F3 a,F3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} IN float len(F3 a){return sqrtf(dot(a,a));} IN F3 nrm(F3 a){return a*(1/len(a));}
IN F3 cross(F3 a,F3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
IN F3 lerp(F3 a,F3 b,float k){return a+(b-a)*k;}
IN V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};} IN V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
IN V3 operator-(V3 a,F3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};} IN V3 operator+(V3 a,F3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
IN V3 operator*(V3 a,V k){return{a.x*k,a.y*k,a.z*k};} IN V3 operator*(V3 a,V3 b){return{a.x*b.x,a.y*b.y,a.z*b.z};} IN V3 operator*(V3 a,float k){return{a.x*k,a.y*k,a.z*k};}
IN V dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} IN V dot(V3 a,F3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} IN V len(V3 a){return vsqrt(dot(a,a));}
IN V3 nrm(V3 a){return a*(1.f/len(a));} IN V3 C3(float a,float b,float c){return{S(a),S(b),S(c)};} IN V3 mix(V3 a,V3 b,V k){return a+(b-a)*k;}
struct M3{F3 a,b,c;}; // rows
IN V3 mul(const M3&m,V3 p){return{dot(p,m.a),dot(p,m.b),dot(p,m.c)};} IN F3 mul(const M3&m,F3 p){return{dot(p,m.a),dot(p,m.b),dot(p,m.c)};}
IN F3 tmul(const M3&m,F3 p){return m.a*p.x+m.b*p.y+m.c*p.z;}
IN M3 mm(const M3&A,const M3&B){return{tmul(B,A.a),tmul(B,A.b),tmul(B,A.c)};}
// world->local rotations
IN M3 rY(float a){float c=cosf(a),s=sinf(a);return{{c,0,-s},{0,1,0},{s,0,c}};}  // local +z points to world (sin a,0,cos a)
IN M3 rX(float a){float c=cosf(a),s=sinf(a);return{{1,0,0},{0,c,s},{0,-s,c}};}
IN M3 rZ(float a){float c=cosf(a),s=sinf(a);return{{c,s,0},{-s,c,0},{0,0,1}};}
// prims
IN V sph(V3 p,F3 c,float r){return len(p-c)-r;}
IN V ell(V3 p,F3 c,F3 r){V3 q=p-c;V3 a={q.x/r.x,q.y/r.y,q.z/r.z};V3 b={a.x/r.x,a.y/r.y,a.z/r.z};V k=len(a);return k*(k-1.f)/len(b);}
IN V cap(V3 p,F3 a,F3 b,float ra,float rb){F3 d=b-a;V3 q=p-a;V h=sat(dot(q,d)/(dot(d,d)+1e-9f));return len(V3{q.x-d.x*h,q.y-d.y*h,q.z-d.z*h})-(ra+(rb-ra)*h);}
IN V box(V3 p,F3 c,F3 b,float r){V3 q=p-c;V x=vabs(q.x)-(b.x-r),y=vabs(q.y)-(b.y-r),z=vabs(q.z)-(b.z-r);
 return vsqrt(vmax(x,0.f)*vmax(x,0.f)+vmax(y,0.f)*vmax(y,0.f)+vmax(z,0.f)*vmax(z,0.f))+vmin(vmax(x,vmax(y,z)),0.f)-r;}
IN V smin(V a,V b,float k){V h=vmax(k-vabs(a-b),0.f)/k;return vmin(a,b)-h*h*k*.25f;}
IN V smax(V a,V b,float k){V h=vmax(k-vabs(a-b),0.f)/k;return vmax(a,b)+h*h*k*.25f;}
IN V noise(V3 p){return (vsin(p.x*1.7f+vsin(p.y*2.3f+1.f)*1.3f)+vsin(p.y*2.1f+vsin(p.z*1.9f)*1.4f+2.f)+vsin(p.z*2.4f+vsin(p.x*2.6f)*1.2f+4.f))*.333f;}
IN V hash(V n){V s=vsin(n*12.9898f)*43.758f;return s-vfl(s);}
struct Hit{V d;V3 col;V gl,ss,em;};
template<bool C> IN void add(Hit&h,V d,V3 c,float gl=.2f,float ss=0,float em=0){
 if(C){I m=d<h.d;h.col.x=m?c.x:h.col.x;h.col.y=m?c.y:h.col.y;h.col.z=m?c.z:h.col.z;h.gl=m?S(gl):h.gl;h.ss=m?S(ss):h.ss;h.em=m?S(em):h.em;}
 h.d=vmin(h.d,d);}
IN float vmaxs(Hit&){return .30f;}
IN void add2(Hit&h,Hit&k){I m=k.d<h.d;h.col.x=m?k.col.x:h.col.x;h.col.y=m?k.col.y:h.col.y;h.col.z=m?k.col.z:h.col.z;h.gl=m?k.gl:h.gl;h.ss=m?k.ss:h.ss;h.em=m?k.em:h.em;h.d=vmin(h.d,k.d);}
static float P[NP]; static int SC;
// ---------------------------------------------------------------- characters
struct Ch{int on,phy;F3 pos;float sc;M3 R,H;F3 hc,sh[2],el[2],ha[2],hip[2],kn[2],ft[2];float open,wide,smile,brow,bang,blink;F3 look;float glow,point;F3 hd[2],hs[2],hn[2];M3 fp[2];F3 bc;float br;float lean,bend,hz,baby,kid,suit;F3 hp;M3 B;};
static Ch ch[3];
static F3 ik(F3 a,F3&b,float l1,float l2,F3 hint){F3 d=b-a;float L=len(d),mx=(l1+l2)*.995f;if(L>mx){b=a+d*(mx/L);d=b-a;L=mx;}
 float x=(l1*l1-l2*l2+L*L)/(2*L),h=sqrtf(fmaxf(l1*l1-x*x,0));F3 n=d*(1/L);F3 u=nrm(hint-n*dot(hint,n));return a+n*x+u*h;}
static void setch(int i){Ch&c=ch[i];const float*q=P+(i==2?C2_on:i?C1_on:C0_on);
#define Q(n) q[C0_##n-C0_on]
 c.on=Q(on)>.5f;c.phy=i==1;c.kid=Q(kid);c.suit=Q(suit);c.baby=i==2&&c.kid<.5f;c.bend=Q(bend);c.hz=Q(hz);if(!c.on)return;c.pos={Q(x),Q(y),Q(z)};c.sc=Q(sc)*(i==1?1.08f:1.f);c.lean=Q(lean);c.R=mm(rZ(Q(roll)),mm(rX(Q(lean)),rY(Q(yaw))));
 c.H=mm(rZ(Q(hroll)),mm(rX(Q(hpitch)),rY(Q(hyaw))));c.hp={0,.60f+Q(bob),Q(hz)};c.B=rX(c.bend);auto TB=[&](F3 v){return tmul(c.B,v-F3{0,.60f,0})+c.hp;};c.hc=TB({0,1.40f,.02f});c.H=mm(c.H,rX(c.bend*(1-Q(hup))));
 for(int s=0;s<2;s++){float g=s?1:-1;c.sh[s]=TB({g*.205f,1.00f,0});c.ha[s]=s?F3{Q(rx),Q(ry),Q(rz)}:F3{Q(lx),Q(ly),Q(lz)};c.el[s]=ik(c.sh[s],c.ha[s],.235f,.235f,{g*.8f,s?Q(reh):Q(leh),-.5f});
  c.hip[s]={g*.095f,.56f+Q(bob),Q(hz)};c.ft[s]=s?F3{g*.12f+Q(frx),Q(fry),Q(frz)}:F3{g*.12f+Q(flx),Q(fly),Q(flz)};c.ft[s].y+=.075f;c.kn[s]=ik(c.hip[s],c.ft[s],.26f,.26f,{g*(.1f+Q(kout)),0,1});c.fp[s]=rX(s?Q(frp):Q(flp));
  F3 d=nrm(c.ha[s]-c.el[s]);F3 n=nrm(cross(d,{0,.3f,1}));if(n.x*g<0&&0)n=n*-1;c.hd[s]=d;c.hs[s]=n;c.hn[s]=cross(n,d);}
 c.open=Q(open);c.wide=Q(wide);c.smile=Q(smile);c.brow=Q(brow);c.bang=Q(bang);c.blink=Q(blink);c.look=nrm({Q(lkx),Q(lky),1});c.glow=Q(glow);c.point=Q(point);{F3 pp[9]={c.hc,c.hp,c.ha[0],c.ha[1],c.el[0],c.el[1],c.ft[0],c.ft[1],{0,.3f,0}};const float rr_[9]={.50f,.42f,.20f,.20f,.13f,.13f,.25f,.25f,.42f};F3 lo=pp[0],hi=pp[0];for(int z=0;z<9;z++){float g=rr_[z];lo={fminf(lo.x,pp[z].x-g),fminf(lo.y,pp[z].y-g),fminf(lo.z,pp[z].z-g)};hi={fmaxf(hi.x,pp[z].x+g),fmaxf(hi.y,pp[z].y+g),fmaxf(hi.z,pp[z].z+g)};}c.bc=(lo+hi)*.5f;c.br=0;for(int z=0;z<9;z++)c.br=fmaxf(c.br,len(pp[z]-c.bc)+rr_[z]);}
}
template<bool C> IN void headf(Hit&h,V3 p,const Ch&c){
 V3 skin=c.phy?C3(.86f,.56f,.40f):C3(.93f,.62f,.45f),hair=c.phy?C3(.47f,.30f,.12f):C3(.20f,.085f,.032f);
 V3 a={vabs(p.x),p.y,p.z};
 V d=smin(ell(p,{0,.02f,0},{.295f,.325f,.29f}),ell(p,{0,-.135f,.045f},{.225f,.19f,.215f}),.10f);
 d=smin(d,ell(a,{.15f,-.10f,.15f},{.11f,.09f,.10f}),.06f);
 d=smin(d,ell(a,{.300f,-.02f,-.01f},{.042f,.078f,.055f}),.025f);
 V n=ell(p,{0,-.035f,.315f},{.043f,.037f,.05f});n=smin(n,ell(p,{0,.03f,.285f},{.026f,.06f,.03f}),.04f);d=smin(d,n,.03f);
 // eye sockets, mouth
 d=smax(d,-ell(a,{.108f,.045f,.30f},{.080f,.088f,.06f}),.035f);
 V my=p.y+.165f-c.smile*(p.x*p.x*2.2f-.012f); V3 q={p.x,my,p.z};
 V m=ell(q,{0,0,.27f},{c.wide,.010f+c.open*.075f,.10f}); 
 V dd=smax(d,-m,.018f);
 V3 sk=skin;
 if(C){V bl=vexp(-((a.x-.185f)*(a.x-.185f)+(p.y+.075f)*(p.y+.075f))*170.f);sk=mix(sk,C3(.93f,.33f,.25f),bl*.45f*sst(0,.1f,p.z));
  V nb=vexp(-(p.x*p.x+(p.y+.04f)*(p.y+.04f))*500.f)*sst(.25f,.32f,p.z);sk=mix(sk,C3(.93f,.40f,.30f),nb*.35f);
  if(c.phy){V j=sst(-.055f,-.12f,p.y+vabs(p.x)*-.35f+.03f*0.f)*sst(-.08f,.06f,p.z);V mo=vexp(-(p.x*p.x*90.f+(p.y+.105f)*(p.y+.105f)*2200.f))*sst(.1f,.2f,p.z);j=vmax(j*sst(.0f,.03f,vabs(m)),mo*.8f);
   V st=.72f+.28f*vsin(p.x*330.f+vsin(p.y*170.f)*2.f)*vsin(p.y*310.f+vsin(p.z*190.f)*2.f);sk=mix(sk,C3(.36f,.20f,.09f),sat(j*.62f*st));}
  V lip=sst(.022f,.004f,vabs(m))*sst(.15f,.2f,p.z);sk=mix(sk,C3(.74f,.26f,.22f),lip*(c.phy?.45f:.55f));
  sk=mix(sk,C3(.24f,.03f,.03f),sst(.004f,-.008f,m));}
 add<C>(h,dd,sk,.22f,.8f);
 V in=vmax(d+.012f,m-.004f); // inside of mouth
 add<C>(h,vmax(ell(p,{0,-.165f,.12f},{.12f,.09f,.10f}),m-.01f),C3(.16f,.015f,.02f),.1f);
 if(c.open>.12f){add<C>(h,vmax(box(p,{0,-.150f+c.open*.055f-.004f,.215f},{c.wide*.80f,.020f,.03f},.012f),m),C3(.95f,.93f,.88f),.6f);
  add<C>(h,vmax(ell(p,{0,-.185f-c.open*.045f,.20f},{c.wide*.62f,.030f,.055f}),m),C3(.85f,.25f,.25f),.5f);}
 // eyes
 V3 e={a.x-.108f,p.y-.045f,p.z-.215f};V er=len(e)-.086f;
 V3 ec=C3(.97f,.97f,.96f);
 if(C){V sx=p.x>0.f?S(1.f):S(-1.f);V3 en=nrm(e);en.x=en.x*sx;V co=en.x*(c.look.x)+en.y*c.look.y+en.z*c.look.z;V an=vsqrt(2.f*(1.f-co));
  V3 ir=c.phy?mix(C3(.12f,.34f,.42f),C3(.28f,.55f,.60f),sst(.2f,.5f,an)):mix(C3(.22f,.09f,.03f),C3(.45f,.22f,.08f),sst(.2f,.5f,an));
  ec=mix(ec,C3(.05f,.04f,.05f),sst(.60f,.56f,an));ec=mix(ec,ir,sst(.55f,.52f,an));ec=mix(ec,C3(.01f,.01f,.012f),sst(.30f,.27f,an));
  V hx=en.x-c.look.x*.9f+.17f,hy=en.y-c.look.y*.9f-.20f;ec=mix(ec,C3(2.2f,2.2f,2.2f),sst(.13f,.10f,vsqrt(hx*hx+hy*hy)));
  hx=en.x-c.look.x*.9f-.16f;hy=en.y-c.look.y*.9f+.16f;ec=mix(ec,C3(1.f,1.f,1.f),sst(.07f,.04f,vsqrt(hx*hx+hy*hy))*.6f);}
 add<C>(h,er,ec,.9f);
 float lp=.052f-.115f*c.blink-.012f*(c.bang>0?c.bang:0);V lid=vmax(len(e)-.0925f,lp-e.y-(c.bang)*.35f*(e.x*-1.f));lid=vmin(lid,vmax(len(e)-.0925f,e.y+.066f-.03f*c.blink-.012f*c.smile));add<C>(h,lid,skin*C3(.93f,.88f,.86f),.2f,.6f);
 add<C>(h,vmin(cap(V3{a.x,p.y,p.z},{.050f,.166f+c.brow*.035f-c.bang*.028f,.283f},{.110f,.180f+c.brow*.045f,.262f},.0165f,.0185f),cap(a,{.110f,.180f+c.brow*.045f,.262f},{.175f,.148f+c.brow*.035f+c.bang*.02f,.215f},.0185f,.010f)),hair*.85f,.1f);
 // hair
 V gr=vsin(p.x*52.f+p.z*22.f+vsin(p.y*17.f)*1.2f)*.0045f+vsin(p.x*23.f-p.y*31.f+p.z*18.f)*.004f;
 if(c.baby){V hh=vmin(cap(p,{0,.33f,.03f},{.03f,.40f,.05f},.035f,.012f),cap(p,{-.03f,.33f,.02f},{-.06f,.385f,.05f},.03f,.010f));add<C>(h,hh*.8f,C3(.35f,.18f,.07f),.3f);}
 else if(!c.phy){V hh=ell(p,{0,.055f,-.025f},{.325f,.335f,.318f});V cut=.165f-p.y+(p.z-.12f)*.0f+vmax(p.z,-.05f)*.25f-(vabs(p.x)*.10f);V sb=-.05f-p.y+vmax(p.z+.02f,0.f)*4.f;cut=vmin(cut,sb);hh=smax(hh,cut,.04f);
  hh=smin(hh,ell(p,{-.10f,.245f,.215f},{.13f,.075f,.085f}),.03f);hh=smin(hh,ell(p,{.06f,.262f,.215f},{.12f,.075f,.085f}),.03f);hh=smin(hh,ell(p,{.185f,.215f,.155f},{.085f,.085f,.10f}),.03f);hh=smin(hh,ell(p,{-.215f,.19f,.13f},{.07f,.085f,.10f}),.03f);
  hh=smin(hh,cap(p,{.02f,.36f,-.04f},{.07f,.435f,-.02f},.05f,.012f),.05f);hh=smin(hh,cap(p,{-.05f,.36f,-.06f},{-.07f,.42f,-.06f},.045f,.012f),.05f);if(c.kid>.5f){hh=smin(hh,ell(a,{.36f,.12f,-.06f},{.095f,.13f,.095f}),.03f);hh=smin(hh,ell(a,{.40f,-.02f,-.05f},{.06f,.12f,.06f}),.05f);add<C>(h,sph(a,{.315f,.15f,-.05f},.035f),C3(.95f,.30f,.55f),.4f);}add<C>(h,(hh+gr)*.8f,c.kid>.5f?C3(.42f,.20f,.06f):hair,.35f);}
 else{V hh=ell(p,{0,.06f,-.03f},{.318f,.325f,.312f});V cut=.175f-p.y+vmax(p.z,-.05f)*.22f;V sb=-.03f-p.y+vmax(p.z+.02f,0.f)*4.f;cut=vmin(cut,sb);hh=smax(hh,cut,.04f);
  V3 k={p.x*.96f+p.y*.26f,p.y*.96f-p.x*.26f,p.z};hh=smin(hh,ell(k,{.07f,.315f,.11f},{.22f,.095f,.17f}),.05f);hh=smin(hh,ell(k,{.18f,.30f,.05f},{.14f,.09f,.17f}),.04f);hh=smin(hh,ell(k,{-.10f,.31f,.05f},{.13f,.07f,.18f}),.04f);
  V g2=vsin(p.z*46.f+p.x*14.f+vsin(p.x*12.f)*1.4f)*.006f+vsin(p.z*24.f-p.x*22.f)*.004f;add<C>(h,(hh+g2)*.8f,mix(hair,C3(.72f,.50f,.24f),sst(.18f,.42f,p.y+g2*18.f)),.35f);}
}
template<bool C> IN void charf(Hit&h,V3 w,const Ch&c){
 V3 p=mul(c.R,w-c.pos)*(1.f/c.sc);V b=len(p-c.bc)-c.br;{V lim=vmin(h.d,S(.25f));if(!_mm512_cmp_ps_mask(b*c.sc,lim,_CMP_LT_OQ)){h.d=vmin(h.d,b*c.sc);return;}}
 b=vmin(cap(p,{0,.25f,0},{0,.62f,0},.36f,.40f),cap(p,c.hp,c.hc,.36f,.50f));for(int s=0;s<2;s++){b=vmin(b,cap(p,c.el[s],c.ha[s],.12f,.19f));b=vmin(b,cap(p,c.kn[s],c.ft[s],.12f,.24f));}
 if(!any(b*c.sc,vmaxs(h))){h.d=vmin(h.d,b*c.sc);return;}
 Hit k;k.d=S(1e3f);if(C){k.col=C3(0,0,0);k.gl=k.ss=k.em=S(0);}
 V3 hp=mul(c.H,p-c.hc);V hb=len(p-c.hc)-.50f;if(any(hb,.06f))headf<C>(k,hp,c);else k.d=vmin(k.d,hb);
 V3 skin=c.phy?C3(.86f,.56f,.40f):C3(.93f,.62f,.45f);V3 cl=c.baby?skin:c.suit>.5f?C3(.90f,.92f,.95f):c.kid>.5f?C3(.85f,.16f,.42f):c.phy?C3(.030f,.055f,.20f):C3(.02f,.36f,.42f),pant=c.suit>.5f?C3(.86f,.88f,.92f):c.phy?C3(.025f,.045f,.16f):C3(.07f,.09f,.20f);
 V3 pt=mul(c.B,p-c.hp)+F3{0,.60f,0};const float bo=0;
 // torso
 V tb=vmin(cap(pt,{0,.58f,0},{0,1.02f,0},.25f,.25f),vmin(cap(p,c.sh[0],c.el[0],.10f,.10f),cap(p,c.sh[1],c.el[1],.10f,.10f)));
 if(!any(tb,.07f))k.d=vmin(k.d,tb);else{
 V3 q={pt.x,pt.y,pt.z*1.18f};V t=cap(q,{0,.62f,0},{0,.90f,0},.172f,.170f);t=smin(t,cap(q,{-.12f,.985f,0},{.12f,.985f,0},.085f,.085f),.09f);t=t*.86f;
  for(int s=0;s<2;s++){F3 m=lerp(c.sh[s],c.el[s],.88f);V sl=cap(p,c.sh[s],m,.078f,.074f);sl=vmax(sl,dot(p-m,nrm(m-c.sh[s])));t=smin(t,sl,.045f);}
 t=smax(t,.50f-pt.y,.02f);
 if(C){V py=pt.y;V f=sst(.02f,.08f,pt.z);if(c.baby)cl=mix(skin,C3(.97f,.97f,.98f),sst(.70f,.69f,py));
  if(c.baby){}else if(c.phy){V vv=vabs(p.x)*.95f-(py-.905f);cl=mix(cl,skin,sst(.004f,-.004f,vv)*f);cl=mix(cl,C3(.06f,.10f,.32f),sst(.016f,.012f,vabs(vv-.012f))*f);
   V bx=vmax(vabs(p.x-.10f)-.045f,vabs(py-.855f)-.026f);cl=mix(cl,C3(.95f,.95f,.97f),sst(.002f,-.002f,bx)*f);cl=mix(cl,C3(.1f,.4f,.8f),sst(.002f,-.002f,vmax(vabs(p.x-.10f)-.03f,vabs(vabs(py-.853f)-.009f)-.003f))*f);}
  else{V bo2=vmin(vabs(py-.74f)-.013f+0.f*p.x,S(9.f));V bn=vmax(bo2,vabs(p.x)-.05f);V3 z={vabs(p.x)-.055f,vabs(py-.74f)-.016f,S(0)};bn=vmin(bn,vsqrt(z.x*z.x+z.y*z.y)-.019f);cl=mix(cl,C3(.95f,.96f,.95f),sst(.002f,-.002f,bn)*f*(c.glow>0?0.f:1.f));}
 }
 if(C){I m=t<k.d;V em=S(0);if(c.glow>0){V r2=(pt.x-.035f)*(pt.x-.035f)+(pt.y-.80f)*(pt.y-.80f);em=vexp(-r2*95.f)*c.glow*sst(0,.08f,pt.z);cl=mix(cl,C3(1.f,.10f,.07f),sat(em));}
  V d0=k.d;add<C>(k,t,cl,.12f,.1f);k.em=(t<d0)?em:k.em;}
 else k.d=vmin(k.d,t);
 add<C>(k,smin(cap(pt,{0,1.0f,0},{0,1.08f,0},.085f,.08f),cap(p,tmul(c.B,F3{0,.46f,0})+c.hp,c.hc+F3{0,-.05f,0},.08f,.08f),.05f),skin,.2f,.7f);}
 {V nb=cap(p,c.sh[0]*.5f+c.sh[1]*.5f,c.hc,.14f,.12f);if(!any(nb,.07f))k.d=vmin(k.d,nb);else add<C>(k,smin(cap(pt,{0,1.0f,0},{0,1.08f,0},.085f,.08f),cap(p,tmul(c.B,F3{0,.46f,0})+c.hp,c.hc+F3{0,-.05f,0},.08f,.08f),.05f),skin,.2f,.7f);}
 for(int s=0;s<2;s++){V ab=vmin(cap(p,c.sh[s],c.el[s],.08f,.08f),cap(p,c.el[s],c.ha[s]+c.hd[s]*.06f,.08f,.13f));if(!any(ab,.06f))k.d=vmin(k.d,ab);else{V ar=cap(p,c.sh[s],c.el[s],.056f,.050f);ar=smin(ar,cap(p,c.el[s],c.ha[s],.050f,.038f),.02f);
  F3 d=c.hd[s],n=c.hs[s],u=c.hn[s],o=c.ha[s];int ps=c.point<0?(c.phy?1:0):(c.phy?0:1);float cu=s==ps?fabsf(c.point):0;
  ar=smin(ar,cap(p,o+d*.028f,o+d*.062f,.044f,.044f),.03f);
  for(int f=0;f<4;f++){float a=(f-1.5f)*.026f;float L=(f==1||f==2)?.072f:.058f;bool idx=s==ps&&f==0;float cc=.35f;if(cu>0)cc=idx?0:1;
   F3 b0=o+d*.080f+n*a;F3 b1=b0+d*(L*(1-cc*.8f)*(idx&&cu>0?1.35f:1.f))+n*(a*.25f)+u*(-cc*.05f);ar=smin(ar,cap(p,b0,b1,.0185f,.0165f),.010f);}
  F3 th=o+d*.03f+n*-.045f;ar=smin(ar,cap(p,th,th+d*.045f+n*-.034f,.020f,.017f),.018f);
  add<C>(k,ar,c.suit>.5f?C3(.90f,.92f,.95f):skin,.2f,c.suit>.5f?.1f:.7f);}
  V lb=vmin(cap(p,c.hip[s],c.kn[s],.10f,.09f),cap(p,c.kn[s],c.ft[s],.09f,.23f));if(!any(lb,.06f)){k.d=vmin(k.d,lb);continue;}
  V lg=smin(cap(p,c.hip[s],c.kn[s],.088f,.070f),cap(p,c.kn[s],c.ft[s]+F3{0,.0f,0},.070f,.058f),.03f);add<C>(k,lg,c.baby?skin:pant,.08f,c.baby?.7f:0.f);
  V3 fp=mul(c.fp[s],p-c.ft[s]);V sh=vmax(ell(fp,{0,-.02f,.055f},{.074f,.070f,.135f}),-.062f-fp.y);if(c.baby||P[bare]>.5f+s&&!c.phy){V tq=ell(fp,{0,-.022f,.05f},{.062f,.048f,.125f});for(int z=0;z<5;z++)tq=smin(tq,sph(fp,{(s?1.f:-1.f)*(-.036f+.020f*z),-.036f,.168f-.008f*z*z*.6f},z?.0165f:.024f),.012f);add<C>(k,tq,skin,.2f,.7f);continue;}V so=vmax(ell(fp,{0,-.045f,.055f},{.082f,.05f,.145f}),vabs(fp.y+.060f)-.014f);
  add<C>(k,sh,c.phy?C3(.88f,.90f,.93f):C3(.85f,.16f,.10f),.3f);add<C>(k,so,C3(.93f,.93f,.92f),.2f);}
 k.d=k.d*c.sc*.9f;if(C)add2(h,k);else h.d=vmin(h.d,k.d);
}
// ---------------------------------------------------------------- heart
static std::vector<F3> cor[6];static int corblue[6]={0,0,0,1,0,1};static float corr[6]={.030f,.026f,.022f,.024f,.025f,.018f};
struct Ht{F3 pos;M3 R;float s,beat,atr;int face;float legs,blink;F3 look;};static Ht ht;static int hton;
IN V hbase(V3 p,V&ves,V&blue,V&atr){float b=ht.beat;float r=1-.10f*b;
 V3 q=p;V v=cap(q,{-.02f,.08f,0},{.34f,-.62f+.05f*b,.10f},.56f*r,.23f*r);v=smin(v,cap(q,{-.27f,.06f,.20f},{.16f,-.50f+.04f*b,.26f},.42f*r,.19f*r),.12f);
 float a=1+.07f*ht.atr;atr=smin(ell(q,{-.56f,.40f,.02f},{.30f*a,.34f*a,.30f*a}),ell(q,{-.36f,.50f,.27f},{.22f*a,.15f*a,.13f*a}),.07f);atr=vmin(atr,smin(sph(q,{.40f,.46f,-.22f},.30f*a),ell(q,{.44f,.40f,.13f},{.17f*a,.12f*a,.14f*a}),.08f));
 float w=1+.05f*b;
 V ao=cap(q,{-.04f,.35f,.02f},{-.10f,.88f,.06f},.170f*w,.165f*w);ao=smin(ao,cap(q,{-.10f,.88f,.06f},{.08f,1.12f,-.04f},.165f*w,.160f*w),.08f);ao=smin(ao,cap(q,{.08f,1.12f,-.04f},{.33f,1.08f,-.20f},.160f*w,.150f),.08f);ao=smin(ao,cap(q,{.33f,1.08f,-.20f},{.42f,.75f,-.34f},.150f,.14f),.08f);
 ao=smin(ao,cap(q,{-.03f,1.12f,-.02f},{-.12f,1.52f,-.02f},.065f,.055f),.05f);ao=smin(ao,cap(q,{.11f,1.18f,-.08f},{.12f,1.56f,-.10f},.055f,.05f),.05f);ao=smin(ao,cap(q,{.27f,1.15f,-.16f},{.36f,1.52f,-.18f},.055f,.05f),.05f);ves=ao;
 V bl=cap(q,{.10f,.36f,.30f},{.17f,.74f,.20f},.165f*w,.150f*w);bl=smin(bl,cap(q,{.17f,.74f,.20f},{.66f,.86f,-.10f},.140f*w,.105f),.08f);bl=smin(bl,cap(q,{-.58f,.55f,-.04f},{-.55f,1.32f,-.04f},.130f,.120f),.06f);bl=smin(bl,cap(q,{-.58f,.2f,-.12f},{-.50f,-.52f,-.10f},.13f,.115f),.05f);blue=bl;
 return v;}
template<bool C> IN void heartf(Hit&h,V3 w){V3 p=mul(ht.R,w-ht.pos)*(1.f/ht.s);V b=ell(p,{0,.1f,0},{1.15f,1.65f,1.0f});b=len(p-F3{0,.25f,0})-1.42f;if(ht.face)b=len(p)-1.9f;
 if(!any(b*ht.s,vmaxs(h))){h.d=vmin(h.d,b*ht.s);return;}
 V ves,bl,at;V v=hbase(p,ves,bl,at);V co=S(9.f),cb=S(9.f);
 V body=smin(v,at,.06f);V all=smin(smin(body,ves,.05f),bl,.05f);
 if(any(all,.12f))for(int i=0;i<6;i++){V d=S(9.f);for(size_t j=0;j+1<cor[i].size();j++){float u=1-.55f*j/cor[i].size();d=vmin(d,cap(p,cor[i][j],cor[i][j+1],corr[i]*u,corr[i]*u*.93f));}if(corblue[i])cb=vmin(cb,d);else co=vmin(co,d);}
 V fib=S(0);if(any(all,.05f)){fib=vsin((p.x*.75f+p.y*.65f)*34.f+vsin(p.y*7.f+p.z*5.f)*1.6f)*.0035f+noise(p*7.f)*.008f;}
 V cut=vmin(cap(p,{-.55f,1.12f,-.04f},{-.55f,1.6f,-.04f},.092f,.092f),cap(p,{.50f,.82f,-.02f},{.9f,.89f,-.24f},.075f,.075f));cut=vmin(cut,vmin(cap(p,{-.105f,1.40f,-.02f},{-.13f,1.8f,-.02f},.036f,.036f),vmin(cap(p,{.12f,1.42f,-.093f},{.12f,1.8f,-.1f},.032f,.032f),cap(p,{.335f,1.40f,-.177f},{.40f,1.8f,-.19f},.032f,.032f))));cut=vmin(cut,cap(p,{-.50f,-.40f,-.10f},{-.49f,-.9f,-.10f},.085f,.085f));
 V tops=vmax(vmax(p.y-1.49f,p.x-.70f),(p.x<-.30f)?-.55f-p.y:S(-9.f));if(!ht.face)all=vmax(all,vmax(tops,(p.x<-.35f)?p.y-1.30f:S(-9.f)));
 V d=smin(all+fib,vmin(co,cb),.022f);if(!ht.face)d=smax(d,-cut,.02f);
 Hit k;k.d=S(1e3f);if(C){k.col=C3(0,0,0);k.gl=k.ss=k.em=S(0);V3 mus=mix(C3(.62f,.045f,.04f),C3(.80f,.12f,.08f),sat(.5f+fib*70.f));mus=mix(mus,C3(.36f,.02f,.03f),sst(.25f,-.6f,p.y+p.x*-.3f)*.45f);
  V3 cc=mix(mus,C3(.66f,.10f,.11f),sst(.03f,-.03f,at-v));cc=mix(cc,C3(.88f,.16f,.10f),sst(.02f,-.04f,ves-vmin(body,bl)));cc=mix(cc,C3(.16f,.20f,.62f),sst(.02f,-.04f,bl-vmin(body,ves)));
  V gv=vexp(-(at-v)*(at-v)*110.f)*sst(.12f,.0f,vmin(at,v))*sst(-.3f,.2f,noise(p*5.f)+.25f);cc=mix(cc,C3(.95f,.66f,.28f),sat(gv*.8f));V fc=sst(.075f,.02f,vmin(co,cb))*sst(-.35f,.35f,noise(p*9.f));cc=mix(cc,C3(.95f,.62f,.28f),fc*.55f);
  cc=mix(cc,C3(.95f,.09f,.05f),sst(.016f,.002f,co));cc=mix(cc,C3(.20f,.16f,.55f),sst(.016f,.002f,cb));if(!ht.face)cc=mix(cc,C3(.10f,.004f,.01f),sst(.012f,-.002f,cut));add<C>(k,d,cc,.95f,.75f);}
 else k.d=d;
 if(ht.face){V3 a={vabs(p.x-.12f),p.y,p.z};V3 e={a.x-.235f,p.y-.10f,p.z-.60f};V er=len(e)-.215f;V3 ec=C3(.97f,.97f,.96f);
  if(C){V sx=(p.x-.12f)>0.f?S(1.f):S(-1.f);V3 en=nrm(e);en.x=en.x*sx;V co2=en.x*ht.look.x+en.y*ht.look.y+en.z*ht.look.z;V an=vsqrt(2.f*(1.f-co2));ec=mix(ec,C3(.02f,.01f,.015f),sst(.52f,.48f,an));V hx=en.x-ht.look.x+.17f,hy=en.y-ht.look.y-.20f;ec=mix(ec,C3(2.2f,2.2f,2.2f),sst(.15f,.12f,vsqrt(hx*hx+hy*hy)));}
  add<C>(k,er,ec,.9f);V lid=vmax(len(e)-.23f,.13f-.35f*ht.blink-e.y);add<C>(k,lid,C3(.62f,.05f,.05f),.8f,.5f);
  V mx=p.x-.14f;V sm=vsqrt(mx*mx+0.f);V my=p.y+.27f-mx*mx*1.1f;V3 mq={mx,my,p.z};V mth=ell(mq,{0,0,.55f},{.17f,.075f,.4f});V dm=smax(k.d,-mth,.03f);k.d=dm;if(C){k.col=mix(k.col,C3(.12f,.0f,.01f),sst(.02f,-.01f,mth));k.gl=mix(k.gl,S(.1f),sst(.02f,-.01f,mth));}
  for(int s=0;s<2;s++){float g=s?1:-1;float ph=ht.legs+(s?3.14159f:0);F3 hp={.16f+g*.20f,-.55f,.05f};F3 f={hp.x,-1.38f+fmaxf(0,cosf(ph))*.28f,.05f+sinf(ph)*.42f};F3 kn=ik(hp,f,.45f,.45f,{0,0,1});V l=smin(cap(p,hp,kn,.075f,.07f),cap(p,kn,f,.07f,.06f),.03f);add<C>(k,l,C3(.55f,.05f,.06f),.5f,.5f);
   V3 fp=p-f;add<C>(k,vmax(ell(fp,{0,-.03f,.09f},{.14f,.13f,.24f}),-.10f-fp.y),C3(.95f,.95f,.97f),.4f);}
 }
 k.d=k.d*ht.s*.85f;if(C)add2(h,k);else h.d=vmin(h.d,k.d);}
// ---------------------------------------------------------------- display list
struct Pr{int ty,sub;F3 col,a,b;float r0,r1;M3 R;};struct Gr{int i0,n,tex,ghost;float k,gl,ss,em,ks,fr,amp,al;F3 bc,dir,sd;float br;};
static std::vector<Pr> prs;static std::vector<Gr> grs;static int NG,NGH;
static void setlist(const float*g,int ng,const float*p){prs.clear();grs.clear();NG=ng;NGH=0;int np=0;for(int i=0;i<ng;i++,g+=20){Gr G;G.i0=(int)g[0];G.n=(int)g[1];G.k=g[2];G.tex=(int)g[3];G.gl=g[4];G.ss=g[5];G.em=g[6];G.ghost=g[7]>.5f;G.bc={g[8],g[9],g[10]};G.br=g[11];G.dir=nrm({g[12],g[13],g[14]});G.fr=g[15];G.amp=g[16];G.ks=g[17];G.al=g[18];G.sd=nrm(cross(G.dir,fabsf(G.dir.z)<.8f?F3{0,0,1}:F3{1,0,0}));if(G.ghost)NGH++;grs.push_back(G);np=G.i0+G.n;}
 for(int i=0;i<np;i++,p+=24){Pr q;q.ty=(int)p[0];q.sub=(int)(p[1]+.5f);q.col={p[2],p[3],p[4]};q.a={p[5],p[6],p[7]};q.b={p[8],p[9],p[10]};q.r0=p[11];q.r1=p[12];q.R={{p[13],p[14],p[15]},{p[16],p[17],p[18]},{p[19],p[20],p[21]}};prs.push_back(q);}}
IN V prd(const Pr&q,V3 p){if(q.ty==0)return cap(p,q.a,q.b,q.r0,q.r1);V3 l=mul(q.R,p-q.a);F3 z={0,0,0};if(q.ty==1)return ell(l,z,q.b);if(q.ty==2)return box(l,z,q.b,q.r0);
 if(q.ty==3){V m=vsqrt(l.x*l.x+l.z*l.z)-q.r0;return vsqrt(m*m+l.y*l.y)-q.r1;}
 V m=vsqrt(l.x*l.x+l.z*l.z)-q.b.x+q.r0,n=vabs(l.y)-q.b.y+q.r0;return vsqrt(vmax(m,0.f)*vmax(m,0.f)+vmax(n,0.f)*vmax(n,0.f))+vmin(vmax(m,n),0.f)-q.r0;}
template<bool C> IN void listf(Hit&h,V3 p,int ghost){for(const Gr&g:grs){if(g.ghost!=ghost)continue;V bd=len(p-g.bc)-g.br;V lim=vmin(h.d,g.br*.25f+.04f);if(!_mm512_cmp_ps_mask(bd,lim,_CMP_LT_OQ)){h.d=vmin(h.d,vmax(bd,.0f)+0.f);continue;}
  V d=S(1e3f);V3 c=C3(0,0,0);const Pr*q=&prs[g.i0];V sc2=S(9.f),emv=S(g.em);
  for(int i=0;i<g.n;i++){if(q[i].sub==2){if(C){V e=prd(q[i],p);V w=sst(.0f,-.6f*q[i].b.x,e)*q[i].r1;c=mix(c,C3(q[i].col.x,q[i].col.y,q[i].col.z),w);emv=emv+w*q[i].r0;}continue;}V e=prd(q[i],p);if(q[i].sub){if(C)sc2=vmin(sc2,e);d=smax(d,-e,g.ks);continue;}
   if(C){V w=g.k>1e-5f?sat(.5f+.5f*(d-e)/g.k):((e<d)?S(1.f):S(0.f));if(i==0)w=S(1.f);c=mix(c,C3(q[i].col.x,q[i].col.y,q[i].col.z),w);}
   d=g.k>1e-5f?smin(d,e,g.k):vmin(d,e);}
  if(g.tex&&any(d,.06f+g.amp*2)){V u=dot(p,g.sd),v=dot(p,cross(g.dir,g.sd)),w=dot(p,g.dir);
   if(g.tex==1){V s1=vsin(u*g.fr+vsin(w*g.fr*.10f+v*3.f)*1.1f),s2=vsin(v*g.fr*.8f+vsin(w*g.fr*.08f+2.f)*1.2f);V f=s1*.6f+s2*.4f;d=d+f*g.amp;if(C)c=mix(c*.72f,c*1.22f+C3(.05f,.03f,.02f),sat(.5f+f*.6f));}
   else if(g.tex==2){V f=noise(p*g.fr)*.6f+noise(p*(g.fr*2.7f))*.4f;d=d+f*g.amp;if(C)c=c*(1.f+f*.16f);}
   else if(g.tex==3){V3 z=p*g.fr;V a=vsin(z.x+vsin(z.y*1.1f+1.3f)*1.6f+vsin(z.z*.9f)*1.4f),b=vsin(z.y*1.2f+vsin(z.z*1.2f+.7f)*1.5f+vsin(z.x*1.1f)*1.3f);V f=vabs(a*.62f+b*.55f);V m=vmin(f,.42f)/.42f;m=m*(2.f-m);d=d+(1.f-m)*g.amp;if(C)c=mix(c*C3(.50f,.30f,.32f),c,m);}
   else if(g.tex==4){V f=noise(p*g.fr);V e2=noise(p*(g.fr*3.1f));d=d+vmax(f-.45f,0.f)*g.amp;if(C)c=c*(.92f+.16f*e2+.10f*f);}
   else if(g.tex==5){V f=vsin(w*g.fr);d=d-f*g.amp;if(C)c=mix(c*.55f,c*1.2f,sst(-.4f,.4f,f));}
   else if(g.tex==6){V f=vsin(u*40.f+vsin(w*3.f+v*9.f)*2.f);if(C)c=c*(.92f+.09f*f);}}
  if(C&&g.tex==1&&g.fr<0)c=c;
  if(C){I m=(d*.9f)<h.d;add<C>(h,d*.9f,c,g.gl,g.ss,g.em);h.em=m?emv:h.em;}else h.d=vmin(h.d,d*.9f);}}
// ---------------------------------------------------------------- scenes
template<bool C> IN void room(Hit&h,V3 p){
 V3 fl=C3(.62f,.43f,.27f);
 if(C){V pz=p.x/.17f;V id=vfl(pz);V fx=pz-id;V off=vsin(id*12.9f)*3.f;V py=(p.z+off)/1.3f;V iy=vfl(py);V tone=vsin(id*7.1f+iy*3.7f)*.5f+.5f;V gr=vsin(p.x*90.f+vsin(p.z*4.f+id*5.f)*3.f)*.5f+.5f;fl=mix(C3(.60f,.40f,.24f),C3(.76f,.56f,.36f),tone);fl=fl*(.93f+.07f*gr);V gap=vmin(vmin(fx,1.f-fx)*.17f,vmin(py-iy,1.f-(py-iy))*1.3f);fl=fl*(.55f+.45f*sst(.0f,.006f,gap));}
 add<C>(h,p.y,fl,.45f);
 V3 wl=C3(.80f,.90f,.88f);if(C){wl=mix(C3(.16f,.56f,.60f),wl,sst(1.055f,1.06f,p.y));wl=mix(wl,C3(.93f,.95f,.95f),sst(.035f,.03f,vabs(p.y-1.06f)));}
 add<C>(h,p.z+2.0f,wl,.1f);add<C>(h,box(p,{0,.06f,-2.0f},{9,.07f,.03f},.01f),C3(.93f,.95f,.95f),.2f);
 // window
 {V3 q=p-F3{-1.15f,2.15f,-1.98f};V o=box(q,{0,0,0},{.62f,.62f,.05f},.02f);if(any(o,.3f)){V i=vmax(vabs(q.x)-.53f,vabs(q.y)-.53f);add<C>(h,vmax(o,-i),C3(.96f,.96f,.95f),.2f);add<C>(h,box(q,{0,0,0},{.02f,.55f,.03f},.005f),C3(.96f,.96f,.95f),.2f);add<C>(h,box(q,{0,0,0},{.55f,.02f,.03f},.005f),C3(.96f,.96f,.95f),.2f);add<C>(h,box(q,{0,0,-.0f},{.54f,.54f,.02f},.005f),P[night]>.5f?mix(C3(.02f,.035f,.10f),C3(3.f,2.9f,2.3f),sst(.17f,.15f,vsqrt((q.x-.24f)*(q.x-.24f)+(q.y-.26f)*(q.y-.26f)))):mix(C3(.75f,.90f,1.f),C3(.45f,.72f,1.f),sst(-.3f,.5f,q.y)),.0f,0,1.1f);}else h.d=vmin(h.d,o);}
 // bench
 {V b=box(p,{-1.0f,.62f,-1.25f},{.95f,.32f,.40f},.05f);if(P[nobench]>.5f);else if(any(b,.3f)){V3 q=p-F3{-1.0f,0,-1.25f};add<C>(h,box(q,{0,.72f,0},{.90f,.065f,.33f},.05f),C3(.03f,.42f,.45f),.35f);V3 hd={(q.x+.62f),q.y-.80f,q.z};add<C>(h,box(hd,{0,.015f,0},{.24f,.05f,.27f},.045f),C3(.96f,.97f,.97f),.15f,.2f);
   V3 a={vabs(q.x),q.y,vabs(q.z)};add<C>(h,vmin(cap(a,{.72f,.05f,.26f},{.72f,.66f,.26f},.028f,.028f),box(a,{.36f,.24f,.26f},{.38f,.022f,.022f},.008f)),C3(.72f,.75f,.78f),.7f);add<C>(h,sph(a,{.72f,.045f,.26f},.048f),C3(.08f,.08f,.1f),.4f);}else h.d=vmin(h.d,b);}
 // plant
 {V b=len(p-F3{.30f,.75f,-1.62f})-.62f;if(P[plant]>.5f&&any(b,.3f)){V3 q=p-F3{.30f,0,-1.62f};add<C>(h,vmax(cap(q,{0,.10f,0},{0,.34f,0},.13f,.17f),q.y-.36f),C3(.93f,.90f,.84f),.3f);for(int i=0;i<9;i++){float a=i*2.4f,r=.20f+.05f*(i%3),y=.72f+.07f*(i%4);F3 e={cosf(a)*r,y,sinf(a)*r*.7f};V l=cap(q,{0,.34f,0},e,.008f,.008f);V3 lq=q-e;V3 rr=mul(mm(rZ(cosf(a)*-.9f),rX(sinf(a)*.6f)),lq);l=smin(l,ell(rr,{0,.06f,0},{.055f,.15f,.022f}),.02f);add<C>(h,l*.8f,C3(.08f,.36f+.05f*(i%3),.13f),.3f,.3f);}}else if(P[plant]>.5f)h.d=vmin(h.d,b);}
 // skeleton
 {F3 o={1.30f,0,-1.30f};V b=cap(p,o+F3{0,.1f,0},o+F3{0,1.75f,0},.42f,.42f);if(P[noskel]>.5f);else if(any(b,.3f)){V3 q=p-o;V3 a={vabs(q.x),q.y,q.z};V3 bn=C3(.90f,.84f,.70f);
   V s=smin(ell(q,{0,1.80f,0},{.145f,.16f,.165f}),box(a,{0,1.66f,.065f},{.085f,.07f,.075f},.035f),.05f);s=smax(s,-ell(a,{.055f,1.785f,.15f},{.040f,.042f,.06f}),.012f);s=smax(s,-ell(q,{0,1.725f,.155f},{.018f,.028f,.05f}),.008f);V te=vmax(vmax(vabs(q.x)-.06f,vabs(q.y-1.655f)-.018f),q.z*-1.f);if(C){bn=mix(bn,C3(.12f,.09f,.08f),sst(.0f,-.004f,te)*sst(.35f,.6f,vabs(vsin(q.x*110.f)))*.7f);}
   add<C>(h,s,bn,.25f);
   V yy=q.y-1.05f;V id=vmin(vmax(vround(yy/.052f),-6.f),9.f);V3 vq={q.x,yy-id*.052f,q.z+.05f};V sp=ell(vq,{0,0,0},{.034f,.021f,.034f});add<C>(h,sp,C3(.88f,.82f,.68f),.25f);
   V ri=vmin(vmax(vround((q.y-1.32f+q.z*.25f)/.058f),-4.f),3.f);V ry=q.y-1.32f+q.z*.25f-ri*.058f;V rw=.155f-.018f*(ri-0.f)*(ri>0.f?S(1.f):S(.25f))+0.f;V rx=q.x,rz=(q.z+.0f)*1.35f;V rd=vsqrt(rx*rx+rz*rz)-rw;V rib=vsqrt(rd*rd+ry*ry)-.0125f;add<C>(h,rib*.7f,C3(.90f,.84f,.70f),.25f);add<C>(h,cap(q,{0,1.18f,.13f},{0,1.44f,.10f},.02f,.024f),C3(.9f,.84f,.7f),.25f);
   V pv=smin(ell(a,{.085f,.76f,0},{.085f,.09f,.05f}),ell(q,{0,.72f,-.03f},{.05f,.07f,.04f}),.03f);pv=smax(pv,-ell(q,{0,.72f,.05f},{.06f,.05f,.07f}),.02f);add<C>(h,pv,C3(.9f,.84f,.7f),.25f);
   V lm=vmin(cap(a,{.03f,1.47f,.05f},{.19f,1.49f,-.01f},.013f,.016f),vmin(cap(a,{.20f,1.46f,0},{.235f,1.13f,0},.024f,.022f),cap(a,{.235f,1.12f,0},{.25f,.84f,.03f},.021f,.015f)));lm=vmin(lm,ell(a,{.255f,.77f,.035f},{.03f,.06f,.014f}));lm=vmin(lm,vmin(cap(a,{.11f,.70f,0},{.085f,.40f,.02f},.028f,.028f),cap(a,{.085f,.38f,.02f},{.08f,.10f,0},.026f,.019f)));lm=vmin(lm,ell(a,{.08f,.075f,.05f},{.035f,.025f,.08f}));add<C>(h,lm,C3(.9f,.84f,.7f),.25f);
   add<C>(h,vmin(cap(q,{0,.03f,-.09f},{0,1.95f,-.09f},.012f,.012f),vmax(ell(q,{0,.0f,-.05f},{.24f,.05f,.2f}),-q.y)),C3(.55f,.58f,.62f),.7f);}else h.d=vmin(h.d,b);}
}
template<bool C> IN void cells(Hit&h,V3 p){float cs=1.5f;for(int l=0;l<2;l++){V3 q=l?V3{p.x+.75f,p.y+.4f,p.z+.75f}:p;q.y=q.y-P[flow]*(l?1.25f:1.f);V3 id={vround(q.x/cs),vround(q.y/cs),vround(q.z/cs)};V n=id.x*3.1f+id.y*7.7f+id.z*13.3f+l*5.f;V a=hash(n),b=hash(n+17.f),g=hash(n+31.f);V3 r={q.x-id.x*cs-(a-.5f)*.55f,q.y-id.y*cs-(b-.5f)*.55f,q.z-id.z*cs-(g-.5f)*.55f};
  V an=a*6.28f+P[T]*(.6f+b),bn=b*6.28f+P[T]*.7f;V cA=vcos(an),sA=vsin(an),cB=vcos(bn),sB=vsin(bn);V3 u={r.x*cA+r.y*sA,r.y*cA-r.x*sA,r.z};u={u.x,u.y*cB+u.z*sB,u.z*cB-u.y*sB};
  V rr=vsqrt(u.x*u.x+u.z*u.z);V tx=rr-.105f;V d=vsqrt(tx*tx+u.y*u.y)-.055f;d=smin(d,vmax(vabs(u.y)-.022f,rr-.1f),.04f);
  V3 ce=p-r;V away=vsqrt(ce.x*ce.x*.8f+(ce.y-.1f)*(ce.y-.1f)*.45f+ce.z*ce.z*.5f);I kk=(away<1.75f)|(ce.z>1.9f);d=kk?S(.35f):d;add<C>(h,d*.7f,C3(.75f,.05f,.04f),.6f,.8f);}}
template<bool C> IN void bottles(Hit&h,V3 p){V k=vmin(vmax(vround(p.x/.46f),-2.f),2.f);V3 q={p.x-k*.46f,p.y-P[boty],p.z-1.05f};V f=sat(P[fill]-(k+2.f));V r=vsqrt(q.x*q.x+q.z*q.z);V b=vmax(r-.150f,vabs(q.y+0.f)-.34f);
 if(any(b,.4f)){V lv=-.29f+.50f*f+.008f*vsin(q.x*20.f+P[T]*7.f);V d=smax(r-.142f,vmax(-.30f-q.y,q.y-lv),.03f);d=(f>.001f)?d:S(9.f);add<C>(h,d,C3(.72f,.02f,.03f),.8f,.7f,.12f);add<C>(h,vmax(r-.082f,vabs(q.y-.385f)-.035f),C3(.95f,.95f,.97f),.3f);}else h.d=vmin(h.d,b);}
IN V bottleglass(V3 p){V k=vmin(vmax(vround(p.x/.46f),-2.f),2.f);V3 q={p.x-k*.46f,p.y-P[boty],p.z-1.05f};V r=vsqrt(q.x*q.x+q.z*q.z);V b=smax(r-.165f,vabs(q.y+.03f)-.30f,.06f);return smin(b,vmax(r-.07f,vabs(q.y-.30f)-.10f),.09f);}
template<bool C> IN void tubs(Hit&h,V3 p){
 V3 fl=C3(.70f,.80f,.82f);if(C){V a=p.x/.42f,b=p.z/.42f;V fa=a-vfl(a),fb=b-vfl(b);V g=vmin(vmin(fa,1.f-fa),vmin(fb,1.f-fb));V ck=vfl(a)+vfl(b);ck=ck-2.f*vfl(ck*.5f);fl=mix(C3(.80f,.88f,.88f),C3(.60f,.76f,.78f),ck);fl=mix(C3(.52f,.60f,.62f),fl,sst(.012f,.03f,g));}
 add<C>(h,p.y,fl,.55f);
 float sx=2.05f,sz=1.42f;V ix=vmin(vmax(vround(p.x/sx),-2.f),2.f),iz=vmin(vmax(vround(-p.z/sz),0.f),9.f);V3 q={p.x-ix*sx,p.y,p.z+iz*sz};
 V n=iz*5.f+vabs(ix)*2.f+(ix>0.f?S(1.f):S(0.f));V f=sat((P[tfill]-n*.16f)/1.f);f=(n<.5f)?S(P[tfill0]):f;V app=S(1.f);
 V b=box(q,{0,.42f,0},{.92f,.46f,.50f},.2f);if(!any(b,.35f)){h.d=vmin(h.d,b);return;}
 V ty=sat((q.y-.12f)/.6f);V nar=.80f+.20f*vsqrt(ty);V3 z={q.x/nar,q.y,q.z/nar};
 V dx=vabs(z.x)-.42f,rr=vsqrt(vmax(dx,0.f)*vmax(dx,0.f)+z.z*z.z)+vmin(dx,0.f)*0.f;V R2=rr-.40f;
 V out=smax(R2,vabs(q.y-.45f)-.31f,.16f);V in=smax(R2+.055f,.24f-q.y,.14f);V sh=smax(out,-in,.02f);sh=vmax(sh,q.y-.76f);V rim=vsqrt(R2*R2+(q.y-.755f)*(q.y-.755f))-.042f;sh=smin(sh,rim,.02f);
 add<C>(h,sh*.75f,C3(.96f,.96f,.95f),.85f,.1f);
 V lv=.26f+.42f*f+.006f*vsin(q.x*9.f+P[T]*4.f)*vsin(q.z*11.f+P[T]*3.f);V lq=vmax(in-.012f,q.y-lv);lq=(f>.01f)?lq:S(9.f);add<C>(h,lq*.75f,C3(.66f,.012f,.022f),1.f,.4f,.08f);
 V3 a={vabs(q.x),q.y,vabs(q.z)};V ft=smin(cap(a,{.56f,.20f,.22f},{.64f,.09f,.28f},.055f,.035f),sph(a,{.655f,.055f,.29f},.055f),.03f);add<C>(h,ft,C3(.72f,.46f,.14f),.95f);
 V tp=vmin(cap(q,{-.80f,.45f,0},{-.80f,1.02f,0},.028f,.028f),smin(cap(q,{-.80f,1.02f,0},{-.58f,1.06f,0},.03f,.03f),cap(q,{-.58f,1.06f,0},{-.55f,.97f,0},.03f,.034f),.04f));tp=vmin(tp,cap(q,{-.80f,.92f,-.09f},{-.80f,.92f,.09f},.022f,.022f));add<C>(h,tp,C3(.72f,.46f,.14f),.95f);
 V st=vmax(vsqrt((q.x+.55f)*(q.x+.55f)+q.z*q.z)-.022f-.004f*vsin(q.y*40.f+P[T]*30.f),vmax(q.y-.96f,.3f-q.y));st=((f>.001f)&(f<.995f))?st:S(9.f);add<C>(h,st*.8f,C3(.72f,.02f,.03f),1.f,.5f,.1f);
}
template<bool C> IN void pools(Hit&h,V3 p){float sx=4.0f,sz=6.6f;V ix=vmin(vmax(vround(p.x/sx),-3.f),3.f),iz=vmin(vmax(vround(-p.z/sz),0.f),11.f);V3 q={p.x-ix*sx,p.y,p.z+iz*sz};
 V n=iz*7.f+vabs(ix)*2.f+(ix>0.f?S(1.f):S(0.f));V f=sat((P[pfill]-n*.05f)/.55f);
 V x=vabs(q.x)-1.25f,z=vabs(q.z)-2.5f;V hole=vmax(vmax(x,z),-.45f-q.y);V fl=vmax(p.y,-hole);
 V3 c=C3(.80f,.77f,.70f);if(C){V e=vmax(x,z);V a=p.x/.5f,b=p.z/.5f;V fa=a-vfl(a),fb=b-vfl(b);c=c*(.90f+.10f*sst(.0f,.05f,vmin(vmin(fa,1.f-fa),vmin(fb,1.f-fb))));c=mix(c,C3(.95f,.96f,.97f),sst(.16f,.15f,e));c=mix(c,C3(.10f,.62f,.80f),sst(-.02f,-.05f,p.y));V ln=q.x/.25f;V lf=vabs(ln-vfl(ln)-.5f);c=mix(c,C3(.03f,.12f,.4f),sst(.12f,.1f,lf)*sst(-.40f,-.44f,p.y));V out=vmax(vabs(p.x)-14.6f,vmax(p.z-3.6f,-p.z-76.4f));c=mix(c,C3(.30f,.52f,.22f),sst(0.f,.05f,out));}
 add<C>(h,fl*.9f,c,.25f);
 V lv=-.44f+.39f*f+.006f*vsin(q.x*8.f+P[T]*3.f+q.z*3.f)*vsin(q.z*7.f-P[T]*2.f);V w=vmax(vmax(x,z)+.002f,q.y-lv);w=(f>.004f)?w:S(9.f);add<C>(h,w*.8f,C3(.62f,.012f,.022f),1.f,.3f,.09f);
 V k=vmin(vmax(vround(q.x/.3125f),-3.f),3.f);V rx=q.x-k*.3125f,ry=q.y-lv-.005f;V rp=vmax(vsqrt(rx*rx+ry*ry)-.022f,z);if(C){V sg=q.z*4.f;V o=sg-vfl(sg);add<C>(h,rp,mix(C3(.97f,.97f,.97f),C3(.98f,.75f,.05f),sst(.48f,.52f,o)),.4f);}else h.d=vmin(h.d,rp);
 V kb=vmin(vmax(vround((q.x-.156f)/.3125f),-4.f),3.f);V3 bq={q.x-.156f-kb*.3125f,q.y,vabs(q.z)-2.62f};add<C>(h,box(bq,{0,.055f,0},{.07f,.055f,.07f},.015f),C3(.93f,.95f,.97f),.4f);
}
template<bool C> IN void studio(Hit&h,V3 p){V3 c=C3(P[bgr],P[bgg],P[bgb]);if(P[floorn]>.5f){add<C>(h,p.y-P[floory],c,.55f);}}
template<bool C> IN void outdoor(Hit&h,V3 p){V3 g=C3(.22f,.52f,.13f);if(C){V n=noise(p*2.f)*.5f+noise(p*9.f)*.5f;g=g*(1.f+n*.22f);V pa=vabs(p.z+.0f)-.95f;V3 pc=C3(.66f,.50f,.36f)*(1.f+noise(p*14.f)*.10f);g=mix(pc,g,sst(-.03f,.05f,pa+noise(p*3.f)*.04f));}
 add<C>(h,p.y+vexp(-(p.z+7.f)*(p.z+7.f)*.12f)*-.9f*(1.f+.4f*vsin(p.x*.6f)),g,.05f);
 V id=vround(p.x/1.9f);V r1=hash(id+3.f),r2=hash(id*1.7f+9.f);V3 q={p.x-id*1.9f-(r1-.5f)*.5f,p.y,p.z+3.0f+r2*1.2f};V b=len(q-F3{0,1.5f,0})-1.5f;V sz=.8f+r1*.45f;if(any(b,.6f)){V tr=cap(q,{0,0,0},{0,1.1f,0},.10f,.075f);add<C>(h,tr*.8f,C3(.30f,.18f,.09f),.1f);V cr=smin(sph(q,{0,1.75f,0},.55f),smin(sph(q,{.38f,1.5f,.1f},.40f),sph(q,{-.36f,1.45f,.05f},.42f),.15f),.15f);cr=cr+noise(q*7.f)*.05f+(1.f-sz)*.22f;add<C>(h,cr*.75f,C3(.13f,.42f,.12f),.12f,.35f);}else h.d=vmin(h.d,vmax(b,.05f));}
template<bool C> IN void leash(Hit&h,V3 p){if(P[lead]<.5f)return;F3 a={P[ldax],P[lday],P[ldaz]},b={P[ldbx],P[ldby],P[ldbz]};F3 m=(a+b)*.5f+F3{0,-.12f,0};F3 pr=a;V d=S(9.f);for(int i=1;i<=7;i++){float k=i/7.f;F3 c=lerp(lerp(a,m,k),lerp(m,b,k),k);d=vmin(d,cap(p,pr,c,.011f,.011f));pr=c;}add<C>(h,d,C3(.98f,.72f,.06f),.3f);}
template<bool C> IN void map(Hit&h,V3 p){h.d=S(1e3f);if(C){h.col=C3(0,0,0);h.gl=h.ss=h.em=S(0);}
 if(SC==0)room<C>(h,p);else if(SC==1){if(P[nocell]<.5f)cells<C>(h,p);if(P[boty]>-3)bottles<C>(h,p);}else if(SC==2)tubs<C>(h,p);else if(SC==3)pools<C>(h,p);else if(SC==4)studio<C>(h,p);else outdoor<C>(h,p);
 if(hton)heartf<C>(h,p);leash<C>(h,p);if(ch[0].on)charf<C>(h,p,ch[0]);if(ch[1].on)charf<C>(h,p,ch[1]);if(ch[2].on)charf<C>(h,p,ch[2]);if(NG)listf<C>(h,p,0);}
static __attribute__((noinline)) V mapd(V3 p){Hit h;map<false>(h,p);return h.d;}
static __attribute__((noinline)) void mapc(V3 p,Hit&h){map<true>(h,p);}
static F3 ro,cf,cr,cu,L;static float foc,tmax,fogd;
static V3 env(V3 d){if(SC==1){V u=sst(-.6f,1.f,d.y);V3 c=mix(C3(.10f,.004f,.01f),C3(.75f,.16f,.12f),u);V sb=sst(.80f,.90f,dot(d,nrm(F3{-.5f,.65f,.6f})));V s2=sst(.90f,.95f,dot(d,nrm(F3{.8f,.1f,.45f})));return c+C3(3.6f,3.0f,2.8f)*sb+C3(.6f,1.1f,2.2f)*s2;}
 V u=sst(-.2f,.8f,d.y);V3 c=mix(C3(.45f,.42f,.40f),C3(.80f,.92f,1.05f),u);V sb=sst(.90f,.94f,dot(d,nrm(F3{-.55f,.55f,.62f})));return c+C3(2.4f,2.2f,1.9f)*sb;}
static void shade(V px,V py,V3&col,V&dep,V&idk,V t0,V g0){
 V3 rd=nrm(V3{cr.x*px+cu.x*py+cf.x*foc,cr.y*px+cu.y*py+cf.y*foc,cr.z*px+cu.z*py+cf.z*foc});V t=t0;I live=t<9e9f;V res=S(1.f);
 for(int i=0;i<150;i++){V3 p={ro.x+rd.x*t,ro.y+rd.y*t,ro.z+rd.z*t};V d=mapd(p);live=live&(d>t*.0004f+.0002f)&(t<tmax);t=live?t+d:t;if(!_mm512_movepi32_mask((__m512i)live))break;}
 V3 p={ro.x+rd.x*t,ro.y+rd.y*t,ro.z+rd.z*t};I hit=t<tmax;Hit h;mapc(p,h);
 V e=t*.0006f+.0006f;V a=mapd({p.x+e,p.y-e,p.z-e}),b=mapd({p.x-e,p.y-e,p.z+e}),c=mapd({p.x-e,p.y+e,p.z-e}),d=mapd({p.x+e,p.y+e,p.z+e});V3 n=nrm(V3{a-b-c+d,c-a-b+d,b-a-c+d});
 // AO
 float as=SC==3?2.2f:SC==1?1.6f:1.f;V ao=S(0);float w=1;for(int i=1;i<=4;i++){float r=.035f*i*i*.55f*as;V3 q=p+n*r;ao=ao+(r-mapd(q))*w/r*.27f;w*=.78f;}ao=sat(1.f-ao);
 // shadow
 V sh=S(1.f),st=S(.02f)+t*.002f;V ndl=dot(n,L);float mxs=SC==3?5.f:3.2f,shy=SC==0?2.85f:1e9f;I sl=(ndl>0.f)&hit;if(_mm512_movepi32_mask((__m512i)sl)){for(int i=0;i<40;i++){V3 q={p.x+n.x*.008f+L.x*st,p.y+n.y*.008f+L.y*st,p.z+n.z*.008f+L.z*st};V dd=mapd(q);sh=sl?vmin(sh,dd*11.f/st+.0f):sh;st=st+vmin(vmax(dd,.012f),.35f);sl=sl&(sh>.005f)&(st<mxs)&(q.y<shy);if(!_mm512_movepi32_mask((__m512i)sl))break;}}sh=sat(sh);sh=sh*sh*(3.f-2.f*sh);
 V dif=sat(ndl)*sh;V wrap=sat((ndl+.45f)/1.45f)*(.45f+.55f*sh);V sky=.5f+.5f*n.y;V bou=sat(.5f-.5f*n.y);V fre=1.f-sat(-dot(n,rd));V f2=fre*fre;V f5=f2*f2*fre;
 V3 li;
 if(SC==1){li=C3(2.3f,1.9f,1.75f)*dif+C3(.55f,.20f,.18f)*(sky*ao)+C3(.35f,.10f,.10f)*(bou*ao)+C3(.25f,.45f,1.0f)*(sat(dot(n,nrm(F3{.9f,.15f,-.35f})))*ao);}
 else{li=C3(2.35f,2.05f,1.70f)*dif+C3(.52f,.62f,.74f)*(sky*ao)+C3(.42f,.32f,.24f)*(bou*ao)+C3(.30f,.28f,.30f)*(sat(n.z*.6f+.4f)*ao);}
 if(P[night]>.5f){li=C3(.42f,.62f,1.15f)*dif+C3(.10f,.14f,.30f)*(sky*ao)+C3(.06f,.06f,.12f)*(bou*ao);V3 lp={S(P[lpx])-p.x,S(P[lpy])-p.y,S(P[lpz])-p.z};V ld=len(lp);li=li+C3(1.9f,1.05f,.42f)*(sat(dot(n,lp)/ld*.7f+.3f)*ao/(.35f+ld*ld*1.1f));}
 if(SC==4){li=li+C3(.35f,.55f,.9f)*(sat(dot(n,nrm(F3{.85f,.25f,-.5f})))*ao);}
 if(SC==0&&P[gobo]>.5f){/* window light patches on the wall */V wx=p.x-.55f-(p.y-1.6f)*.35f,wy=p.y-1.75f;V g=vmax(vabs(vabs(wx)-.30f)-.27f,vabs(vabs(wy)-.33f)-.29f);V m=sst(.05f,-.05f,g)*sst(-1.93f,-1.97f,p.z);li=li+C3(1.15f,.85f,.42f)*m;}
 V3 cl=h.col*li;cl=cl+h.col*C3(1.15f,.42f,.26f)*(h.ss*(wrap-dif*.6f)*.75f);
 V3 r=rd-n*(2.f*dot(rd,n));V3 en=env(r);V kr=h.gl*(.045f+.955f*f5*.75f);kr=kr*(SC==1?1.35f:1.f);cl=cl*(1.f-kr)+en*(kr*(ao*.6f+.4f)*(.35f+.65f*sh));
 V3 hv=nrm(V3{L.x-rd.x,L.y-rd.y,L.z-rd.z});V nh=sat(dot(n,hv));V s8=nh*nh;s8=s8*s8;s8=s8*s8;V s32=s8*s8;s32=s32*s32;V s128=s32*s32;s128=s128*s128;cl=cl+C3(1.6f,1.5f,1.35f)*((s32*.16f+s128*.9f*h.gl)*h.gl*sh*sat(ndl*4.f));
 cl=cl+C3(.55f,.65f,.8f)*(f2*fre*.28f*ao*sst(-.2f,.6f,n.y+.2f));
 cl=cl+h.col*h.em*1.6f;
 // fog
 V3 bg;if(SC==1){V u=sst(-1.f,1.f,rd.y);bg=mix(C3(.055f,.002f,.008f),C3(.30f,.022f,.030f),u);V gl=sat(dot(rd,nrm(F3{0,.1f,-1.f})));gl=gl*gl;gl=gl*gl;gl=gl*gl;bg=bg+C3(.42f,.05f,.05f)*(gl*gl);}else{V u=sst(-.02f,.35f,rd.y);bg=mix(C3(1.35f,1.45f,1.5f),C3(.16f,.62f,1.55f),u);if(SC==5)bg=mix(C3(1.25f,1.35f,1.35f),C3(.20f,.68f,1.5f),sst(0.f,.45f,rd.y));if(SC==4){V rr=sat(dot(rd,cf));V z=(1.f-rr)*9.f;V3 bc=C3(P[bgr],P[bgg],P[bgb]);bg=mix(bc*1.9f,bc*.55f,sat(z));}if(SC==2)bg=mix(C3(1.15f,1.35f,1.35f),C3(.25f,.75f,.85f),sst(0.f,.5f,rd.y));}
 V fg=1.f-vexp(-t*t*fogd*fogd);cl=mix(cl,bg,fg);cl.x=hit?cl.x:bg.x;cl.y=hit?cl.y:bg.y;cl.z=hit?cl.z:bg.z;
 if(SC==1&&P[boty]>-3){V g=S(.5f);I gl=g<99.f;for(int i=0;i<60;i++){V3 q={ro.x+rd.x*g,ro.y+rd.y*g,ro.z+rd.z*g};V dd=bottleglass(q)*.8f;gl=gl&(dd>.001f)&(g<t)&(g<9.f);g=gl?g+dd:g;if(!_mm512_movepi32_mask((__m512i)gl))break;}
  I gh=(g<t)&(g<8.9f);if(_mm512_movepi32_mask((__m512i)gh)){V3 q={ro.x+rd.x*g,ro.y+rd.y*g,ro.z+rd.z*g};float z=.002f;V a1=bottleglass({q.x+z,q.y-z,q.z-z}),b1=bottleglass({q.x-z,q.y-z,q.z+z}),c1=bottleglass({q.x-z,q.y+z,q.z-z}),d1=bottleglass({q.x+z,q.y+z,q.z+z});V3 m=nrm(V3{a1-b1-c1+d1,c1-a1-b1+d1,b1-a1-c1+d1});V fr=1.f-sat(-dot(m,rd));V f4=fr*fr*fr;V3 rr=rd-m*(2.f*dot(rd,m));V3 o=cl*(.90f-.25f*f4)+C3(.55f,.70f,.85f)*(.05f+.55f*f4)+env(rr)*(.05f+.35f*f4);cl.x=gh?o.x:cl.x;cl.y=gh?o.y:cl.y;cl.z=gh?o.z:cl.z;}}
 if(NGH&&any(g0,tmax)){V g=g0;I gl=g<tmax;for(int i=0;i<90;i++){V3 q={ro.x+rd.x*g,ro.y+rd.y*g,ro.z+rd.z*g};Hit gg;gg.d=S(1e3f);listf<false>(gg,q,1);gl=gl&(gg.d>.0015f)&(g<t)&(g<tmax);g=gl?g+gg.d:g;if(!_mm512_movepi32_mask((__m512i)gl))break;}
  I gh=(g<t)&(g<tmax-.1f);if(_mm512_movepi32_mask((__m512i)gh)){V3 q={ro.x+rd.x*g,ro.y+rd.y*g,ro.z+rd.z*g};float z=.003f;Hit A1,B1,C1,D1;A1.d=B1.d=C1.d=D1.d=S(1e3f);listf<false>(A1,{q.x+z,q.y-z,q.z-z},1);listf<false>(B1,{q.x-z,q.y-z,q.z+z},1);listf<false>(C1,{q.x-z,q.y+z,q.z-z},1);listf<false>(D1,{q.x+z,q.y+z,q.z+z},1);
   V3 m=nrm(V3{A1.d-B1.d-C1.d+D1.d,C1.d-A1.d-B1.d+D1.d,B1.d-A1.d-C1.d+D1.d});Hit gc;gc.d=S(1e3f);gc.col=C3(0,0,0);gc.gl=gc.ss=gc.em=S(0);listf<true>(gc,q,1);V fr=1.f-sat(-dot(m,rd));V f3=fr*fr;V al=sat(gc.em+(.95f-gc.em)*f3*fr*.75f);V df=sat(dot(m,L)*.5f+.5f);V3 o=mix(cl,gc.col*(C3(1.5f,1.45f,1.4f)*df+C3(.35f,.4f,.5f)),al);V3 rr=rd-m*(2.f*dot(rd,m));o=o+env(rr)*(.03f+.10f*f3);cl.x=gh?o.x:cl.x;cl.y=gh?o.y:cl.y;cl.z=gh?o.z:cl.z;}}
 col=cl;dep=hit?t:S(tmax);idk=(h.col.x*3.f+h.col.y*5.f+h.col.z*7.f)*.35f+n.x*.5f+n.y*.7f+n.z*.3f;
}
IN void satu(V3&c){V l=c.x*.3f+c.y*.6f+c.z*.1f;c=C3(0,0,0)+V3{l,l,l}+(c-V3{l,l,l})*(SC==1?1.05f:1.22f);c.x=vmax(c.x,0.f);c.y=vmax(c.y,0.f);c.z=vmax(c.z,0.f);}
IN V tm(V x){x=x*P[expo];return sat((x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f));}
static float AAT=getenv("AAT")?atof(getenv("AAT")):.16f;
extern "C" void render(const float*gl,int ng,const float*pl,const float*par,int w,int hh,float*out,float*depth,int aa){
 memcpy(P,par,sizeof P);SC=(int)P[scene];ro={P[cx],P[cy],P[cz]};F3 ta={P[ax],P[ay],P[az]};cf=nrm(ta-ro);cr=nrm(cross(cf,{sinf(P[croll]),cosf(P[croll]),0}));cu=cross(cr,cf);foc=P[fov];
 L=SC==1?nrm({-.55f,.75f,.75f}):SC==3?nrm({-.55f,.62f,.45f}):nrm({-.55f,.80f,.70f});tmax=SC==3?140.f:SC==2?40.f:SC==1?11.f:SC==5?30.f:14.f;fogd=SC==3?.0085f:SC==2?.016f:SC==1?.13f:SC==4?.075f:SC==5?.035f:.0f;
 setch(0);setch(1);setch(2);setlist(gl,ng,pl);hton=P[hs]>0;if(hton){ht.pos={P[hx],P[hy],P[hz]};ht.R=mm(rX(P[hrx]),mm(rZ(P[hrz]),rY(P[hry])));ht.s=P[hs];ht.beat=0;ht.atr=0;ht.face=0;
  for(int i=0;i<6;i++)cor[i].clear();
  const float cv[6][8][2]={{{.02f,.36f},{.13f,.16f},{.20f,-.05f},{.25f,-.25f},{.31f,-.45f},{.37f,-.66f},{.42f,-.8f},{9,9}},{{.13f,.16f},{.33f,.06f},{.47f,-.10f},{.54f,-.28f},{.55f,-.42f},{9,9}},{{.20f,-.05f},{.05f,-.20f},{-.04f,-.36f},{-.06f,-.48f},{9,9}},{{.09f,.18f},{.27f,-.08f},{.34f,-.30f},{.42f,-.52f},{.46f,-.70f},{9,9}},{{-.17f,.33f},{-.36f,.20f},{-.52f,.02f},{-.50f,-.15f},{-.34f,-.34f},{-.15f,-.50f},{9,9}},{{-.36f,.20f},{-.28f,.0f},{-.18f,-.18f},{-.14f,-.34f},{9,9}}};
  for(int i=0;i<6;i++)for(int j=0;j<8&&cv[i][j][0]<8;j++){F3 q={cv[i][j][0],cv[i][j][1],1.5f};for(int k=0;k<60;k++){V x,y,z;V d=hbase(V3{S(q.x),S(q.y),S(q.z)},x,y,z);float m=smin(d,z,.06f)[0];q.z-=m*.8f;if(m<.002f||q.z<-.3f)break;}cor[i].push_back(q);}
  for(int i=0;i<6;i++){std::vector<F3> o=cor[i],n;int m=o.size();for(int j=0;j+1<m;j++){F3 a=o[j?j-1:0],b=o[j],c=o[j+1],d=o[j+2<m?j+2:m-1];for(int k=0;k<4;k++){float u=k/4.f;F3 q=(b*2+(c-a)*u+(a*2-b*5+c*4-d)*(u*u)+(b*3-a-c*3+d)*(u*u*u))*.5f;float w=sinf((j*4+k)*.95f+i*2)*.016f;q.x+=w;q.z=1.5f;for(int z=0;z<60;z++){V x,y,t;V dd=hbase(V3{S(q.x),S(q.y),S(q.z)},x,y,t);float mm=smin(dd,t,.06f)[0];q.z-=mm*.8f;if(mm<.002f||q.z<-.4f)break;}n.push_back(q);}}n.push_back(o[m-1]);cor[i]=n;}
  float sq=P[beat];for(int i=0;i<6;i++)for(auto&q:cor[i]){float r=1-.085f*sq;q={q.x*r,q.y*r+ -.0f,q.z*r};}
  ht.beat=P[beat];ht.atr=P[atri];ht.face=P[hface]>.5f;ht.legs=P[hlegs];ht.blink=P[hblink];ht.look=nrm({P[hlx],P[hly],1});}
 std::vector<float> id(w*hh);int W4=(w+3)/4,H4=(hh+3)/4;float inv=2.f/hh;
 const int TS=16;int TW=(w+TS-1)/TS,TH=(hh+TS-1)/TS;std::vector<float> T0(TW*TH+16),G0(TW*TH+16);{float cr0=inv*(TS*.5f+1.f)*1.4143f/foc;for(int o=0;o<TW*TH;o+=16){V x,y;for(int i=0;i<16;i++){int q=o+i<TW*TH?o+i:TW*TH-1;x[i]=((q%TW)*TS+TS*.5f-w*.5f)*inv;y[i]=-((q/TW)*TS+TS*.5f-hh*.5f)*inv;}V3 rd=nrm(V3{cr.x*x+cu.x*y+cf.x*foc,cr.y*x+cu.y*y+cf.y*foc,cr.z*x+cu.z*y+cf.z*foc});
   for(int ps=0;ps<(NGH?2:1);ps++){V t=S(.05f);I lv=t<9e9f;for(int i=0;i<90;i++){V3 p={ro.x+rd.x*t,ro.y+rd.y*t,ro.z+rd.z*t};V d;if(ps){Hit g;g.d=S(1e3f);listf<false>(g,p,1);d=g.d;}else d=mapd(p);V st=(d-t*cr0)/(1.f+cr0);lv=lv&(st>.004f)&(t<tmax);t=lv?t+st:t;if(!_mm512_movepi32_mask((__m512i)lv))break;}for(int i=0;i<16;i++)(ps?G0:T0)[o+i]=t[i]>=tmax?tmax+1.f:t[i]*(ps?1.f:.999f);}}
  if(!NGH)std::fill(G0.begin(),G0.end(),tmax+1.f);}
 std::vector<char> FT(TW*TH,0);if(P[aafar]>0&&w%8==0&&hh%8==0)for(int i=0;i<TW*TH;i++)FT[i]=T0[i]>P[aafar]&&G0[i]>tmax;
 for(int by=0;by<hh/8;by++)for(int bx=0;bx<w/8;bx++){int tq=(by*8/TS)*TW+bx*8/TS;if(!FT[tq])continue;V x,y;for(int i=0;i<16;i++){x[i]=((bx*8+(i&3)*2)+1.f-w*.5f)*inv;y[i]=-((by*8+(i>>2)*2)+1.f-hh*.5f)*inv;}V3 c;V d,k;shade(x,y,c,d,k,S(T0[tq]),S(G0[tq]));satu(c);c.x=tm(c.x);c.y=tm(c.y);c.z=tm(c.z);
  for(int i=0;i<16;i++)for(int q=0;q<4;q++){int o=(by*8+(i>>2)*2+(q>>1))*w+bx*8+(i&3)*2+(q&1);out[o*3]=c.x[i];out[o*3+1]=c.y[i];out[o*3+2]=c.z[i];depth[o]=d[i];id[o]=k[i];}}
 for(int by=0;by<H4;by++)for(int bx=0;bx<W4;bx++){if(FT[(by*4/TS)*TW+bx*4/TS])continue;V x,y;for(int i=0;i<16;i++){x[i]=((bx*4+(i&3))+.5f-w*.5f)*inv;y[i]=-((by*4+(i>>2))+.5f-hh*.5f)*inv;}int tq=(by*4/TS)*TW+bx*4/TS;V3 c;V d,k;shade(x,y,c,d,k,S(T0[tq]),S(G0[tq]));satu(c);c.x=tm(c.x);c.y=tm(c.y);c.z=tm(c.z);
  for(int i=0;i<16;i++){int X=bx*4+(i&3),Y=by*4+(i>>2);if(X>=w||Y>=hh)continue;int o=Y*w+X;out[o*3]=c.x[i];out[o*3+1]=c.y[i];out[o*3+2]=c.z[i];depth[o]=d[i];id[o]=k[i];}}
 if(aa){std::vector<int> E;for(int y=1;y<hh-1;y++)for(int x=1;x<w-1;x++){int o=y*w+x;if(P[aafar]>0&&depth[o]>P[aafar])continue;float m=0,lum=out[o*3]+out[o*3+1]*2+out[o*3+2]*.6f;const int nb[4]={1,-1,w,-w};for(int k=0;k<4;k++){int q=o+nb[k];m=fmaxf(m,fabsf(lum-(out[q*3]+out[q*3+1]*2+out[q*3+2]*.6f)));}if(m>AAT)E.push_back(o);}
  const float jx[4]={-.375f,.125f,.375f,-.125f},jy[4]={-.125f,-.375f,.125f,.375f};std::vector<float> ac(E.size()*3,0.f);
  for(size_t s=0;s<E.size();s+=4){V x=S(0),y=S(0);for(int i=0;i<16;i++){size_t j=s+(i>>2);if(j>=E.size())j=E.size()-1;int o=E[j];x[i]=((o%w)+.5f+jx[i&3]-w*.5f)*inv;y[i]=-((o/w)+.5f+jy[i&3]-hh*.5f)*inv;}V tt,gg;for(int i=0;i<16;i++){size_t j=s+(i>>2);if(j>=E.size())j=E.size()-1;int o=E[j],q=(o/w/TS)*TW+(o%w)/TS;tt[i]=T0[q];gg[i]=G0[q];}V3 c;V d,k;shade(x,y,c,d,k,tt,gg);satu(c);c.x=tm(c.x);c.y=tm(c.y);c.z=tm(c.z);for(int i=0;i<16;i++){size_t j=s+(i>>2);if(j<E.size()){ac[j*3]+=c.x[i]*.25f;ac[j*3+1]+=c.y[i]*.25f;ac[j*3+2]+=c.z[i]*.25f;}}}
  for(size_t j=0;j<E.size();j++)for(int k=0;k<3;k++)out[E[j]*3+k]=ac[j*3+k];}
}
