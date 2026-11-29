import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

labels = ['شتاب‌گیری', 'ترمز', 'پیچ‌ها (هندلینگ)', 'سرعت بالا']
values = [38, 17, 30, 15]   # درصد
colors = ["#2a78d6", "#1baf7a", "#eda100", "#4a3aa7"]

plt.figure(figsize=(7, 5))
plt.pie(values, labels=labels, colors=colors, autopct="%1.0f%%",
        startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 2})
plt.title("سهم هر بخش از زمان یک دور پیست (خودرو A)")
plt.tight_layout()
plt.show()
