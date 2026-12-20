import zm801

tre = zm801.image("digit3")
for rad in tre:
    print(rad)
print(len(tre), "rader med", len(tre[0]))
print("Pixel x=4, y=3:", tre[3][4])
tand = sum(rad.count("#") for rad in tre)
print("Tända pixlar:", tand)
