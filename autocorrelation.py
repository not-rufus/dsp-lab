import numpy as np
import matplotlib.pyplot as plt
x = eval(input("Enter the input sequence: "))
N=len(x)
Rxx=[]
for k in range(-N+1,N):
    sum=0
    for n in range(N):
        if 0<=n+k<N:
            sum+= x[n]*x[n+k]
    Rxx.append(sum)

print("Autocorrelation result is: ", Rxx)
k= range(-N+1,N)
plt.stem(k,Rxx)
plt.title("Autocorrelation")
plt.xlabel("k")
plt.ylabel("Rxx")
plt.show()