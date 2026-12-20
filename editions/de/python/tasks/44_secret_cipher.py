# AUFGABE: Die Geheimschrift
# PUNKTE: 15
# BUCH: 36
# ZIEL: Schreib verschiebung(text, k) für die Kleinbuchstaben a bis z. Nach z
# geht es bei a weiter. Prüfe mit vier assert-Anweisungen ein bekanntes
# Wort, den Schritt über z hinaus, ein Leerzeichen und die Rückkehr zum
# Ausgangstext. Entschlüssle dann den Zettel des Compilers mit einer
# Verschiebung um −3.
# ERWARTET:
# Alle 4 Prüfungen bestanden.
# der wasserkocher ist immer noch verboten
# ENDE
# Die Geheimschrift
def verschiebung(text, k):
    """Schiebt kleine Buchstaben k weiter."""
    ergebnis = ""
    for z in text:
        # TODO: Nach z bei a weitermachen, und alles,
        # was kein kleiner Buchstabe ist, lassen.
        ergebnis += chr(ord(z) + k)
    return ergebnis


assert verschiebung("abc", 1) == "bcd", "Wort"
assert verschiebung("xyz", 3) == "abc", "Rand"
# TODO: noch zwei asserts, dann die Notiz ausgeben.
notiz = ("ghu zdvvhunrfkhu lvw lpphu "
         "qrfk yhuerwhq")
print(verschiebung(notiz, -3))
