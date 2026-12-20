import zm801

smudge = ["..###...",
          ".##..##.",
          ".....##.",
          "..####..",
          ".....##.",
          ".##..##.",
          "..####..",
          "........"]

def differences(a, b):
    count = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                count += 1
    return count

for digit in range(10):
    clean = zm801.image("digit" + str(digit))
    d = differences(smudge, clean)
    print(f"{digit}:{d}", end=" ")
