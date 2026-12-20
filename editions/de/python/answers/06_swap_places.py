# Plätze tauschen, auf die Python-Art.
links = "Pia"
rechts = "Edgar"
print("Vorher:", links, "|", rechts)
# beide Werte rechts werden zuerst gelesen,
# dann ziehen beide Schilder gleichzeitig um
links, rechts = rechts, links
print("Nachher:", links, "|", rechts)

erster = "Lina"
zweiter = "Benny"
dritter = "Option"
print("Plätze:", erster + ",", zweiter + ",",
      dritter)
# dieselbe Idee mit drei Namen
erster, zweiter, dritter = (zweiter, dritter,
                            erster)
print("Gerückt:", erster + ",", zweiter + ",",
      dritter)
