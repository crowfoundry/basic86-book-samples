def fiche(nom, expediteur="le club",
          largeur=24):
    print("-" * largeur)
    print(f"Joyeux anniversaire, {nom} !")
    print(f"Signé : {expediteur}.")

fiche("Lina")
fiche(largeur=16, expediteur="Edgar",
      nom="Option")
