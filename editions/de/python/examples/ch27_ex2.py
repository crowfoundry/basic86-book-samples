import zm801

drei = zm801.image("digit3")
zm801.screen()
zm801.load(drei, 4, 4, 15)
for y in range(8):
    for x in range(8):
        if drei[y][x] == "#":
            zm801.rect(48 + x * 8, 18 + y * 8,
                       8, 8, 2, fill=True)
