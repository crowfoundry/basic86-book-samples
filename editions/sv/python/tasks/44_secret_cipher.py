# UPPGIFT: Hemligt chiffer
# POÄNG: 15
# BOK: 36
# MÅL: Skriv forskjut(text, k) så att den flyttar de små bokstäverna a till
# z. Efter z börjar du om på a. Gör fyra kontroller med assert: ett känt
# ord, steget förbi z, ett mellanslag och att du kan få tillbaka
# ursprungstexten. Avkoda sedan Kompilatorns lapp med förskjutningen −3.
# FÖRVÄNTAT:
# Alla 4 kontroller gick igenom.
# vattenkokaren är fortfarande inte tillåten
# SLUT
# Det hemliga chiffret
def forskjut(text, k):
    """Flyttar varje liten bokstav k steg framåt."""
    resultat = ""
    for tecken in text:
        # TODO: gå runt från z till a igen, och låt
        # allt som inte är en liten bokstav vara.
        resultat += chr(ord(tecken) + k)
    return resultat


assert forskjut("abc", 1) == "bcd", "ett känt ord"
assert forskjut("xyz", 3) == "abc", "rundgång"
# TODO: två assert till, och skriv sedan ut
# meddelandet.
lapp = "ydwwhqnrnduhq äu iruwidudqgh lqwh wlooåwhq"
print(forskjut(lapp, -3))
