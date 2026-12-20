def gritar(texto):
    return "¡" + texto.upper() + "!"

decir = gritar
print(decir("el siguiente, por favor"))
for tarea in [gritar, len]:
    print(tarea("Aula 14"))
