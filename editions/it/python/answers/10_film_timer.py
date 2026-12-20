# Il timer del film: secondi in h, min e s.
film = 7385

print("Un film:", film, "s")
ore, resto = divmod(film, 3600)
minuti, secondi = divmod(resto, 60)
print("Cioè", ore, "h", minuti, "min",
      secondi, "s")

tre = film * 3
print("Tre film:", tre, "s")
ore, resto = divmod(tre, 3600)
minuti, secondi = divmod(resto, 60)
print("Cioè", ore, "h", minuti, "min",
      secondi, "s")
