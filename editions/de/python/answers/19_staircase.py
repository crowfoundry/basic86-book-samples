# Die kaputte Treppe.
for schritt in range(1, 21):
    if schritt == 13:
        continue  # kaputt: überspringen
    if schritt == 17:
        print()   # die Stufenzeile beenden
        print("Option schläft auf Stufe 17.")
        break     # nicht weiterklettern
    print(schritt, end=" ")
