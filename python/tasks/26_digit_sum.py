# TASK: Digit sum
# POINTS: 10
# BOOK: 21
# GOAL: Write digit_sum(n) that returns the sum of n's digits using % and //
# (not text). Print it for 1986, 2026 and 99999.
# EXPECT:
# 1986: 24
# 2026: 10
# 99999: 45
# END
# The sum of a number's digits
def digit_sum(n):
    total = 0
    # TODO: add up every digit, not only the last.
    total = total + n % 10
    return total


print("1986:", digit_sum(1986))
print("2026:", digit_sum(2026))
print("99999:", digit_sum(99999))
