# AUFGABE: Die Filmuhr
# PUNKTE: 10
# BUCH: 10
# ZIEL: Der Clubfilm dauert 7385 Sekunden. Gib das mit divmod in Stunden,
# Minuten und Sekunden aus, dann dasselbe für drei Filme hintereinander.
# ERWARTET:
# Ein Film: 7385 s
# Das sind 2 h 3 min 5 s
# Drei Filme: 22155 s
# Das sind 6 h 9 min 15 s
# ENDE
# Die Filmuhr
film = 7385
print("Ein Film:", film, "s")
stunden, rest = divmod(film, 3600)
# TODO: Teil rest in Minuten und Sekunden, gib die
# Zeile aus und mach dann alles für drei Filme.
