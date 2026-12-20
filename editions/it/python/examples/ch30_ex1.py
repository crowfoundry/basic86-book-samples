def grida(testo):
    return testo.upper() + "!"

dici = grida
print(dici("avanti il prossimo"))
for lavoro in [grida, len]:
    print(lavoro("Aula 14"))
