# UPPGIFT: Schackbrädet
# POÄNG: 10
# BOK: 19
# MÅL: Rita ett schackbräde på 8 gånger 8 rutor om 10 pixlar som börjar vid
# (40, 10), vitt där (rad + kolumn) % 2 == 0 och svart annars, med en
# orange ram runt. Skriv ut hur många vita rutor du ritade.
# FÖRVÄNTAT:
# Vita rutor: 32
# SLUT
# Ett schackbräde
import zm801

zm801.screen()
vit = 0
for rad in range(8):
    # TODO: en loop för kolumnerna, och en vit
    # ruta där (rad + kolumn) % 2 == 0.
    zm801.rect(40, 10 + rad * 10, 10, 10, 15, fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("Vita rutor:", vit)
