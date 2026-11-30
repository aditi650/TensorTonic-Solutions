from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    x = np.array(x)
    mean = np.mean(x)
    median = np.median(x)
    mode = Counter(sorted(x)).most_common(1)[0][0]
  
    mean_median_mode = {"mean": float(mean),
                       "median": float(median),
                       "mode": float(mode)}
    return mean_median_mode
  
    