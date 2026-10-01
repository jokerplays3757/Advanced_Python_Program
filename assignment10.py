#Apply NumPy to create a one-dimensional array containing the numbers from 1 to 10, 
#perform slicing operations, compute statistical measures (sum, mean, maximum, and minimum),
#and apply broadcasting to modify the array elements.

import numpy as np

ar = np.arange(1, 11, dtype = int)
ar1 = ar[:5]
print(ar)
print(ar1)

s = np.sum(ar)
mean = np.mean(ar)
maximum = ar.max()
minimum = ar.min()
print(s, mean, maximum, minimum)


