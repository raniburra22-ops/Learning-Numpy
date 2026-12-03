# ISIN -> With the help of numpy.isin() method, we can see that one array having values are checked in a different numpy aaray having different elements with didderent sizes.

import numpy as np
a = np.random.randint(1,100,15)
print(a)
item = [10,20,30,40,50,60,70,80,90,100]
print(np.isin(a,item))
print(a[np.isin(a,item)])