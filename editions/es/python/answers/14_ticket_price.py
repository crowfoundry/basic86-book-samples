# Entradas del museo, del más joven hacia
# arriba: se toma la primera rama verdadera.
edad = int(input())

if edad < 7:
    tipo = "gratis"
    precio = 0
elif edad < 16:
    tipo = "infantil"
    precio = 150
elif edad < 65:
    tipo = "adulto"
    precio = 300
else:
    tipo = "jubilado"
    precio = 150

print(f"Edad {edad}: {tipo}, {precio} c")
