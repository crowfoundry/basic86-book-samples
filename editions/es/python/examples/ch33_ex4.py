class MuyCaliente(Exception):
    pass

def calentar(grados):
    if grados > 100:
        motivo = (f"{grados} grados "
                  "en el aula 14")
        raise MuyCaliente(motivo)
    print("Hervidor a", grados, "grados")

for grados in [80, 120]:
    try:
        calentar(grados)
    except MuyCaliente:
        print("¡Apaga el hervidor! Avisa al",
              "Compilador.")
        raise
