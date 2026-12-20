# Le minuteur du film : des secondes en
# h, min et s.
film = 7385

print("Un film :", film, "s")
heures, reste = divmod(film, 3600)
minutes, secondes = divmod(reste, 60)
print("Soit", heures, "h", minutes, "min",
      secondes, "s")

trois = film * 3
print("Trois films :", trois, "s")
heures, reste = divmod(trois, 3600)
minutes, secondes = divmod(reste, 60)
print("Soit", heures, "h", minutes, "min",
      secondes, "s")
