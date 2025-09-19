import numpy as np
import random

def sin(x):
    noisy_calc = np.sin(x) + random.uniform(-0.1, 0.1)
    return float(noisy_calc)