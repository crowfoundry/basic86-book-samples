def igen():
    antal = 0
    while True:
        antal += 1
        yield f"Igen! ({antal})"

lina = igen()
for tur in range(3):
    print(next(lina))
