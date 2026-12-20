import zm801

tres = zm801.image("digit3")
for fila in tres:
    print(fila)
print(len(tres), "filas de", len(tres[0]))
print("Píxel x=4, y=3:", tres[3][4])
encendidos = sum(fila.count("#")
                 for fila in tres)
print("Píxeles encendidos:", encendidos)
