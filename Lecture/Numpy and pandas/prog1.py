#Create an array containing five numbers and print:
# 1. The array.
# 2. Its type.
# 3. Its dimensions.

import numpy as np

a=np.array([10,20,30,40,50])
# print(a)
# print(type(a))
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)