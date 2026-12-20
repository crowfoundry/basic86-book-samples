# I biscotti di Option: un giorno intero ne
# vuole 3.
scorta = 20  # i biscotti nel pacco
al_giorno = 3
giorno = 0

while scorta >= al_giorno:
    scorta = scorta - al_giorno
    giorno = giorno + 1
    print(f"Giorno {giorno}: restano {scorta}")

print(scorta, "per il fine settimana")
