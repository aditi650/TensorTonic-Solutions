import numpy as np

def sample_var_std(x: list) -> dict:
    #steps : variance :calculate mean, subtract mean from each element, square them indivivally, add them , divide them by total number of elements -1
    #standard deviation: root of the variance 
    x = np.array(x)
    mean = float(np.mean(x))
    difference = x - mean
    square_diff = np.square(difference)
    sum_squared_value = float(np.sum(square_diff))
    simple_variance = float(sum_squared_value / (len(x) - 1))
    standard_deviation = float(np.sqrt(simple_variance))
    result = {"variance": simple_variance, "standard_deviation": standard_deviation}
    return result
    
    