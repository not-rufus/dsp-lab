import numpy as np 
import matplotlib.pyplot as plt

x=eval(input("Enter the sequence (in list format): "))
N=len(x)
X=[0]*N
for k in range(N):
    for n in range(N):
        angle= 2j*np.pi*k*n/N
        X[k]+=(x[n]*np.exp(angle))/N

print("IDFT o/p")
for k in range(N):
    print(f"X[{k}] = {X[k]}")

plt.subplot(2,1,1)
plt.stem(np.arange(N), list(abs(X[k]) for k in range(N)))
plt.title("Magnitude Spectrum")
plt.grid(True)

plt.subplot(2,1,2)
X_np = np.array(X)
plt.stem(np.arange(N), np.angle(X_np))
plt.title("Phase Spectrum")
plt.grid(True)
plt.tight_layout()
plt.show()