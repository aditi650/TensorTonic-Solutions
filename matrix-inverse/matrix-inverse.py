import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    # For a gauss jordaan elimination there are two formulaes, For zero elements Ri = Ri - element to eliminate(rj) and for non zero elements ri = ri /pivot of ri.
    #Steps: find the shape n of a(o, create identity matrix using n so that it forms a sqyare martrix with equalnumber of rows and columns with A, stack A and I horizontally, then make the diagonal element 1, make the non diagnoal element 0, loop it through the matrix, if the pivot is zero then swap the row, extract the inverse.
    A = np.array(A, dtype = float)
    n = A.shape[0]
    I = np.eye(n)
    aug = np.hstack((A,I))
    for i in range(n):
        if aug[i,i] == 0:
            for k in range(i + 1, n):
                if aug[k,i] != 0:
                    aug[[i,k]] = aug[[k,i]]
                    break
            else:
                return None
        pivot = aug[i,i] 
        aug[i,:] = aug[i,:] / pivot
        for j in range(n):
            if i != j:
                factor = aug[j,i]
                aug[j,:] = aug[j,:] - factor * aug[i,:]
    return aug[:, n:]   
             
        
    

    
    
    