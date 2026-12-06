import random

red = int(input(9))
blue = int(input(6))

n = int(input(100))

red_red = 0
blue_blue = 0
red_blue = 0

for i in range(n):

bag = ["red"] * red + ["blue"] * blue

a = random.choice(bag)
bag.remove(a)

b = random.choice(bag)

if a == "red" and b == "red":
red_red += 1

elif a == "blue" and b == "blue":
blue_blue += 1

else:
red_blue += 1

print("\nنتایج آزمایش:")
print("دو توپ قرمز:", red_red / n * 100, "%")
print("دو توپ آبی:", blue_blue / n * 100, "%")
print("یک قرمز و یک آبی:", red_blue / n * 100, "%")
