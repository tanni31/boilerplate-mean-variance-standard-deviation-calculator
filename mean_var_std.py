import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    m = np.array(list).reshape(3, 3)
    names = ['mean', 'variance', 'standard deviation', 'max', 'min', 'sum']
    funcs = [np.mean, np.var, np.std, np.max, np.min, np.sum]
    result = {}
    for n, f in zip(names, funcs):
        result[n] = [f(m, 0).tolist(), f(m, 1).tolist(), f(m).tolist()]
    return result

