# DELETE -> The numpy.delete() funtion returns a new array with the deletion of sub-arrays along with the mention axis.

import numpy as np 
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.delete(a,[0,2,4]))