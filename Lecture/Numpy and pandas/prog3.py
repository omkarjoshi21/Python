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

# Create a NumPy array using np.arange() with these requirements:
# 1. Starting number should be 10.
# 2. Ending limit should be 100.
# 3. Difference between consecutive numbers should be 10.
# 4. Print the array.
# 5. Print its data type.
# 6. Print its size.

c=np.arange(10,100,10)
print(c)

d=np.linspace(10,100,10)
print(d)

e=np.array(50)
print(e)
print(e.ndim)
print(e.dtype)