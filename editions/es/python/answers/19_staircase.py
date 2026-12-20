# La escalera rota.
for paso in range(1, 21):
    if paso == 13:
        continue  # roto: sáltalo
    if paso == 17:
        print()  # terminar la fila
        print("Option duerme en el",
              "escalón 17.")
        break    # dejar de subir
    print(paso, end=" ")
