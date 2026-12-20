def again():
    count = 0
    while True:
        count += 1
        yield f"Again! ({count})"

lina = again()
for turn in range(3):
    print(next(lina))
