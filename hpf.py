import numpy as np 
import matplotlib.pyplot as plt 
import scipy.signal as sp 
def hanning(n, N): 
    x = (1 - np.cos(2 * np.pi * n / (N - 1))) / 2 
    return x 
def hamming(n, N): 
    x = 0.54 - 0.46 * np.cos(2 * np.pi * n / (N - 1)) 
    return x 
def mfreq(b): 
    w, h = sp.freqz(b, 1) 
    db = 20 * np.log10(abs(h)) 
    plt.subplot(2, 1, 1) 
    plt.plot(w, db) 
    plt.subplot(2, 1, 2) 
    hphase = np.unwrap(np.arctan2(np.imag(h), np.real(h))) 
    plt.plot(w, hphase) 
    plt.show() 
def hpf(N,wc,win): 
    a = (N - 1) / 2 
    h = [wc / np.pi if i == a else (np.sin((i - a) * np.pi) - np.sin((i - a) * wc)) / ((i - a) * np.pi) 
         for i in np.arange(0, N)] 
    windows = [hanning, hamming] 
    h = h * windows[win - 1](np.arange(0, N), N) 
    mfreq(h) 
N = int(input('enter N: ')) 
wc = float(input('enter wc: ')) 
win = int(input('choose window 1.hanning 2.hamming: ')) 
hpf(N,wc,win)