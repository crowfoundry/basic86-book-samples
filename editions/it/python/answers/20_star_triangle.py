# Triangolo di stelle: un ciclo nel ciclo.
for riga in range(1, 6):
    # il ciclo interno stampa riga stelle
    for stella in range(riga):
        print("*", end="")
    print()  # finisci la riga
