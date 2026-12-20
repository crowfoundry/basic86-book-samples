# UPPGIFT: Filmklockan
# POÄNG: 10
# BOK: 10
# MÅL: Klubbens film är 7385 sekunder lång. Skriv ut den i timmar, minuter
# och sekunder med divmod, och sedan samma sak för tre filmer i rad.
# FÖRVÄNTAT:
# En film: 7385 s
# Det blir 2 h 3 min 5 s
# Tre filmer: 22155 s
# Det blir 6 h 9 min 15 s
# SLUT
# Filmklockan
film = 7385
print("En film:", film, "s")
timmar, resten = divmod(film, 3600)
# TODO: dela resten i minuter och sekunder,
# skriv ut raden, och gör sedan allt för tre
# filmer.
