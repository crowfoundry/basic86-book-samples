# Une courbe et une droite, et où elles se
# croisent. Les pixels sont entiers, alors
# les calculs utilisent //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # axe des x
zm801.line(80, 0, 80, 99, 15)   # axe des y

croise_x = 0
croise_y = 0
for x in range(160):
    courbe = 90 - (x - 80) ** 2 // 80
    droite = 90 - x // 2
    zm801.plot(x, courbe, 2)
    zm801.plot(x, droite, 6)
    if courbe == droite:
        croise_x = x
        croise_y = courbe
print(f"Elles se croisent en ({croise_x},",
      f"{croise_y})")
