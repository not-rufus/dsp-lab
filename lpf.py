import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sp

def hanning(n, N):
    x=0.5-0.5*np.cos(2*np.pi*n/(N-1))
    return x

def hamming(n,N):
    x=0.54-0.46*np.cos(2*np.pi*n/(N-1))
    return x

def mfreq(b):
    w,h=sp.freqz(b,1)
    db=20*np.log10(abs(h))
    plt.subplot(2,1,1)
    plt.plot(w,db)
    plt.grid()

    plt.subplot(2,1,2)
    hphase=np.unwrap(np.arctan2(np.imag(h),np.real(h)))
    plt.plot(w,hphase)
    plt.grid()
    plt.show()

def lpf(N,wc,win):
    a=(N-1)/2
    h = [wc/np.pi if i == a else np.sin(wc * (i - a)) / (np.pi * (i - a)) for i in np.arange(0, N)]
    windows=[hanning,hamming]
    h= h*windows[win-1](np.arange(0,N),N)
    mfreq(h)

N = int(input('enter N: ')) 
wc = float(input('enter wc: ')) 
win =int(input('choose window 1.hanning 2.hamming: ')) 
lpf(N, wc, win) 