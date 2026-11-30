import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    x, p = np.array(x), np.array(p)
    #Check p = 1, x*p = array multiply,sum array
    return float(np.sum(np.multiply(x,p)))
    
    
    
    
    
    