import numpy as np 
import matplotlib.pyplot as plt

def cir_conv(x,h):
    N=len(x)
    res=[0]*N
    for n in range(N):
        for k in range(N):
            res[n]+=x[k]*h[(n-k)%N]
    return res

def lin_conv(x,h):
    N=len(x)+len(h)-1
    x_p=x+[0]*(N-len(x))
    h_p=h+[0]*(N-len(h))
    return cir_conv(x_p,h_p)

x=eval(input("Enter the input sequence x: "))
h=eval(input("Enter the filter h: "))
y=lin_conv(x,h)
print("Linear convolution is: ",y)

plt.figure(figsize=(10, 6)) 
 
plt.subplot(3, 1, 1) 
plt.stem(range(len(x)), x) 
plt.title("Input signal x[n]") 
 
plt.subplot(3, 1, 2) 
plt.stem(range(len(h)), h) 
plt.title("Input signal h[n]") 
 
plt.subplot(3, 1, 3) 
plt.stem(range(len(y)), y) 
plt.title("Linear convolution output y[n]") 
 
plt.tight_layout() 
plt.show() 