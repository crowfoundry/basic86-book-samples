# MISSIONE: Lo sprite allo specchio
# PUNTI: 15
# LIBRO: 27
# OBIETTIVO: Stampa lo sprite della bandiera di Edgar, 5 per 5, poi la sua immagine
# allo specchio, poi lo sprite girato di un quarto in senso orario, con
# una riga vuota in mezzo. Disegna lo sprite girato anche sullo schermo:
# quadrati bianchi 8 per 8 per i #, angolo in alto a sinistra in (60,
# 30).
# ATTESO:
# #####
# ####.
# #####
# #....
# #....
#
# #####
# .####
# #####
# ....#
# ....#
#
# #####
# ..###
# ..###
# ..###
# ..#.#
# FINE
# Lo sprite bandiera di Edgar
import zm801

sprite = ["#####",
          "####.",
          "#####",
          "#....",
          "#...."]

for riga in sprite:
    print(riga)
print()
# TODO: l'immagine allo specchio, una riga vuota,
# lo sprite girato, e lo sprite girato sullo
# schermo.
