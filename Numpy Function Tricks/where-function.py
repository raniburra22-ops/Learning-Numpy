# WHERE -> The numpy.where() function returns the indices of element of an input where the given codition is satisfied.
import numpy as np
a = np.random.randint(1,100,15)
print(a)

# Find all indices with values grather than 50.
print(np.where(a>50))

# Replace all vlaues > 50 with 0
# np.where(condition,true,false)
print(np.where(a>50,0,a))

# Replace all the even values with 0
print(np.where(a%2==0,0,a))
