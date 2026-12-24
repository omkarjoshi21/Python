import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])
print("Array:", arr)

print("First element:", arr[0])
print("Last element:", arr[-1])
print("Slice 1 to 4:", arr[1:4])

reshaped = arr.reshape(2, 3)
print("Reshaped 2x3:\n", reshaped)
print("Shape:", reshaped.shape)
