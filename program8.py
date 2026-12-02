import numpy as np
arr=np.array([38, 74, 49, 88, 62])
l=list()
for i in arr:
    if i>=50:
        l.append(i)
l=np.array(l)
m=np.mean(l,axis=0)
print("Mean:",m)
print(len(l))