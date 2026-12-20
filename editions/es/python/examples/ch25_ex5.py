votos = ["manzanas", "palomitas", "manzanas",
         "zanahorias", "manzanas", "palomitas"]
recuento = {}
for voto in votos:
    recuento[voto] = recuento.get(voto, 0) + 1
print(recuento)
