import numpy as np
A = np.array([[1,2,3],[4,5,6],[7,8,9]])
B = np.array([[9,8,7],[6,5,4],[3,2,1]])
print("Matrix A:\n",A)
print("\nMatrix B:\n",B)
print("\nElement wise multiplication:",A*B)
print("\nMatrix multiplication (dot product):\n",np.dot(A,B))
print("Multiplication using @ operator:\n",A@B)
