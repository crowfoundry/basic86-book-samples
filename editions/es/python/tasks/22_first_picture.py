# RETO: El primer dibujo
# PUNTOS: 10
# LIBRO: 18
# OBJETIVO: Dibuja una casa: suelo verde, una casa blanca, un tejado naranja, un
# sol naranja y la palabra CASA. Al final, imprime Dibujo terminado.
# ESPERADO:
# Dibujo terminado.
# FIN
# Una casa con sol
import zm801

zm801.screen()
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# POR HACER: el tejado, de (55, 50) hasta
# (75, 30) y bajando a (95, 50); el sol en
# (130, 20) con radio 10; CASA en (59, 62),
# en negro.
