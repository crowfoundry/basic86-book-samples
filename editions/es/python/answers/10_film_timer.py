# El reloj de la película: segundos en h, min
# y s.
pelicula = 7385

print("Una película:", pelicula, "s")
horas, resto = divmod(pelicula, 3600)
minutos, segundos = divmod(resto, 60)
print("Son", horas, "h", minutos, "min",
      segundos, "s")

tres = pelicula * 3
print("Tres películas:", tres, "s")
horas, resto = divmod(tres, 3600)
minutos, segundos = divmod(resto, 60)
print("Son", horas, "h", minutos, "min",
      segundos, "s")
