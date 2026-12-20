# Des cartes de vœux avec des valeurs par
# défaut.
def fiche(nom, expediteur="le club",
          largeur=24):
    place = largeur - 2  # place entre les |
    bord = "+" + "-" * place + "+"
    haut = "Bonne fête".center(place)
    milieu = (nom + " !").center(place)
    bas = ("signé " + expediteur).center(place)
    print(bord)
    print("|" + haut + "|")
    print("|" + milieu + "|")
    print("|" + bas + "|")
    print(bord)


fiche("Lina")
fiche("Option", expediteur="Edgar")
fiche("Pia", largeur=16)
