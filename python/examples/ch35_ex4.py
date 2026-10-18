def guess(low, high, secret, tries=1):
    middle = (low + high) // 2
    print(f"Try {tries}: {middle}?", end=" ")
    if middle == secret:
        print("Yes!")
        return tries
    if middle < secret:
        print("Higher.")
        return guess(middle + 1, high,
                     secret, tries + 1)
    print("Lower.")
    return guess(low, middle - 1,
                 secret, tries + 1)

print("Found in", guess(1, 100, 37), "tries")
