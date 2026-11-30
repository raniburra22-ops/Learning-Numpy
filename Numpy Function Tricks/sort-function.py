# SORT -> Return a sorted copy of any array.

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.sort(a))
print(np.sort(a)[::-1])
print(b)
# for column wise -> (axis=0)
# for row wise -> (axis=1)
print(np.sort(b,axis=0))