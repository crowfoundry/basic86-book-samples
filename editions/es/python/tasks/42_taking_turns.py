# RETO: Por turnos
# PUNTOS: 15
# LIBRO: 34
# OBJETIVO: Pía tiene que tejer tres vueltas, Edgar va a dibujar dos píxeles y
# Lina quiere decir «¡Otra vez!» cuatro veces. Dale a cada generador un
# turno e imprime lo que hace. Cuando indique StopIteration, sácalo de
# la cola. ¿Cuántos turnos han necesitado entre los tres?
# ESPERADO:
# Pía teje la fila 1
# Edgar dibuja el píxel 1
# Lina dice «¡otra vez!» 1
# Pía teje la fila 2
# Edgar dibuja el píxel 2
# Lina dice «¡otra vez!» 2
# Pía teje la fila 3
# Lina dice «¡otra vez!» 3
# Lina dice «¡otra vez!» 4
# Todo hecho tras 9 turnos
# FIN
# Tres tareas por turnos
def tejer(filas):
    for fila in range(1, filas + 1):
        yield f"Pía teje la fila {fila}"


# POR HACER: dibujar(pixeles) y otra_vez(veces),
# como tejer.

cola = [tejer(3)]
turnos = 0
# POR HACER: toma la primera tarea, dale un turno
# con next() y vuelve a ponerla al final de la
# cola, salvo que haya terminado (StopIteration).
print(f"Todo hecho tras {turnos} turnos")
