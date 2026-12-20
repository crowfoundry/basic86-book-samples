# Tres tareas comparten un ZM-801 por turnos.
def tejer(filas):
    for fila in range(1, filas + 1):
        yield f"Pía teje la fila {fila}"


def dibujar(pixeles):
    for pixel in range(1, pixeles + 1):
        yield f"Edgar dibuja el píxel {pixel}"


def otra_vez(veces):
    for n in range(1, veces + 1):
        yield f"Lina dice «¡otra vez!» {n}"


cola = [tejer(3), dibujar(2), otra_vez(4)]
turnos = 0
while len(cola) > 0:
    tarea = cola.pop(0)  # ¿a quién le toca?
    try:
        print(next(tarea))
        turnos += 1
    except StopIteration:
        continue  # ha terminado: se va
    cola.append(tarea)  # al final de la cola
print(f"Todo hecho tras {turnos} turnos")
