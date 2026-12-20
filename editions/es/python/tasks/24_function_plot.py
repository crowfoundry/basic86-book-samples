# RETO: Dibujar una curva
# PUNTOS: 15
# LIBRO: 19
# OBJETIVO: Dibuja ejes blancos a lo largo de y = 90 y x = 80, y luego la curva y
# = 90 - (x - 80) ** 2 // 80 en verde y la recta y = 90 - x // 2 en
# naranja, un píxel por cada x. Imprime dónde se cruzan en la pantalla.
# ESPERADO:
# Se cruzan en (40, 70)
# FIN
# Una curva y una recta
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    curva = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, curva, 2)
    # POR HACER: la recta en naranja, y
    # recuerda dónde se cruzan las dos.
print("Se cruzan en (?, ?)")
