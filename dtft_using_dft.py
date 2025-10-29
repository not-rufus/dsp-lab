import numpy as np
import matplotlib.pyplot as plt

x=eval(input("Enter the sequence: "))
N=int(input("Enter N(DFT size)"))

x_p = x + [0]*(N-len(x))

def dft(signal):
    N=len(signal)
    X=np.zeros(N,dtype='complex')
    for k in range(N):
        total=0
        for n in range(N):
            total+=signal[n]*np.exp(-2j*np.pi*k*n/N)
        X[k]=total
    return X
X_dft=dft(x_p)
print("DFT output")
print(np.around(X_dft,3))

w = np.linspace(0, 2 * np.pi, N)  
plt.figure(figsize=(10, 6)) 
 
plt.subplot(2, 1, 1) 
plt.stem(w, np.abs(X_dft)) 
plt.title("DFT Magnitude") 
plt.xlabel("K") 
plt.ylabel("|X[k]|") 
 
plt.subplot(2, 1, 2) 
plt.stem(w, np.angle(X_dft)) 
plt.title("DFT Phase") 
plt.xlabel("K") 
plt.ylabel("∠X[k]") 
 
plt.tight_layout() 
plt.show() 
