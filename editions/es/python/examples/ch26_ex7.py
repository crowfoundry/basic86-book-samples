notas = [7, 9, 6, 10, 8]
dobles = [n * 2 for n in notas]
pares = [n for n in notas if n % 2 == 0]
print(dobles, pares)
nombres = ["Pía", "Edgar", "Kris"]
print({nombre: len(nombre)
       for nombre in nombres})
print(sum(len(n) for n in nombres), "cuentas")
print(any(n == 10 for n in notas),
      all(n >= 6 for n in notas))
