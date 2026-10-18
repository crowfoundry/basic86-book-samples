def add(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag

print(add("apple"))
print(add("pear"))
