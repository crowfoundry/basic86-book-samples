# DÉFI: Les cartes de vœux
# POINTS: 10
# LIVRE: 22
# BUT: Écris fiche(nom, expediteur="le club", largeur=24) qui affiche une
# carte encadrée avec trois lignes centrées. Appelle-la de trois
# façons : avec seulement un nom, avec expediteur= et avec largeur=.
# ATTENDU:
# +----------------------+
# |      Bonne fête      |
# |        Lina !        |
# |    signé le club     |
# +----------------------+
# +----------------------+
# |      Bonne fête      |
# |       Option !       |
# |     signé Edgar      |
# +----------------------+
# +--------------+
# |  Bonne fête  |
# |    Pia !     |
# |signé le club |
# +--------------+
# FIN
# Les cartes de vœux
def fiche(nom):
    # À FAIRE : ajoute expediteur et largeur avec des valeurs
    # par défaut, et centre les trois lignes.
    print("+----------------------+")
    print("|" + "Bonne fête" + "|")
    print("|" + nom + " !" + "|")
    print("|" + "signé le club" + "|")
    print("+----------------------+")


fiche("Lina")
# À FAIRE : une carte pour Option de la part d'Edgar, et une
# carte pour Pia de 16 de large.
