# Create a 2D NumPy array containing 6 numbers arranged in 2 rows and 3 columns.

# Print the following properties:
# 1. Number of dimensions.
# 2. Shape of the array.
# 3. Total number of elements.
# 4. Data type of elements.

import numpy as np

b=np.array([[12,14,16],[17,18,19]])
print(b)
print(b.ndim)
print(b.shape)
print(b.size)
print(b.dtype)