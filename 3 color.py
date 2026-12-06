import math

red = int(input(3))
blue = int(input(3))
yellow = int(input(3))

total = red + blue + yellow

if total < 3:
print("Not enough balls!")

else:
all_modes = math.comb(total, 3)

print("\nAll possible combinations:")

for r in range(4):
for b in range(4 - r):

y = 3 - r - b

if r <= red and b <= blue and y <= yellow:

ways = (math.comb(red, r) *
math.comb(blue, b) *
math.comb(yellow, y))

percent = ways / all_modes * 100

print(r, "Red -", b, "Blue -",
y, "Yellow:", round(percent, 2), "%")
