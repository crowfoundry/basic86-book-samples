# RETO: El bosque
# PUNTOS: 10
# LIBRO: 20
# OBJETIVO: Escribe dibujar_arbol(x, altura): un tronco naranja de 4 de ancho que
# sube altura píxeles desde el suelo (y = 90), y un círculo verde
# relleno de radio 8 encima. Planta cinco árboles en x = 20, 50, 80, 110
# y 140 con alturas 20, 30, 25, 35 y 15, y luego escribe cuántos hay.
# ESPERADO:
# 5 árboles plantados
# FIN
# El bosque de Edgar
import zm801

zm801.screen()
# un árbol, escrito a mano
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# POR HACER: convierte el árbol en
# dibujar_arbol(x, altura) y planta con ella
# los cinco árboles.
print("1 árbol plantado")
