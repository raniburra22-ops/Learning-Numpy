# ARGMAX -> The numpy.argmax() function returns indices of max element of the array in a particular axis.

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.argmax(a))
print(b)
print(np.argmax(b,axis=1))
print(np.argmax(b,axis=0))
print(a)
print(np.argmin(a))