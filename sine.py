import numpy as np
import matplotlib.pyplot as plt

t=np.linspace(0, 2*np.pi, 500)
n=np.arange(0,2*np.pi,0.3)

plt.subplot(2,1,1)
plt.plot(t, np.sin(t))
plt.title("Continous Sine Wave")
plt.subplot(2,1,2)
plt.stem(n,np.sin(n))
plt.title("Discrete Sine Wave")
plt.tight_layout()
plt.show()
