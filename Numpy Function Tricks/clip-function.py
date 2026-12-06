# CLIP -> numpu.clip() function is used to Clip (limit) the values in an array.

import numpy as np 
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.clip(a,a_min=25,a_max=75))