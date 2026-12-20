# Ein Sternendreieck mit einer Schleife in
# einer Schleife.
for reihe in range(1, 6):
    # die innere Schleife gibt reihe Sterne aus
    for stern in range(reihe):
        print("*", end="")
    print()  # die Reihe beenden
