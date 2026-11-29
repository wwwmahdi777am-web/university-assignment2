import numpy as np
import matplotlib.pyplot as plt

x = np.pi / 2                            # x ثابت (۹۰ درجه)
degrees = np.array([0, 45, 90, 135, 180])
y = np.radians(degrees)                  # تبدیل درجه به رادیان
z = np.sin(x) + 5 * np.cos(y)

bars = plt.bar([f"{d}°" for d in degrees], z, color="#2a78d6")
plt.bar_label(bars, fmt="%.2f", padding=3)
plt.axhline(0, color="black", linewidth=1)
plt.ylim(-5.5, 7)
plt.title("مقدار Z به ازای y های مختلف (x = 90°)")
plt.xlabel("y")
plt.ylabel("Z")
plt.show()
