import numpy as np
import matplotlib.pyplot as plt

x = eval(input("Enter the sequence x: "))
h = eval(input("Enter the sequence h: "))
M = len(x)
N = len(h)
L = M + N - 1

toeplitz=[]
for i in range(L):
    row=[]
    for j in range(M):
        if 0<= i-j <N:
            row.append(h[i-j])
        else:
            row.append(0)
    toeplitz.append(row)

y=[]
for row in toeplitz:
    y_val= sum(x[i]*row[i] for i in range(M))
    y.append(y_val)
print("The linear convolution result is:", y)
plt.stem(np.arange(L), y)
plt.title('Linear Convolution Result')
plt.xlabel('n')
plt.ylabel('y[n]')
plt.show()
