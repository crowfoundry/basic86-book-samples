try:
    precio = int(linea)
except ValueError as e:
    print("No es un precio:", e)
finally:
    print("Siempre")
raise ValueError("¡galletas negativas!")
assert promedio([7]) == 7, "una nota"
