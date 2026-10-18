# The sum of a number's digits, with
# % and // instead of text.
def digit_sum(n):
    total = 0
    while n > 0:
        total = total + n % 10  # last digit
        n = n // 10             # drop it
    return total


print("1986:", digit_sum(1986))
print("2026:", digit_sum(2026))
print("99999:", digit_sum(99999))
