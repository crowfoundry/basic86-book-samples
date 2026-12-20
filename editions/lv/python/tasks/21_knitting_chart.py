# UZDEVUMS: Adīšanas shēma
# PUNKTI: 15
# GRĀMATA: 17
# MĒRĶIS: Izvadi Pijas 9 reiz 9 rombu shēmu rāmī. Rūtiņa ir `#`, ja tās attālums
# no centra (rindas un kolonnas attālumu summa) ir tieši 4 vai ja tā ir
# pats centrs; citādi tā ir punkts.
# SAGAIDĀMS:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# BEIGAS
# Pijas rombu shēma
print("+" + "-" * 9 + "+")
for rinda in range(9):
    rindina = "|"
    for kolonna in range(9):
        # TODO: šai rūtiņai # vai .
        rindina = rindina + "."
    print(rindina + "|")
print("+" + "-" * 9 + "+")
