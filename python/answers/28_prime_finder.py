# The primes from 1 to 50.
def is_prime(n):
    if n < 2:
        return False  # 0 and 1 are not prime
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # a divisor fits
        d = d + 1
    return True


count = 0
for n in range(1, 51):
    if is_prime(n):
        print(n, end=" ")
        count = count + 1
print()
print(count, "primes")
