# APPEND -> The numpy.append() appends values along the mentioned axis at the end of the array.

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(np.append(a,200))
print(np.append(b,np.ones((b.shape[0],1)),axis=1))
#print(np.append(b,np.random.random((b.shape[0],1)),axis=1))