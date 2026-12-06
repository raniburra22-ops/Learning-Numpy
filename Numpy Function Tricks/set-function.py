import numpy as np
m = np.array([1,2,3,4,5])
n = np.array([3,4,5,6,7])

# UNION1D
print(np.union1d(m,n))

# INTERSECT1D
print(np.intersect1d(m,n))

# SETDIFF1D
print(np.setdiff1d(m,n))

# SETXOR1D
print(np.setxor1d(m,n))

# IN1D
print(np.in1d(m,1))