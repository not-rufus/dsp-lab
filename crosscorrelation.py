import numpy as np
import matplotlib.pyplot as plt
x = eval(input("Enter the first input sequence: "))
y=eval(input("Enter the second input sequence: "))
N=len(x)
Rxy=[]
for k in range(-N+1,N):
    sum=0
    for n in range(N):
        if 0<=n+k<N:
            sum+= x[n]*y[n+k]
    Rxy.append(sum)

print("Autocorrelation result is: ", Rxy)
k= range(-N+1,N)
plt.stem(k,Rxy)
plt.title("Autocorrelation")
plt.xlabel("k")
plt.ylabel("Rxy")
plt.show()