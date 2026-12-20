# RETO: El reloj de la película
# PUNTOS: 10
# LIBRO: 10
# OBJETIVO: La película del club dura 7385 segundos. Imprímela en horas, minutos y
# segundos con divmod, y luego lo mismo para tres películas seguidas.
# ESPERADO:
# Una película: 7385 s
# Son 2 h 3 min 5 s
# Tres películas: 22155 s
# Son 6 h 9 min 15 s
# FIN
# El reloj de la película
pelicula = 7385
print("Una película:", pelicula, "s")
horas, resto = divmod(pelicula, 3600)
# POR HACER: parte resto en minutos y
# segundos, imprime la línea y luego hazlo
# todo para tres películas.
