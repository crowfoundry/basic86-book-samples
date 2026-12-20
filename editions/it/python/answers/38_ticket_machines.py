# Macchinette che si ricordano il loro numero.
def crea_macchina(lettera):
    numero = 0

    def prossimo_biglietto():
        nonlocal numero  # della macchina
        numero += 1
        return lettera + str(numero)

    return prossimo_biglietto


macchina_a = crea_macchina("A")
macchina_b = crea_macchina("B")
biglietti = [macchina_a(), macchina_b(),
             macchina_a(), macchina_a(),
             macchina_b()]
print(" ".join(biglietti))

tempi = [("Pia", 47), ("Edgar", 44),
         ("Benny", 52), ("Lina", 41)]
# ordina secondo la seconda parte della coppia
ordine = sorted(tempi, key=lambda c: c[1])
nome, secondi = ordine[0]
print(f"Il più veloce: {nome} {secondi} s")
print("Ordine:",
      ", ".join(c[0] for c in ordine))
