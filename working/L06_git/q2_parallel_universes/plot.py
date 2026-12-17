import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)

fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_title("Sine function")

ax.set_xlabel("x")
ax.set_ylabel("y")

fig.savefig("plot.png")