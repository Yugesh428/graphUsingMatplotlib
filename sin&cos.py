import numpy as np
import matplotlib.pyplot as plt

# 1. Create x values
x = np.linspace(0, 2*np.pi, 100)

# 2. Calculate sine and cosine
y1 = np.sin(x)
y2 = np.cos(x)

# 3. Plot both
plt.plot(x, y1, color='red', label='sin(x)')
plt.plot(x, y2, color='blue', label='cos(x)')

# 4. Grid, title, legend
plt.grid(True, linestyle=':', color='gray')
plt.title("Sine and Cosine Waves")
plt.legend()

# 5. Show plot
plt.show()
