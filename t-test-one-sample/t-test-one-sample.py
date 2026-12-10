import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
   #Steps: sample size, mean, std with ddof as 1 basically (n-1),conditions ( 1. std==0, mean = hypo mean return 0.0, 2. mean > hypo mean return infinity, else negative infinity ) standard error, t statistic
    x = np.array(x, dtype = float)
    n = len(x)
    mean = np.mean(x)
   
    std = np.std(x, ddof = 1)
    if std == 0:
        if mean == mu0:
            return 0.0
        elif mean > mu0:
            return float(np.inf)
        else:
            return float(-np.inf)
    standard_error = std / np.sqrt(n)
    t = (mean - mu0) / standard_error
    return float(t)
            
    
        
    
    