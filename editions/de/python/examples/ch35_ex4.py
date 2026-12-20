def raten(tief, hoch, geheimzahl, versuche=1):
    mitte = (tief + hoch) // 2
    print(f"Versuch {versuche}: {mitte}?",
          end=" ")
    if mitte == geheimzahl:
        print("Ja!")
        return versuche
    if mitte < geheimzahl:
        print("Größer.")
        return raten(mitte + 1, hoch,
                     geheimzahl, versuche + 1)
    print("Kleiner.")
    return raten(tief, mitte - 1,
                 geheimzahl, versuche + 1)

print("Gefunden nach", raten(1, 100, 37),
      "Versuchen")
