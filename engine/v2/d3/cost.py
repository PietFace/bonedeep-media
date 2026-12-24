import time,film,sys
tot=0
for id in open('todo3.txt').read().split():
    import glob
    if id=="END" or glob.glob(f"out/*-{id}-3d.mp4"): continue
    e=film.load(id); S=[s[0] for s in e.shots]+[e.TOT]; c=0; o=[]
    for a,b in zip(S,S[1:]):
        q=0
        for f in(.3,.75): s=time.process_time(); film.frame(a+(b-a)*f,e,.4); q+=(time.process_time()-s)/2
        c+=q*(b-a)*30; o.append(round(q,2))
    tot+=c; print(id,round(c/60*5,1),o,flush=True)
print(tot*5/3600)
