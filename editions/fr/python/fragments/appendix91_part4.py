if t < 0:
    print("Manteau et bonnet")
elif t <= 12:
    print("Manteau")
else:
    print("Pas de manteau")
couches = 2 if froid else 1
while biscuits > 0:
    biscuits -= 1
for i in range(1, 11):   # de 1 à 10, jamais 11
    if i == 7:
        continue         # saute au tour suivant
    if i == 9:
        break            # quitte la boucle
