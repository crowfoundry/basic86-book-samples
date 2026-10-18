# TASK: Prime finder
# POINTS: 15
# BOOK: 21
# GOAL: Write is_prime(n) that tries divisors from 2 while d * d <= n, and
# print the primes from 1 to 50 on one line, then how many.
# EXPECT:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 
# 15 primes
# END
# The primes from 1 to 50
def is_prime(n):
    # TODO: try the divisors from 2 while d * d <= n.
    return n % 2 == 1


count = 0
for n in range(1, 51):
    if is_prime(n):
        print(n, end=" ")
        count = count + 1
print()
print(count, "primes")
