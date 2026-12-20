# Šaha galdiņš 8 x 8 no 10 pikseļu rūtiņām.
import zm801

zm801.screen()
baltas = 0
for rinda in range(8):
    for kolonna in range(8):
        if (rinda + kolonna) % 2 == 0:
            x = 40 + kolonna * 10
            y = 10 + rinda * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            baltas = baltas + 1
        # melnās rūtiņas jau ir
zm801.rect(39, 9, 82, 82, 6)  # rāmis
print("Baltās rūtiņas:", baltas)
