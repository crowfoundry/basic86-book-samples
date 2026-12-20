# AUFGABE: Eine Kurve zeichnen
# PUNKTE: 15
# BUCH: 19
# ZIEL: Zeichne weiße Achsen bei y = 90 und x = 80, dann die Kurve y = 90 - (x
# - 80) ** 2 // 80 in Grün und die Gerade y = 90 - x // 2 in Orange, ein
# Pixel pro x. Gib aus, wo sie sich auf dem Bildschirm treffen.
# ERWARTET:
# Sie treffen sich bei (40, 70)
# ENDE
# Eine Kurve und eine Gerade
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    kurve = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, kurve, 2)
    # TODO: die Gerade in Orange, und merk dir,
    # wo sich die beiden treffen.
print("Sie treffen sich bei (?, ?)")
