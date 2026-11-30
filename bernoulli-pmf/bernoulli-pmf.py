import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    x = np.array(x)
    p = float(p)
    pmf = np.where(x == 0, 1-p,p )
    mean_b = p
    variance_b = p*(1-p)
    result = {"pmf": pmf, 
             "mean": mean_b,
             "variance": variance_b}
    return result
    
