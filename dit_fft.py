import numpy as np
import matplotlib.pyplot as plt

def dit_fft(x):
    N=len(x)
    if N<=1:
        return x
    
    even = dit_fft(x[::2])
    odd = dit_fft(x[1::2])

    factor=np.exp(-2j*np.pi*np.arange(N//2)/N)
    T=factor*odd

    return np.concatenate([even+T,even-T])

x=eval(input("Enter the input sequence x: "))
result=dit_fft(x)
print("FFT using DIT: ",result)

plt.figure(figsize=(10,6))
plt.subplot(2,1,1)
plt.stem(np.abs(result))
plt.title("Magnitude Spectrum")
plt.grid(True)

plt.subplot(2,1,2)
plt.stem(np.angle(result))
plt.title("Phase Spectrum")
plt.grid(True)
plt.tight_layout()
plt.show()