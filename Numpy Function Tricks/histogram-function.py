# HISTOGRAM -> NUmpy has a build-in numpy.hitogram() function which represent the frequency of data distribution in the graphical form.

import numpy as np
a = np.random.randint(1,100,15)
b = np.random.randint(1,100,24).reshape(6,4)
print(a)
print(np.histogram(a,bins=[0,10,20,30,40,50,60,70,80,90,100])) 
print(np.histogram(a,bins=[0,50,100]))