# Cambio de sitio, a la manera de Python.
izquierda = "Pía"
derecha = "Edgar"
print("Antes:", izquierda, "|", derecha)
# primero se leen los dos valores de la
# derecha, y luego las dos etiquetas se
# mueven a la vez
izquierda, derecha = derecha, izquierda
print("Después:", izquierda, "|", derecha)

primero = "Lina"
segundo = "Benny"
tercero = "Option"
print("Asientos:", primero + ",",
      segundo + ",", tercero)
# la misma idea con tres nombres
primero, segundo, tercero = (segundo, tercero,
                             primero)
print("Rotados:", primero + ",",
      segundo + ",", tercero)
