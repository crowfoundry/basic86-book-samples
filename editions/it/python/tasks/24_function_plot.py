# MISSIONE: Disegna una curva
# PUNTI: 15
# LIBRO: 19
# OBIETTIVO: Disegna gli assi bianchi lungo y = 90 e x = 80, poi la curva y = 90 -
# (x - 80) ** 2 // 80 in verde e la retta y = 90 - x // 2 in arancione,
# un pixel per ogni x. Stampa dove si incontrano sullo schermo.
# ATTESO:
# Si incontrano in (40, 70)
# FINE
# Una curva e una retta
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    curva = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, curva, 2)
    # TODO: la retta in arancione, e ricordati
    # dove si incontrano.
print("Si incontrano in (?, ?)")
