import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")
plt.rcParams['figure.figsize'] = (6, 4)

# FIX: linspace (not linespace)
x = np.linspace(0, 10, 100)

y = np.sin(x)

plt.plot(x, y)
plt.title("Line Plot - Sine Wave")
plt.xlabel("X values")
plt.ylabel("sin(x)")
plt.grid(True,linestyle='--',color='green',linewidth=0.7)

plt.show()
