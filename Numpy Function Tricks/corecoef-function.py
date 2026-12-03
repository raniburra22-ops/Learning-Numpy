# CORRELATION COEFFICIENTS -> Returns Pearson product-moment correlation coefficients.

import numpy as np
salary = np.array([20000, 40000, 25000, 35000, 60000])
experience = np.array([1,3,2,4,2])
print(np.corrcoef(salary,experience))