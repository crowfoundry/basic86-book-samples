# Ett schackbräde på 8 x 8 rutor om 10 pixlar.
import zm801

zm801.screen()
vit = 0
for rad in range(8):
    for kolumn in range(8):
        if (rad + kolumn) % 2 == 0:
            x = 40 + kolumn * 10
            y = 10 + rad * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            vit = vit + 1
        # de svarta rutorna finns redan där
zm801.rect(39, 9, 82, 82, 6)  # ramen
print("Vita rutor:", vit)
