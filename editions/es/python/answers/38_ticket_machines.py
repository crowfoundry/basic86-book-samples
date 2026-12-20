# Máquinas de turnos que recuerdan su cuenta.
def crear_maquina(letra):
    recuento = 0

    def siguiente_turno():
        nonlocal recuento  # el de esta máquina
        recuento += 1
        return letra + str(recuento)

    return siguiente_turno


maquina_a = crear_maquina("A")
maquina_b = crear_maquina("B")
turnos = [maquina_a(), maquina_b(),
          maquina_a(), maquina_a(),
          maquina_b()]
print(" ".join(turnos))

tiempos = [("Pía", 47), ("Edgar", 44),
           ("Benny", 52), ("Lina", 41)]
# ordena por la segunda parte de cada pareja
orden = sorted(tiempos,
               key=lambda pareja: pareja[1])
nombre, segundos = orden[0]
print(f"Gana: {nombre} con {segundos} s")
print("Orden:",
      ", ".join(p[0] for p in orden))
