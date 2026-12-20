# Una curva y una recta, y dónde se cruzan.
# Los píxeles son números enteros, así que
# las cuentas usan //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # eje x
zm801.line(80, 0, 80, 99, 15)   # eje y

cruce_x = 0
cruce_y = 0
for x in range(160):
    curva = 90 - (x - 80) ** 2 // 80
    recta = 90 - x // 2
    zm801.plot(x, curva, 2)
    zm801.plot(x, recta, 6)
    if curva == recta:
        cruce_x = x
        cruce_y = curva
print(f"Se cruzan en ({cruce_x}, {cruce_y})")
