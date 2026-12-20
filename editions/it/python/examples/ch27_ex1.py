import zm801

tre = zm801.image("digit3")
for riga in tre:
    print(riga)
print(len(tre), "righe da", len(tre[0]))
print("Pixel x=4, y=3:", tre[3][4])
accesi = sum(riga.count("#") for riga in tre)
print("Pixel accesi:", accesi)
