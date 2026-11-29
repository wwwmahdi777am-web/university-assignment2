import matplotlib.pyplot as plt
import numpy as np
plt.rcParams["font.family"] = "DejaVu Sans"

labels = ['دوربین', 'باتری', 'سرعت', 'نمایشگر', 'ارزش خرید']
data = {
    "گوشی A": [9, 7, 8, 9, 6],
    "گوشی B": [7, 9, 7, 7, 9],
}   # امتیاز از ۰ تا ۱۰
colors = ["#2a78d6", "#eb6834"]

angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
angles += angles[:1]               # برای بسته شدن شکل

fig, ax = plt.subplots(figsize=(7, 6), subplot_kw={"polar": True})
for (name, values), color in zip(data.items(), colors):
    values = values + values[:1]
    ax.plot(angles, values, label=name, color=color, linewidth=2)
    ax.fill(angles, values, color=color, alpha=0.15)

ax.set_xticks(angles[:-1], labels)
ax.set_ylim(0, 10)
ax.set_rlabel_position(180 / len(labels))   # جای عددها
ax.tick_params(axis="x", pad=18)
ax.set_title("مقایسه دو گوشی", pad=25)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2)
plt.tight_layout()
plt.show()
