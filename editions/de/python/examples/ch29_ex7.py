def hinzufuegen(eintrag, beutel=None):
    if beutel is None:
        beutel = []
    beutel.append(eintrag)
    return beutel

print(hinzufuegen("Apfel"))
print(hinzufuegen("Birne"))
