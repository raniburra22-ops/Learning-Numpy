# PERCENTILE -> numpy.percentile() function is used to compute the nth percentile of the given data(array element)

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.percentile(a,100)) # 100 percentile is always max number
print(np.percentile(a,0)) # 0 percentile is always min number
print(np.percentile(a,50)) # 50 percentile is always median number

# Percentile Formula = (n/N)*100