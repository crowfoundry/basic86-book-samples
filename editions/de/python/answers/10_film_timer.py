# Die Filmuhr: Sekunden in h, min und s.
film = 7385

print("Ein Film:", film, "s")
stunden, rest = divmod(film, 3600)
minuten, sekunden = divmod(rest, 60)
print("Das sind", stunden, "h", minuten, "min",
      sekunden, "s")

drei = film * 3
print("Drei Filme:", drei, "s")
stunden, rest = divmod(drei, 3600)
minuten, sekunden = divmod(rest, 60)
print("Das sind", stunden, "h", minuten, "min",
      sekunden, "s")
