import numpy as np

def euclidean(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))

def clamp(value, low=0.0, high=1.0):
    return max(low, min(high, value))

def moving_average(values):
    if not values:
        return 0.0
    return sum(values) / len(values)