from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = sorted(x)
    mean = sum(x) / len(x)
    
    if len(x) % 2 == 1:
        median = x[len(x) // 2]
    else:
        median = (x[(len(x)) // 2 - 1] + x[(len(x) // 2)]) / 2

    counts = {}

    for num in x:
        if num not in counts:
            counts[num] = 1
        else:
            counts[num] += 1
            
    mode = max(counts, key=counts.get)
        
    output = {"mean": mean, "median": median, "mode": mode}

    return output