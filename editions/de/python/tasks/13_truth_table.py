# AUFGABE: Wahrheitstabelle
# PUNKTE: 10
# BUCH: 13
# ZIEL: Gib die Wahrheitstabelle von and und or für alle vier Paare aus True
# und False in sauberen Spalten aus. Nimm str() vor dem Auffüllen:
# f"{str(a):<6}", denn ein direkt aufgefüllter bool wird als 1 oder 0
# ausgegeben.
# ERWARTET:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# ENDE
# Die Wahrheitstabelle von and und or
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
paar = f"{str(a):<6}{str(b):<6}"
print(paar + f"{str(a and b):<6}{a or b}")
# TODO: die drei anderen Paare.
