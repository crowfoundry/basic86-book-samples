# Biļešu automāti, kas atceras savu skaitu.
def izveidot_aparatu(burts):
    skaits = 0

    def nakama_bilete():
        nonlocal skaits  # automāta paša skaits
        skaits += 1
        return burts + str(skaits)

    return nakama_bilete


aparats_a = izveidot_aparatu("A")
aparats_b = izveidot_aparatu("B")
biletes = [aparats_a(), aparats_b(),
           aparats_a(), aparats_a(),
           aparats_b()]
print(" ".join(biletes))

laiki = [("Pija", 47), ("Edgars", 44),
         ("Benijs", 52), ("Līna", 41)]
# kārto pēc katra pāra otrās daļas
seciba = sorted(laiki,
                key=lambda paris: paris[1])
vards, sekundes = seciba[0]
print(f"Ātrākais laiks: {vards}, {sekundes} s")
print("Secība:",
      ", ".join(p[0] for p in seciba))
