# RETO: Las máquinas de turnos
# PUNTOS: 15
# LIBRO: 30
# OBJETIVO: Escribe crear_maquina(letra), que devuelve una función que da el
# siguiente turno (A1, A2, ...) y recuerda su propia cuenta. Atiende dos
# colas por turnos y luego ordena los tiempos de la carrera de sacos por
# tiempo con key=.
# ESPERADO:
# A1 B1 A2 A3 B2
# Gana: Lina con 41 s
# Orden: Lina, Edgar, Pía, Benny
# FIN
# Máquinas de turnos
def crear_maquina(letra):
    recuento = 0

    def siguiente_turno():
        # POR HACER: dile a Python que recuento es
        # el de la máquina, no un nombre nuevo.
        recuento += 1
        return letra + str(recuento)

    return siguiente_turno


maquina_a = crear_maquina("A")
# POR HACER: una máquina para la B, y los turnos
# A1 B1 A2 A3 B2 en una sola línea.
print(maquina_a())

tiempos = [("Pía", 47), ("Edgar", 44),
           ("Benny", 52), ("Lina", 41)]
# POR HACER: ordena por tiempo y escribe quién
# gana y el orden.
