import cv2,sys,glob,numpy as np
R=[]
for f in sys.argv[2:]:
    c=cv2.VideoCapture(f); n=int(c.get(7)); I=[]
    want=[int(x) for x in np.linspace(3,n-4,18)]; j=0
    for i in range(n):
        ok=c.grab()
        if j<18 and i==want[j]: I.append(cv2.resize(c.retrieve()[1],(144,256),interpolation=cv2.INTER_AREA)); j+=1
    assert len(I)==18,(f,n,len(I)); R.append(np.hstack(I))
cv2.imwrite(sys.argv[1],np.vstack(R))
