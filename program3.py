import numpy as np

# 2D array: 2 rows and 3 columns, filled with zeros
zero = np.zeros((2,3))
print(zero)

# 2D array: 1 row and 2 columns, filled with integer ones
one = np.ones((1,2), dtype=int)

# 1D array: 2 elements, filled with integer ones
oness = np.ones((2,), dtype=int)

# 1D array: 2 elements, filled with floating-point ones
ones = np.ones((2), dtype=float)

print(one)
print(one.ndim)
print(oness)
print(oness.ndim)
print(ones)

# Generates 10 equally spaced values between 1 and 100 (inclusive)
linespace = np.linspace(1,100,10)
print(linespace)

# Generates values from 1 to 10 (excluding 11), with a step of 5
rangea = np.arange(1,11,5)
print(rangea)
print(rangea.astype(float))
print(rangea.astype(str))
