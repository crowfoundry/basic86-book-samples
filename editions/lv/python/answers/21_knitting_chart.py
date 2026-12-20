# Pijas 9 x 9 rombu shēma rāmī.
print("+" + "-" * 9 + "+")
for rinda in range(9):
    rindina = "|"
    for kolonna in range(9):
        # soļi no centra rūtiņas (4, 4)
        talu = (abs(rinda - 4)
                + abs(kolonna - 4))
        if talu == 4 or talu == 0:
            rindina = rindina + "#"
        else:
            rindina = rindina + "."
    print(rindina + "|")
print("+" + "-" * 9 + "+")
