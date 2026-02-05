ages = [18, 20, 22, 24, 26]
heights = [160, 165, 170, 175, 180]

assert len(ages) == len(heights)
x_y = zip(ages, heights)

for x, y in x_y:
    print(f'Age: {x} -> Height: {y}')

print('Average age:', sum(ages) / len(ages))
print('Average height:', sum(heights) / len(heights))

x_y = sorted(x_y, key=lambda val: val[0])
last_height = -1
positive_trend = True
for _, p in x_y:
    if p < last_height:
        positive_trend = False
        break
    last_height = p
if (positive_trend):
    print('Positive trend')
