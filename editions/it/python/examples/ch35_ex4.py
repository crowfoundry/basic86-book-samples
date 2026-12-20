def indovina(basso, alto, segreto, prove=1):
    mezzo = (basso + alto) // 2
    print(f"Prova {prove}: {mezzo}?", end=" ")
    if mezzo == segreto:
        print("Sì!")
        return prove
    if mezzo < segreto:
        print("Più alto.")
        return indovina(mezzo + 1, alto,
                        segreto, prove + 1)
    print("Più basso.")
    return indovina(basso, mezzo - 1,
                    segreto, prove + 1)

n = indovina(1, 100, 37)
print("Trovato in", n, "prove")
