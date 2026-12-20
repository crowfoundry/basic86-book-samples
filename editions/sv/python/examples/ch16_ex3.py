sjuor = 0
for n in range(1, 101):
    if n % 7 == 0:
        sjuor += 1
print("Multiplar av 7:", sjuor)
for sten in range(6, 0, -1):
    if sten == 4:
        continue
    print(sten, end=" ")
print("Hemma!")
