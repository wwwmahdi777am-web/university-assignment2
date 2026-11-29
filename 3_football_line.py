import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

plt.figure(figsize=(8, 5))

x1 = [1, 5, 10, 15, 20, 25, 30]
y1 = [1, 3, 7, 10, 13, 16, 19]
plt.plot(x1, y1, marker="o", linewidth=2, color="#2a78d6", label="بازیکن A")

x2 = [1, 5, 10, 15, 20, 25, 30]
y2 = [0, 2, 3, 5, 7, 8, 11]
plt.plot(x2, y2, marker="o", linewidth=2, color="#eb6834", label="بازیکن B")

plt.title("مجموع گل‌ها در طول فصل")
plt.xlabel("هفته")
plt.ylabel("مجموع گل")
plt.grid(alpha=0.3)
plt.gca().yaxis.get_major_locator().set_params(integer=True)
plt.legend()
plt.tight_layout()
plt.show()
