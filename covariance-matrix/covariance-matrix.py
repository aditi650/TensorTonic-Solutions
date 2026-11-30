import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
   # Steps : Identify the shape of the matrix, columnnwise mean calculation, find centered data by subtracting the mean of columns. Then transpose centred data. perporm matrix multiplication then divide it with n-1
    x = np.array(X)
    N, D = x.shape
    mean = np.mean(x,axis = 0)
    centre_matrix = np.subtract(x,mean)   
    cm_t = centre_matrix.T
    matrix_mul = cm_t @ centre_matrix
    covariance_mat = matrix_mul / (N -1)
    return covariance_mat