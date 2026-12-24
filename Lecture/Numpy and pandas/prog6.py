import numpy as np

mat = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrix:\n", mat)

print("Transpose:\n", mat.T)
print("Flattened:", mat.flatten())

rand_arr = np.random.randint(1, 50, size=5)
print("Random array:", rand_arr)
print("Sorted:", np.sort(rand_arr))
