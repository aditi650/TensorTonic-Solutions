import numpy as np
#steps : convert the matrix to an array, define l1, l2, max, put them in a dic, retrieve the dic, replace o deno with 1, define output by dividing with orig matrix / norm , return output
def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    matrix = np.array(matrix)
    norm_value = np.sum(np.abs(matrix), axis = axis, keepdims = True) 
    l1 = norm_value
    l2 = np.sqrt(np.sum(np.square(matrix), axis = axis, keepdims = True))
    max_norm = np. max(np.abs(matrix), axis = axis, keepdims = True)
    norms = {"l1":l1, 
                "l2": l2,
                "max": max_norm}
    norm = norms[norm_type]
    norm = np.where(norm == 0, 1, norm)
    output = matrix / norm
    return output
  
    
    
    
    

    
    
    