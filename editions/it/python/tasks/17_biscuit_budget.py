# MISSIONE: Il bilancio dei biscotti
# PUNTI: 10
# LIBRO: 15
# OBIETTIVO: Option ha 20 biscotti e ne mangia 3 al giorno. Stampa quanti ne
# restano dopo ogni giorno intero finché ce ne sono abbastanza, poi la
# riga del fine settimana.
# ATTESO:
# Giorno 1: restano 17
# Giorno 2: restano 14
# Giorno 3: restano 11
# Giorno 4: restano 8
# Giorno 5: restano 5
# Giorno 6: restano 2
# 2 per il fine settimana
# FINE
# I biscotti di Option
scorta = 20  # i biscotti nel pacco
al_giorno = 3
giorno = 0
# TODO: ripeti finché i biscotti bastano.
scorta = scorta - al_giorno
giorno = giorno + 1
print(f"Giorno {giorno}: restano {scorta}")
