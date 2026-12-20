# El puesto de limonada de Kris, con números
# enteros.
jarras = 4
ml_jarra = 1600
ml_vaso = 250
precio = 85  # céntimos por vaso

limonada = jarras * ml_jarra
vasos = limonada // ml_vaso  # vasos enteros
quedan = limonada % ml_vaso  # lo que sobra
ingresos = vasos * precio

print("Limonada:", limonada, "ml")
print("Vasos:", vasos)
print("Queda en la jarra:", quedan, "ml")
print("Ingresos:", ingresos, "c")
print("Son", ingresos // 100,
      "monedas grandes y", ingresos % 100, "c")
