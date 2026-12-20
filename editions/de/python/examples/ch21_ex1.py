def flaeche(breite, hoehe):
    return breite * hoehe

katze = flaeche(8, 8)
print("Katze:", katze)
print(f"Beide: {katze + flaeche(12, 9)}",
      "Kästchen")
