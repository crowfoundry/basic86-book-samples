sevens = 0
for n in range(1, 101):
    if n % 7 == 0:
        sevens += 1
print("Multiples of 7:", sevens)
for stone in range(6, 0, -1):
    if stone == 4:
        continue
    print(stone, end=" ")
print("Home!")
