# Un échiquier de 8 x 8, cases de 10 pixels.
import zm801

zm801.screen()
blanches = 0
for rangee in range(8):
    for colonne in range(8):
        if (rangee + colonne) % 2 == 0:
            x = 40 + colonne * 10
            y = 10 + rangee * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            blanches = blanches + 1
        # les cases noires sont déjà là
zm801.rect(39, 9, 82, 82, 6)  # le cadre
print("Cases blanches :", blanches)
