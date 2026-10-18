# The careful till: bad lines are reported,
# good prices are added up.
prices = []
for number in range(1, 7):
    line = input()
    try:
        price = int(line)
        if price < 0:
            raise ValueError(
                "a price cannot be negative")
    except ValueError as e:
        print(f"Line {number}: {repr(line)}",
              f"is not a price ({e})")
    else:
        prices.append(price)

print(f"{len(prices)} prices,",
      f"total {sum(prices)} c")
print(f"Dearest: {max(prices)} c")
