# Ein Schachbrett aus 8 x 8 Feldern zu je
# 10 Pixeln.
import zm801

zm801.screen()
weiss = 0
for reihe in range(8):
    for spalte in range(8):
        if (reihe + spalte) % 2 == 0:
            x = 40 + spalte * 10
            y = 10 + reihe * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            weiss = weiss + 1
        # schwarze Felder sind schon da
zm801.rect(39, 9, 82, 82, 6)  # der Rahmen
print("Weiße Felder:", weiss)
