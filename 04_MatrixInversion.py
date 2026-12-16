import numpy as np
def matrix_inversion(matrix):
    try:
        return np.linalg.inv(matrix)
    except np.linalg.LinAlgError:
        print("Matrix is singular")
        return None
matrix = np.array([[1, 2],[3, 4]])
inverse = matrix_inversion(matrix)
if inverse is not None:
    print(inverse)

#The inverse of a square matrix A is another matrix A^{-1}, such that multiplying them produces an identity matrix.