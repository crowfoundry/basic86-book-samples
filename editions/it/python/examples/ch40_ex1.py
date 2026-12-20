def viva(campo, x, y):
    if y < 0 or y >= len(campo):
        return False
    if x < 0 or x >= len(campo[y]):
        return False
    return campo[y][x] == "#"

def vicini(campo, x, y):
    numero = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx, dy) != (0, 0):
                if viva(campo, x + dx, y + dy):
                    numero += 1
    return numero

def passo(campo):
    nuovo = []
    for y in range(len(campo)):
        riga = ""
        for x in range(len(campo[y])):
            n = vicini(campo, x, y)
            vive = viva(campo, x, y)
            if n == 3 or (n == 2 and vive):
                riga += "#"
            else:
                riga += "."
        nuovo.append(riga)
    return nuovo

campo = [".....", ".....", ".###.",
         ".....", "....."]
salvati = []
for generazione in range(3):
    salvati.append(campo)
    campo = passo(campo)
for y in range(len(campo)):
    righe = [uno[y] for uno in salvati]
    print("   ".join(righe))
