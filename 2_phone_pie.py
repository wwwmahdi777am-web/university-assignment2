import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

labels = ['صفحه نمایش', 'اینترنت', 'بازی', 'سایر']
values = [45, 25, 20, 10]   # درصد
colors = ["#2a78d6", "#1baf7a", "#eda100", "#4a3aa7"]

plt.figure(figsize=(7, 5))
plt.pie(values, labels=labels, colors=colors, autopct="%1.0f%%",
        startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 2})
plt.title("مصرف باتری گوشی در یک روز")
plt.tight_layout()
plt.show()
