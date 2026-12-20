# UZDEVUMS: Tēlu redaktora kļūda
# PUNKTI: 15
# GRĀMATA: 29
# MĒRĶIS: Edgara redaktors ar `[[0] * 8] * 8` uztaisa tukšu 8 reiz 8 režģi un
# nokrāso diagonāli, bet piepildās visa bilde. Uztaisi režģi ar
# atsevišķām rindām, nokrāso diagonāli, izvadi to ar `#` un `.`,
# saskaiti nokrāsotos pikseļus un parādi kopijas pārbaudi.
# SAGAIDĀMS:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Nokrāsoti: 8
# Kopijai ir savas rindas: True
# BEIGAS
# Edgara tēlu redaktors
rezgis = [[0] * 8] * 8

for i in range(8):
    rezgis[i][i] = 1  # nokrāso diagonāli

nokrasoti = 0
for rinda in rezgis:
    rindina = ""
    for pikselis in rinda:
        if pikselis == 1:
            rindina += "#"
            nokrasoti += 1
        else:
            rindina += "."
    print(rindina)
print("Nokrāsoti:", nokrasoti)
# TODO: nokopē režģi rindu pa rindai, nokrāso
# kopiju 0. rindā, 1. kolonnā un izvadi kopijas
# pārbaudi.
