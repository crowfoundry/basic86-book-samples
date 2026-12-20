# UZDEVUMS: Pēc kārtas
# PUNKTI: 15
# GRĀMATA: 34
# MĒRĶIS: Pija noada trīs rindas, Edgars uzzīmē divus pikseļus, un Līna četras
# reizes saka „Vēlreiz!”. Dod katram pēc kārtas vienu gājienu un izvadi,
# ko viņš vai viņa tajā paveic. Kad ģenerators ziņo par StopIteration,
# izņem to no rindas. Kad rinda tukša, saskaiti paveiktos gājienus.
# SAGAIDĀMS:
# Pija ada 1. rindu
# Edgars zīmē 1. pikseli
# Līna saka vēlreiz 1
# Pija ada 2. rindu
# Edgars zīmē 2. pikseli
# Līna saka vēlreiz 2
# Pija ada 3. rindu
# Līna saka vēlreiz 3
# Līna saka vēlreiz 4
# Viss padarīts pēc 9 gājieniem
# BEIGAS
# Trīs darbi pēc kārtas
def adit(rindas):
    for rinda in range(1, rindas + 1):
        yield f"Pija ada {rinda}. rindu"


# TODO: zimet(pikseli) un velreiz(reizes), kā adit.

gaida = [adit(3)]
gajieni = 0
# TODO: paņem pirmo darbu, dod tam vienu gājienu ar
# next() un noliec to rindas galā, ja vien tas nav
# pabeigts (StopIteration).
print(f"Viss padarīts pēc {gajieni} gājieniem")
