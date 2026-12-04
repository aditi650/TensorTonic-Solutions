import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    #steps: find the eigenvalues, find the detrminant, the real values, sort the real values, return numpy arrayin asc order
    matrix = np.array(matrix)
    eigenvalues = np.linalg.eigvals(matrix)
    if matrix.shape[0] != matrix.shape[1]:
        raise ValueError("Matrix must be a square")
    output = np.real(np.sort(np.array(eigenvalues)))
    return output
    
    