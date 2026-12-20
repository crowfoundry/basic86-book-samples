# Swapping seats, the Python way.
left = "Pia"
right = "Edgar"
print("Before:", left, "|", right)
# both right-hand values are read first,
# then both tags move at once
left, right = right, left
print("After:", left, "|", right)

first = "Lina"
second = "Benny"
third = "Option"
print("Seats:", first + ",", second + ",",
      third)
# the same idea with three names
first, second, third = second, third, first
print("Rotated:", first + ",", second + ",",
      third)
