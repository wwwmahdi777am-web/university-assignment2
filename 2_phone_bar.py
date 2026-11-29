import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

labels = ['مکالمه', 'ویدیو', 'وب‌گردی', 'بازی']
values = [30, 18, 14, 7]

plt.figure(figsize=(7, 5))
bars = plt.bar(labels, values, color="#2a78d6", width=0.6)
plt.bar_label(bars, padding=3)     # عدد بالای هر ستون
plt.title("مدت دوام باتری گوشی A")
plt.ylabel("ساعت")
plt.ylim(0, max(values) * 1.15)
plt.gca().yaxis.get_major_locator().set_params(integer=True)
plt.tight_layout()
plt.show()
