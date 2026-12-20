# Una curva e una retta, e dove si incontrano.
# I pixel sono numeri interi, quindi i conti
# usano //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # asse x
zm801.line(80, 0, 80, 99, 15)   # asse y

ix = 0  # dove si incontrano
iy = 0
for x in range(160):
    curva = 90 - (x - 80) ** 2 // 80
    retta = 90 - x // 2
    zm801.plot(x, curva, 2)
    zm801.plot(x, retta, 6)
    if curva == retta:
        ix = x
        iy = curva
print(f"Si incontrano in ({ix}, {iy})")
