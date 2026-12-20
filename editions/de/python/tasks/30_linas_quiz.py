# AUFGABE: Linas Quiz
# PUNKTE: 15
# BUCH: 23
# ZIEL: Stell Lina die vier Rechenaufgaben aus der Liste, lies ihre Antworten,
# sag richtig oder falsch (mit der richtigen Antwort) und gib die Punkte
# aus.
# EINGABE:
# 7
# 10
# 4
# 12
# ENDE
# ERWARTET:
# 3 + 4 = Richtig!
# 2 x 5 = Richtig!
# 10 - 7 = Falsch, es sind 3.
# 6 + 6 = Richtig!
# Punkte: 3 von 4
# ENDE
# Linas Quiz
fragen = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
antworten = [7, 10, 3, 12]

punkte = 0
versuch = int(input(fragen[0] + " = "))
if versuch == antworten[0]:
    print("Richtig!")
# TODO: Stell alle vier Fragen mit einer Schleife,
# sag, was falsch ist, und gib die Punkte aus.
