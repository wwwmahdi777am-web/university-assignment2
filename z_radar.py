import numpy as np
import matplotlib.pyplot as plt

degrees = np.arange(0, 360, 45)
t = np.radians(degrees)
z = np.sin(t) + 5 * np.cos(t)            # در این نمودار x = y = t

angles = np.append(t, t[0])              # برای بسته شدن شکل
values = np.append(z, z[0])

ax = plt.subplot(polar=True)
ax.plot(angles, values, marker="o", linewidth=2, color="#2a78d6")
ax.fill(angles, values, alpha=0.15, color="#2a78d6")
ax.set_xticks(t, [f"{d}°" for d in degrees])
ax.set_ylim(-7, 7)                       # مرکز دایره یعنی Z = -7
ax.set_rlabel_position(22.5)
ax.set_title("نمودار عنکبوتی Z (x = y)", pad=20)
plt.tight_layout()
plt.show()
