# Filmklockan: sekunder till h, min och s.
film = 7385

print("En film:", film, "s")
timmar, resten = divmod(film, 3600)
minuter, sekunder = divmod(resten, 60)
print("Det blir", timmar, "h", minuter, "min",
      sekunder, "s")

tre = film * 3
print("Tre filmer:", tre, "s")
timmar, resten = divmod(tre, 3600)
minuter, sekunder = divmod(resten, 60)
print("Det blir", timmar, "h", minuter, "min",
      sekunder, "s")
