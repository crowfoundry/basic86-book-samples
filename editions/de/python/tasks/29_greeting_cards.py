# AUFGABE: Grußkarten
# PUNKTE: 10
# BUCH: 22
# ZIEL: Schreib karte(name, absender="deinem Club", breite=24), die eine
# gerahmte Karte mit drei zentrierten Zeilen ausgibt. Ruf sie auf drei
# Arten auf: nur mit Namen, mit absender= und mit breite=.
# ERWARTET:
# +----------------------+
# |      Alles Gute      |
# |        Lina!         |
# |   von deinem Club    |
# +----------------------+
# +----------------------+
# |      Alles Gute      |
# |       Option!        |
# |      von Edgar       |
# +----------------------+
# +----------------+
# |   Alles Gute   |
# |      Pia!      |
# |von deinem Club |
# +----------------+
# ENDE
# Grußkarten
def karte(name):
    # TODO: absender und breite mit Standardwerten
    # dazunehmen und alle drei Zeilen zentrieren.
    print("+----------------------+")
    print("|" + "Alles Gute" + "|")
    print("|" + name + "!" + "|")
    print("|" + "von deinem Club" + "|")
    print("+----------------------+")


karte("Lina")
# TODO: eine Karte für Option von Edgar und eine
# Karte für Pia, die 18 breit ist.
