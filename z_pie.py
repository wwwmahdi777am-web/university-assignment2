import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 200, endpoint=False)
y = np.linspace(0, 2 * np.pi, 200, endpoint=False)
X, Y = np.meshgrid(x, y)                 # همه ترکیب‌های x و y
Z = np.sin(X) + 5 * np.cos(Y)

values = [np.sum(Z < -2), np.sum((Z >= -2) & (Z <= 2)), np.sum(Z > 2)]
labels = ["Z < -2", "-2 ≤ Z ≤ 2", "Z > 2"]

plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90,
        colors=["#2a78d6", "#1baf7a", "#eda100"])
plt.title("سهم هر بازه از مقدارهای Z")
plt.show()
