# Ticketautomaten, die sich ihre Zahl merken.
def automat_bauen(buchstabe):
    anzahl = 0

    def naechstes_ticket():
        nonlocal anzahl  # die eigene Zahl
        anzahl += 1
        return buchstabe + str(anzahl)

    return naechstes_ticket


automat_a = automat_bauen("A")
automat_b = automat_bauen("B")
tickets = [automat_a(), automat_b(),
           automat_a(), automat_a(),
           automat_b()]
print(" ".join(tickets))

zeiten = [("Pia", 47), ("Edgar", 44),
          ("Benny", 52), ("Lina", 41)]
# nach dem zweiten Teil jedes Paars sortieren
reihenfolge = sorted(zeiten,
                     key=lambda paar: paar[1])
name, sekunden = reihenfolge[0]
print(f"Am schnellsten: {name} {sekunden} s")
print("Reihenfolge:",
      ", ".join(p[0] for p in reihenfolge))
