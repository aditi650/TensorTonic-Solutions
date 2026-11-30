import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    #Three things here 1. Calculate binomial coeff , 2.Calculate prob of success, 3. Calculate prob of failure. Combine them for pmf. Then for cdf at most k calculations nd then sum it 
    binomial_coeff = math.comb(n,k)
    prob_success = p**k
    prob_failure = (1-p)**(n-k)
    pmf =float(binomial_coeff * prob_success * prob_failure)
    cdf = 0.0
    for i in range(k+1):
        cdf += math.comb(n,i) *  p**i * (1-p)**(n-i)
    return {"pmf": pmf,
           "cdf": cdf}
    
        