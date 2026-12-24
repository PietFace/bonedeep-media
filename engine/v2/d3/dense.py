import sys,cv2,numpy as np,film
from concurrent.futures import ProcessPoolExecutor
def f(a):
    e=film.load(a[0]); return cv2.resize(film.frame(e.TOT*a[1],e,.3),(216,384),interpolation=cv2.INTER_AREA)
if __name__=="__main__":
    n=10; J=[(i,(k+.62)/n) for i in sys.argv[2:] for k in range(n)]
    with ProcessPoolExecutor(2) as ex: I=list(ex.map(f,J))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[a:a+n]) for a in range(0,len(I),n)]))
