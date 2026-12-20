# Pia's 9 x 9 diamond chart in a frame.
print("+" + "-" * 9 + "+")
for row in range(9):
    line = "|"
    for col in range(9):
        # steps from the centre square (4, 4)
        far = abs(row - 4) + abs(col - 4)
        if far == 4 or far == 0:
            line = line + "#"
        else:
            line = line + "."
    print(line + "|")
print("+" + "-" * 9 + "+")
