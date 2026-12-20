def lavoro(nome, attivita):
    numero = 0
    while True:
        numero += 1
        yield f"{nome} {attivita} {numero}"

lavori = [lavoro("Pia", "lavora il ferro"),
          lavoro("Edgar", "disegna il pixel"),
          lavoro("Lina", "dice ancora")]
for numero_giro in range(1, 3):
    print("Giro", numero_giro)
    for lavoro in lavori:
        print("  " + next(lavoro))
