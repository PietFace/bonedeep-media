import sys,cv2,numpy as np,film
from concurrent.futures import ProcessPoolExecutor
def f(a): return cv2.resize(film.frame(a[1],film.load(a[0]),.45),(360,640),interpolation=cv2.INTER_AREA)
if __name__=="__main__":
    R=[]
    J=[(x.split(":")[0],[float(q) for q in x.split(":")[1].split(",")]) for x in sys.argv[2:]]; n=max(len(b) for _,b in J)
    with ProcessPoolExecutor(2) as ex: I=list(ex.map(f,[(a,q) for a,b in J for q in b]))
    i=0
    for a,b in J: r=I[i:i+len(b)]; i+=len(b); r+=[np.zeros((640,360,3),np.uint8)]*(n-len(b)); R.append(np.hstack(r))
    cv2.imwrite(sys.argv[1],np.vstack(R))
