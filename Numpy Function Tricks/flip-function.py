# FLIP -> The numpyflip() function reverses the order of array element along the specified axis, preserving the shape of the array.

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.flip(a)) 
print(b)
print(np.flip(b))
print(np.flip(b,axis=0)) # columnwise
print(np.flip(b,axis=1)) # rowwise

