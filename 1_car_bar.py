import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

labels = ['سرعت', 'هندلینگ', 'شتاب', 'ترمز']
values = [7, 8, 6, 9]

plt.figure(figsize=(7, 5))
bars = plt.bar(labels, values, color="#2a78d6", width=0.6)
plt.bar_label(bars, padding=3)     # عدد بالای هر ستون
plt.title("امتیاز عملکرد خودرو A")
plt.ylabel("امتیاز از ۱۰")
plt.ylim(0, max(values) * 1.15)
plt.gca().yaxis.get_major_locator().set_params(integer=True)
plt.tight_layout()
plt.show()
