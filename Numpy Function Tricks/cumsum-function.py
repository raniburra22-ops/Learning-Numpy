# CUMULATIVE SUM -> numpy.cumsum() function is used when we wants to compute the cumulative sum of array element over a given axis.

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.cumsum(a))
print(b)
print(np.cumsum(b,axis=0))
print(np.cumsum(b,axis=1))
print(np.cumprod(a))