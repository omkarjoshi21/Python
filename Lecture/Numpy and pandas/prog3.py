# Create a NumPy array using np.zeros() with the following requirements:
# 1. Create a 1D array containing 7 elements.
# 2. All elements should be integers.
# 3. Print the array.
# 4. Print its data type.
# 5. Print its shape.

import numpy as np

a=np.zeros(7, dtype=int)
print(a)
print(a.dtype)
print(a.shape)

# Create a NumPy array using np.ones() with these requirements:
# 1. Create a 2D array with 3 rows and 4 columns.
# 2. All elements must be integers.
# 3. Print the array.
# 4. Print its dimensions.
# 5. Print its total number of elements.

b=np.ones((3,4),dtype=int)
print(b)
print(b.ndim)
print(b.size)
