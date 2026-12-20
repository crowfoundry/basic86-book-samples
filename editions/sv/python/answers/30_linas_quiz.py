# Linas frågesport: två listor som hör
# ihop efter plats.
fragor = ["3 + 4", "2 x 5",
          "10 - 7", "6 + 6"]
svaren = [7, 10, 3, 12]

poang = 0
for i in range(len(fragor)):
    gissning = int(input(fragor[i] + " = "))
    if gissning == svaren[i]:
        print("Rätt!")
        poang = poang + 1
    else:
        print(f"Fel, det är {svaren[i]}.")
print(f"Poäng: {poang} av {len(fragor)}")
