import numpy as np
matrix=np.random.randint(10,101,(5,5))
print("Matrix:",matrix)
print("\nDiagonal elements:",np.diagonal(matrix))
print("\nElements greater than 50:",matrix[matrix>50])
print("\nReplace elements less than 30 with 0:\n",np.where(matrix<30,0,matrix))
print("\nModify array:",np.where(matrix%2==0,matrix*2,matrix))