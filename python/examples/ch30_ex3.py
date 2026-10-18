def make_counter():
    count = 0
    def next_number():
        count = count + 1
        return count
    return next_number

machine = make_counter()
print(machine())
