# UZDEVUMS: Dzīves spēle
# PUNKTI: 20
# GRĀMATA: 40
# MĒRĶIS: Režģī 40 reiz 25 šūnām (katra 4 reiz 4 pikseļi) sāc ar planieri,
# mirgotāju un bloku no sākuma faila. Katrā paaudzē: dzīva šūna ar 2 vai
# 3 dzīviem kaimiņiem dzīvo, mirusi šūna ar tieši 3 dzimst, bet viss
# pārējais nomirst vai paliek miris (šūnas ārpus režģa ir mirušas).
# Parādi paaudzes no 0 līdz 40 --- kopā 41 kadru (zaļas šūnas, balts
# rāmis ap ekrānu) un ik pēc 10 paaudzēm izvadi dzīvo šūnu skaitu.
# SAGAIDĀMS:
# 0. paaudze: 12 dzīvas
# 10. paaudze: 12 dzīvas
# 20. paaudze: 12 dzīvas
# 30. paaudze: 14 dzīvas
# 40. paaudze: 7 dzīvas
# BEIGAS
# Dzīves spēle
import zm801

PLATUMS = 40
AUGSTUMS = 25

rezgis = [[False] * PLATUMS for y in range(AUGSTUMS)]
# planieris (tas rāpo uz leju un pa labi),
# mirgotājs un bloks
sakums = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in sakums:
    rezgis[y][x] = True


def kaimini(rezgis, x, y):
    """Dzīvās šūnas ap (x, y)."""
    # TODO: saskaiti astoņas šūnas apkārt,
    # izlaižot tās, kas ir ārpus režģa.
    return 0


def solis(rezgis):
    """Nākamā paaudze kā jauns režģis."""
    # TODO: pēc trim likumiem uzbūvē jaunu režģi.
    return rezgis


zm801.screen()
for paaudze in range(41):
    if paaudze > 0:
        rezgis = solis(rezgis)
    # TODO: uzzīmē šūnas un rāmi, show().
    if paaudze % 10 == 0:
        dzivas = sum(rinda.count(True) for rinda in rezgis)
        print(f"{paaudze}. paaudze: {dzivas} dzīvas")
