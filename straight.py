import numpy as np
import matplotlib.pyplot as plt


x = [1,2,3,4,5]
y = [2,4,6,8,10]
 

plt.plot(x,y)
plt.grid(True, linestyle=':', color='green', linewidth=0.7)


plt.title("Simple line")
plt.xlabel("X")
plt.ylabel("y")
plt.show()