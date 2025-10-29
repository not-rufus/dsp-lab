import numpy as np
import matplotlib.pyplot as plt

x=eval(input("Enter the sequence x: "))
h=eval(input("Enter the sequence h: "))

N=len(x)+len(h)-1
y=np.zeros(N)

for n in range(N):
    for k in range(len(h)):
        if 0 <= n-k < len(x):
            y[n] += x[n-k] * h[k]

print("The linear convolution result is:", y)
plt.stem(np.arange(N), y)
plt.title('Linear Convolution Result')
plt.xlabel('n')
plt.ylabel('y[n]')
plt.show()