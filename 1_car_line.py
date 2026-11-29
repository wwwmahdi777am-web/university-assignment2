import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

plt.figure(figsize=(8, 5))

x1 = [0, 2, 4, 6, 8, 10, 11, 12, 13]
y1 = [0, 28, 52, 71, 87, 100, 67, 33, 0]
plt.plot(x1, y1, marker="o", linewidth=2, color="#2a78d6", label="خودرو A")

x2 = [0, 2, 4, 6, 8, 9, 10, 11, 11.4]
y2 = [0, 36, 65, 85, 100, 71, 41, 12, 0]
plt.plot(x2, y2, marker="o", linewidth=2, color="#eb6834", label="خودرو B")

plt.title("شتاب‌گیری تا ۱۰۰ و ترمز تا توقف")
plt.xlabel("زمان (ثانیه)")
plt.ylabel("سرعت (کیلومتر بر ساعت)")
plt.grid(alpha=0.3)
plt.gca().yaxis.get_major_locator().set_params(integer=True)
plt.legend()
plt.tight_layout()
plt.show()
