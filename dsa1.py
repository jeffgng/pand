import numpy as np

def initialisation(m,n):
    A = np.random.randn(m,n)
    A=np.concatenate((A, np.ones((A.shape[0],1))), axis=1)
    return A