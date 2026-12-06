# PUT -> The numpy.put() function replace specific element of an array with given values pf p_array. Array indexed works on flattened array.

import numpy as np 
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.put(a,[0,1],[110,530]))
print(a)