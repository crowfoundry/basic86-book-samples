def tarea(nombre, trabajo):
    recuento = 0
    while True:
        recuento += 1
        yield f"{nombre} {trabajo} {recuento}"

tareas = [tarea("Pía", "teje la fila"),
          tarea("Edgar", "dibuja el píxel"),
          tarea("Lina", "dice otra vez")]
for ronda in range(1, 3):
    print("Ronda", ronda)
    for tarea in tareas:
        print("  " + next(tarea))
