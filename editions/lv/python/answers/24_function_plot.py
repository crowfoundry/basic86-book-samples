# Līkne un taisne, un kur tās satiekas.
# Pikseļi ir veseli skaitļi, tāpēc rēķinām
# ar //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # x ass
zm801.line(80, 0, 80, 99, 15)   # y ass

tiekas_x = 0
tiekas_y = 0
for x in range(160):
    likne = 90 - (x - 80) ** 2 // 80
    taisne = 90 - x // 2
    zm801.plot(x, likne, 2)
    zm801.plot(x, taisne, 6)
    if likne == taisne:
        tiekas_x = x
        tiekas_y = likne
print("Tās satiekas punktā",
      f"({tiekas_x}, {tiekas_y})")
