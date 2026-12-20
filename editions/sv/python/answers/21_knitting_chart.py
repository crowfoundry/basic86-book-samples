# Pias rombdiagram på 9 x 9 i en ram.
print("+" + "-" * 9 + "+")
for rad in range(9):
    textrad = "|"
    for kolumn in range(9):
        # steg från mittrutan (4, 4)
        bort = abs(rad - 4) + abs(kolumn - 4)
        if bort == 4 or bort == 0:
            textrad = textrad + "#"
        else:
            textrad = textrad + "."
    print(textrad + "|")
print("+" + "-" * 9 + "+")
