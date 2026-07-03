import numpy as np
arr = np.random.randint(1, 51, 20)

matrix = arr.reshape(4, 5)

print("4x5 Matrix:")
print(matrix)

print("\nSum of all elements:", np.sum(matrix))
print("Mean of all elements:", np.mean(matrix))
print("Standard Deviation:", np.std(matrix))
print("\nMaximum Value in Each Row:",np.max(matrix, axis=1))