# MISSIONE: Il timer del film
# PUNTI: 10
# LIBRO: 10
# OBIETTIVO: Il film del club dura 7385 secondi. Stampalo in ore, minuti e secondi
# con divmod, poi fai lo stesso per tre film di fila.
# ATTESO:
# Un film: 7385 s
# Cioè 2 h 3 min 5 s
# Tre film: 22155 s
# Cioè 6 h 9 min 15 s
# FINE
# Il timer del film
film = 7385
print("Un film:", film, "s")
ore, resto = divmod(film, 3600)
# TODO: dividi resto in minuti e secondi, stampa
# la riga, poi rifai tutto per tre film.
