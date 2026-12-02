import numpy as np
arr=np.arange(10,21)
k=0
for i in arr:
    if k%2==0:
        print(i) 
    else:
        pass
print(arr[::-1])
a=arr[::5].copy()
print(a)
