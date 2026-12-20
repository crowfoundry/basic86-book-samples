# UZDEVUMS: Patiesuma tabula
# PUNKTI: 10
# GRĀMATA: 13
# MĒRĶIS: Izvadi `and` un `or` patiesuma tabulu visiem četriem `True` un `False`
# pāriem izlīdzinātās kolonnās. Pirms papildināšanas lieto `str()`:
# `f"{str(a):<6}"`, jo `bool`, ko papildina tieši, izvadās kā 1 vai 0.
# SAGAIDĀMS:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# BEIGAS
# and un or patiesuma tabula
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
print(f"{str(a):<6}{str(b):<6}{str(a and b):<6}{a or b}")
# TODO: pārējie trīs pāri.
