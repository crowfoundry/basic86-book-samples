import zm801

three = zm801.image("digit3")
for row in three:
    print(row)
print(len(three), "rows of", len(three[0]))
print("Pixel x=4, y=3:", three[3][4])
lit = sum(row.count("#") for row in three)
print("Lit pixels:", lit)
