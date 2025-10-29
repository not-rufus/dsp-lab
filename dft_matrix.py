import numpy as np

x = eval(input("Enter the input sequence: "))

def DFT_matrix(x):
    N = len(x)
    n = np.arange(N)
    k = n.reshape((N, 1))
    W = np.exp(-2j * np.pi * k * n / N)   
    X = W @ x                            
    return X

X = DFT_matrix(np.array(x))
print("DFT output:")
print(np.around(X, 3))
