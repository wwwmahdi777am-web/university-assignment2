import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

plt.figure(figsize=(8, 5))

x1 = [8, 10, 12, 14, 16, 18, 20, 22]
y1 = [100, 88, 74, 63, 49, 35, 22, 10]
plt.plot(x1, y1, marker="o", linewidth=2, color="#2a78d6", label="گوشی A")

x2 = [8, 10, 12, 14, 16, 18, 20, 22]
y2 = [100, 93, 84, 76, 66, 55, 45, 34]
plt.plot(x2, y2, marker="o", linewidth=2, color="#eb6834", label="گوشی B")

plt.title("درصد باتری در طول روز")
plt.xlabel("ساعت روز")
plt.ylabel("باتری (درصد)")
plt.grid(alpha=0.3)
plt.gca().yaxis.get_major_locator().set_params(integer=True)
plt.legend()
plt.tight_layout()
plt.show()
