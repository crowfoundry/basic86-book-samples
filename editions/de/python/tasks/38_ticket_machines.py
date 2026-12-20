# AUFGABE: Ticketautomaten
# PUNKTE: 15
# BUCH: 30
# ZIEL: Schreib automat_bauen(buchstabe), die eine Funktion zurückgibt, die
# das nächste Ticket ausgibt (A1, A2, …) und sich ihre eigene Zahl
# merkt. Bedien zwei Schlangen abwechselnd, dann sortier die Zeiten vom
# Sackhüpfen mit key= nach der Zeit.
# ERWARTET:
# A1 B1 A2 A3 B2
# Am schnellsten: Lina 41 s
# Reihenfolge: Lina, Edgar, Pia, Benny
# ENDE
# Ticketautomaten
def automat_bauen(buchstabe):
    anzahl = 0

    def naechstes_ticket():
        # TODO: Sag Python, dass anzahl die eigene
        # Zahl des Automaten ist, kein neuer Name.
        anzahl += 1
        return buchstabe + str(anzahl)

    return naechstes_ticket


automat_a = automat_bauen("A")
# TODO: ein Automat für B und die Tickets
# A1 B1 A2 A3 B2 auf einer Zeile.
print(automat_a())

zeiten = [("Pia", 47), ("Edgar", 44),
          ("Benny", 52), ("Lina", 41)]
# TODO: Nach der Zeit sortieren, den Schnellsten
# und die Reihenfolge ausgeben.
