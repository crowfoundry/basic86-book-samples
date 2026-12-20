# La scala rotta.
for gradino in range(1, 21):
    if gradino == 13:
        continue  # rotto: saltalo
    if gradino == 17:
        print()   # finisci la riga dei gradini
        print("Option dorme sul gradino 17.")
        break     # smetti di salire
    print(gradino, end=" ")
