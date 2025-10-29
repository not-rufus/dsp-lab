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

def overlap_save(x,h,L):
    M=len(h)
    y=[]
    x_padded=[0]*(M-1)+x
    y=[]
    for i in range(0,len(x_padded),L):
        block=x_padded[i:i+L+M-1]
        conv_block=linear_convolution(block,h)
        valid_part=conv_block[M-1:M-1+L]
        y.extend(valid_part)
    return y

x=eval(input("Enter the input sequence x: "))
h=eval(input("Enter the impulse response h: "))
L=int(input("Enter the block size L: "))
y=overlap_save(x,h,L)
print("Output sequence y using Overlap-Save method is: ",y)