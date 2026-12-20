# DÉFI: Le minuteur du film
# POINTS: 10
# LIVRE: 10
# BUT: Le film du club dure 7385 secondes. Affiche-le en heures, minutes et
# secondes avec divmod, puis la même chose pour trois films à la suite.
# ATTENDU:
# Un film : 7385 s
# Soit 2 h 3 min 5 s
# Trois films : 22155 s
# Soit 6 h 9 min 15 s
# FIN
# Le minuteur du film
film = 7385
print("Un film :", film, "s")
heures, reste = divmod(film, 3600)
# À FAIRE : coupe reste en minutes et en secondes,
# affiche la ligne, puis refais tout pour trois films.
