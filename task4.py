sizes = [500, 800, 1000, 1200]
prices = [50, 80, 100, 130]

assert len(sizes) == len(prices)
mapped_prices = sorted(zip(sizes, prices), key=lambda a: a[0])
for s, p in mapped_prices:
    print(f'Size: {s} -> Price: {p}')

last_price = -1
positive_trend = True
for _, p in mapped_prices:
    if p < last_price:
        positive_trend = False
        break
    last_price = p
if (positive_trend):
    print('Positive trend')
