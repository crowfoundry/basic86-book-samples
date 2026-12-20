# UPPGIFT: Gratulationskort
# POÄNG: 10
# BOK: 22
# MÅL: Skriv kort(namn, avsandare="klubben", bredd=24) som skriver ut ett
# kort med ram och tre centrerade rader. Anropa det på tre sätt: med
# bara ett namn, med avsandare= och med bredd=.
# FÖRVÄNTAT:
# +----------------------+
# |       Grattis        |
# |        Lina!         |
# |     från klubben     |
# +----------------------+
# +----------------------+
# |       Grattis        |
# |       Option!        |
# |      från Edgar      |
# +----------------------+
# +--------------+
# |   Grattis    |
# |     Pia!     |
# | från klubben |
# +--------------+
# SLUT
# Gratulationskort
def kort(namn):
    # TODO: lägg till avsandare och bredd med
    # standardvärden, och centrera alla tre raderna.
    print("+----------------------+")
    print("|" + "Grattis" + "|")
    print("|" + namn + "!" + "|")
    print("|" + "från klubben" + "|")
    print("+----------------------+")


kort("Lina")
# TODO: ett kort till Option från Edgar, och ett
# kort till Pia som är 16 brett.
