import sys,film,traceback,numpy as np
for i in sys.argv[1:]:
    try:
        e=film.load(i); mx=0
        for t in np.arange(0,e.TOT,.21):
            sh=film.shotat(t,e); p=sh[1](t,e); film.overlay(t,e,sh,p); mx=max(mx,sum(len(g.p) for g in p.get("L",[])))
        for r,*x in e.ep.get("sfx",[])+e.m.get("sfx",[])+e.ep["end"]+e.ep["stamps"]+e.ep["music"]: e.w(r) if isinstance(r,str) else 0
        print("ok",i,round(e.TOT,1),[round(s[0],1) for s in e.shots],"prims",mx)
    except Exception: print("ERR",i); traceback.print_exc(limit=-3)
