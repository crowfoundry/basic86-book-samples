# UZDEVUMS: Biļešu automāti
# PUNKTI: 15
# GRĀMATA: 30
# MĒRĶIS: Uzraksti `izveidot_aparatu(burts)`, kas atdod funkciju, kura izsniedz
# nākamo biļeti (A1, A2, ...) un atceras savu skaitu. Apkalpo divas
# rindas pēc kārtas, tad ar `key=` sakārto maisu skrējiena laikus pēc
# laika.
# SAGAIDĀMS:
# A1 B1 A2 A3 B2
# Ātrākais laiks: Līna, 41 s
# Secība: Līna, Edgars, Pija, Benijs
# BEIGAS
# Biļešu automāti
def izveidot_aparatu(burts):
    skaits = 0

    def nakama_bilete():
        # TODO: pasaki Python, ka skaits ir paša
        # automāta skaits, nevis jauns nosaukums.
        skaits += 1
        return burts + str(skaits)

    return nakama_bilete


aparats_a = izveidot_aparatu("A")
# TODO: automāts B un biļetes A1 B1 A2 A3 B2
# vienā rindā.
print(aparats_a())

laiki = [("Pija", 47), ("Edgars", 44),
         ("Benijs", 52), ("Līna", 41)]
# TODO: sakārto pēc laika, izvadi ātrāko un secību.
