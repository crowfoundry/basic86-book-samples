# Linas Quiz: zwei Listen, die nach ihrer
# Stelle zusammengehören.
fragen = ["3 + 4", "2 x 5",
          "10 - 7", "6 + 6"]
antworten = [7, 10, 3, 12]

punkte = 0
for i in range(len(fragen)):
    versuch = int(input(fragen[i] + " = "))
    if versuch == antworten[i]:
        print("Richtig!")
        punkte = punkte + 1
    else:
        richtig = antworten[i]
        print(f"Falsch, es sind {richtig}.")
print(f"Punkte: {punkte} von {len(fragen)}")
