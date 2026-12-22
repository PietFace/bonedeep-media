"""python3 sheets.py out.jpg id:t,t,... ..."""
import sys, subprocess, cv2, numpy as np
rows=[]
for a in sys.argv[2:]:
    i,ts=a.split(":"); subprocess.run([sys.executable,"ep.py",i,"sheet",f"/tmp/_{i}.jpg",*ts.split(",")],check=True); rows.append(cv2.imread(f"/tmp/_{i}.jpg"))
w=max(r.shape[1] for r in rows); cv2.imwrite(sys.argv[1],np.vstack([np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in rows]))
