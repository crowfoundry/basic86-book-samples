# Salūzušās kāpnes.
for solis in range(1, 21):
    if solis == 13:
        continue  # salūzis: izlaid
    if solis == 17:
        print()   # pabeidz pakāpienu rindu
        print("Opcija guļ uz 17. pakāpiena.")
        break     # vairs nekāp
    print(solis, end=" ")
