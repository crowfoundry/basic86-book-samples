def ficha(nombre, remitente="el club",
          ancho=24):
    print("-" * ancho)
    print(f"¡Feliz cumpleaños, {nombre}!")
    print(f"Te felicita {remitente}.")

ficha("Lina")
ficha(ancho=16, remitente="Edgar",
      nombre="Option")
