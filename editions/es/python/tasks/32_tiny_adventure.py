# RETO: Una aventura diminuta
# PUNTOS: 20
# LIBRO: 25
# OBJETIVO: Haz una aventura de texto con un diccionario de salas. Cada sala tiene
# una descripción y sus salidas (un diccionario de dirección a sala).
# Lee órdenes hasta salir: una dirección te mueve si hay salida, mirar
# repite la descripción, tomar recoge la galleta si está aquí, y a las
# órdenes desconocidas se les responde con educación. Encontrar a Option
# en el aula 14 con la galleta termina el juego.
# ENTRADA:
# oeste
# norte
# este
# tomar
# mirar
# oeste
# sur
# este
# salir
# FIN
# ESPERADO:
# Estás en el pasillo. Puertas: norte, este.
# > No puedes ir al oeste.
# > Estás en la biblioteca. Puertas: sur, este.
# > Estás en el almacén. Puertas: oeste.
# > Tomas la galleta.
# > Estás en el almacén. Puertas: oeste.
# > Estás en la biblioteca. Puertas: sur, este.
# > Estás en el pasillo. Puertas: norte, este.
# > Estás en el aula 14. Puertas: oeste.
# Option se come la galleta. ¡Has ganado!
# FIN
# Una aventura diminuta
salas = {
    "pasillo": {
        "descripcion": "Estás en el pasillo.",
        "salidas": {"norte": "biblioteca",
                    "este": "aula 14"},
    },
    "biblioteca": {
        "descripcion": "Estás en la biblioteca.",
        "salidas": {"sur": "pasillo",
                    "este": "almacén"},
    },
    "almacén": {
        "descripcion": "Estás en el almacén.",
        "salidas": {"oeste": "biblioteca"},
    },
    "aula 14": {
        "descripcion": "Estás en el aula 14.",
        "salidas": {"oeste": "pasillo"},
    },
}

aqui = "pasillo"
tiene_galleta = False  # la galleta está en el almacén
sala = salas[aqui]
print(sala["descripcion"], "Puertas:",
      ", ".join(sala["salidas"]) + ".")
# POR HACER: lee órdenes con input("> ") hasta
# salir: direcciones, mirar, tomar, y una
# respuesta educada para todo lo demás.
# Option en el aula 14 + galleta = victoria.
