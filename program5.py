import numpy as np
evens=np.arange(2,21,2)
py_list=[5,10,15]
np_array=np.array([py_list])
print("Evens:",evens)
print("Evens dtype:",evens.dtype)
print("py_list",py_list*2)
print("np_array",np_array*2)