def average(marks):
    return sum(marks) // len(marks)

assert average([4, 6]) == 5, "4 and 6"
assert average([9]) == 9, "just 9"
assert average([1, 2]) == 1.5, "1 and 2"
print("All checks passed.")
