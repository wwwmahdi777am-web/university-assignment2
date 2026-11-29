import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 200)

for degree, color in [(0, "#2a78d6"), (90, "#eb6834"), (180, "#1baf7a")]:
    y = np.radians(degree)
    z = np.sin(x) + 5 * np.cos(y)
    plt.plot(x, z, color=color, linewidth=2, label=f"y = {degree}°")

plt.title("Z = sin(x) + 5 cos(y)")
plt.xlabel("x (رادیان)")
plt.ylabel("Z")
plt.grid(alpha=0.3)
plt.ylim(-6.5, 8)
plt.legend(loc="upper center", ncol=3)
plt.show()
