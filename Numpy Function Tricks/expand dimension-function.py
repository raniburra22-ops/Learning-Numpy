# EXPAND-DIMENSION -> With the help of numpy expand_dims() method, we can get the expanded dimensions of an array.

import numpy as np
a = np.random.randint(1,100,15)
print(a.shape)
print(np.expand_dims(a,axis=0))
print(np.expand_dims(a,axis=0).shape)
print(np.expand_dims(a,axis=1))
