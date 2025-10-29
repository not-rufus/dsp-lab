import numpy as np
import matplotlib.pyplot as plt

def linear_convolution(x,h):
    N=len(x)
    M=len(h)
    result=[0]*(N+M-1)
    for n in range(N):
        for m in range(M):
            result[n+m]+=x[n]*h[m]
    return result

def overlap_add(x,h,L):
    M=len(h)
    y=[0]*(len(x)+M-1)
    for i in range(0,len(x),L):
        block=x[i:i+L]
        conv_block=linear_convolution(block,h)
        for j in range(len(conv_block)):
            y[i+j]+=conv_block[j]
    return y

x=eval(input("Enter the input sequence x: "))
h=eval(input("Enter the filter h: "))
L=int(input("Enter the block size L: "))
y=overlap_add(x,h,L)
print("Output sequence y using Overlap-Add method is: ",y)