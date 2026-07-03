import numpy as np
arr = np.array([[10, 20, 30, 40],
[50, 60, 70, 80],
[90, 100, 110, 120]])
print("Array:")
print("\nExact 1st row:", arr[0])
print("\nExact last row:", arr[-1])
print("\nExact center 2x2 sub-array:", arr[1:3, 1:3])
print("\nExact all even numbers:", arr[arr % 2 == 0])