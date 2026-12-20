# A star triangle with a loop inside a loop.
for row in range(1, 6):
    # the inner loop prints row stars
    for star in range(row):
        print("*", end="")
    print()  # finish the row
