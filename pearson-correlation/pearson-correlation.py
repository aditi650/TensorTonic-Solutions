import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    #Steps:  Calculate mean according to the features, centre them, sample the covariance of each element, take out the diag elements, find the square root, calulate the outerproduct with std dev and transpose of it. specify nan if the outerproduct is o, calulate correlatioon using np didvide sample covaariance and outer product.
   
    X = np.array(X, dtype =float)
    N, D = X.shape
    mean = np.mean(X, axis = 0)
    centre = X - mean
    sample_cov = (centre.T @ centre) /( N - 1)
    diag_elements = np.diag(sample_cov)
    std_dev = np.sqrt(diag_elements)
    outer_product = np.outer(std_dev, std_dev)
    outer_product = np.where(outer_product == 0, np.nan, outer_product)
    p_correlation =  np.divide(sample_cov, outer_product)
    return p_correlation