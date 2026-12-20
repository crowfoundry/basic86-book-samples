for rad in range(3):
    textrad = ""
    for kolumn in range(8):
        if (rad + kolumn) % 2 == 0:
            textrad += "#"
        else:
            textrad += "."
    print(textrad)
