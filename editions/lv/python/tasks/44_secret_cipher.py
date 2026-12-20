# UZDEVUMS: Slepenais šifrs
# PUNKTI: 15
# GRĀMATA: 36
# MĒRĶIS: Uzraksti nobidit(teksts, k), kas pārbīda mazos burtus pa alfabētu no a
# līdz z. Pēc z atkal seko a. Ar četriem assert pārbaudi vārdu, pāreju
# pāri z, atstarpi un sākotnējā teksta atgūšanu. Tad atšifrē Kompilatora
# zīmīti ar nobīdi −3.
# SAGAIDĀMS:
# Visas 4 pārbaudes izturētas.
# radiators atkal ir auksts
# BEIGAS
# Slepenais šifrs
def nobidit(teksts, k):
    """Pārbīda katru mazo burtu par k vietām."""
    rezultats = ""
    for ch in teksts:
        # TODO: no z atpakaļ uz a, un atstāj visu,
        # kas nav mazais burts.
        rezultats += chr(ord(ch) + k)
    return rezultats


assert nobidit("abc", 1) == "bcd", "zināms vārds"
assert nobidit("xyz", 3) == "abc", "loka apmešana"
# TODO: vēl divi assert, tad izvadi zīmīti.
zimite = "udgldwruv dwndo lu dxnvwv"
print(nobidit(zimite, -3))
