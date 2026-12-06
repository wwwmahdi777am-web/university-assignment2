import random
import math
import matplotlib.pyplot as plt

num_points = 20

points = []
for _ in range(num_points):
    x = random.uniform(0, 100)
    y = random.uniform(0, 100)
    points.append((x, y))

center_x = sum(p[0] for p in points) / len(points)
center_y = sum(p[1] for p in points) / len(points)

def angle_of(point):
    return math.atan2(point[1] - center_y, point[0] - center_x)

sorted_points = sorted(points, key=angle_of)

plt.figure(figsize=(8, 8))

xs = [p[0] for p in sorted_points] + [sorted_points[0][0]]
ys = [p[1] for p in sorted_points] + [sorted_points[0][1]]
plt.plot(xs, ys, '-o', color='steelblue', markersize=6)

for i, (x, y) in enumerate(sorted_points):
    plt.text(x + 1, y + 1, str(i), fontsize=8, color='darkred')


plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True, linestyle='--', alpha=0.4)
plt.axis('equal')
plt.show()