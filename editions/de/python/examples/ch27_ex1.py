import zm801

drei = zm801.image("digit3")
for reihe in drei:
    print(reihe)
print(len(drei), "Reihen zu", len(drei[0]))
print("Pixel x=4, y=3:", drei[3][4])
leuchtend = sum(reihe.count("#")
                for reihe in drei)
print("Leuchtende Pixel:", leuchtend)
