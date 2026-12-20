# Tēlu redaktors ar astoņām īstām rindām.
# [[0] * 8] * 8 būtu viena rinda ar
# astoņām birkām.
rezgis = [[0] * 8 for rinda in range(8)]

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

# nokopē katru rindu, ne tikai ārējo sarakstu
kopija = [rinda[:] for rinda in rezgis]
kopija[0][1] = 1  # krāso tikai kopiju
print("Kopijai ir savas rindas:",
      rezgis[0][1] == 0)
