def make_counter():
    count = 0
    def next_number():
        nonlocal count
        count += 1
        return count
    return next_number

painting = make_counter()
game = make_counter()
print(painting(), painting())
print(game(), painting())
