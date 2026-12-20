# UPPGIFT: Rita en kurva
# POÄNG: 15
# BOK: 19
# MÅL: Rita vita axlar längs y = 90 och x = 80, sedan kurvan y = 90 - (x -
# 80) ** 2 // 80 i grönt och linjen y = 90 - x // 2 i orange, en pixel
# per x. Skriv ut var de möts på skärmen.
# FÖRVÄNTAT:
# De möts vid (40, 70)
# SLUT
# En kurva och en rak linje
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    kurva = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, kurva, 2)
    # TODO: den raka linjen i orange, och kom
    # ihåg var de två möts.
print("De möts vid (?, ?)")
