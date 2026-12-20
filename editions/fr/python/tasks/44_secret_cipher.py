# DÉFI: Le code secret
# POINTS: 15
# LIVRE: 36
# BUT: Écris decaler(texte, k) pour décaler les lettres minuscules de a à z.
# Après z, repars de a. Avec quatre assert, vérifie un mot connu, le
# passage de z à a, une espace et le retour au texte de départ.
# Déchiffre ensuite le mot du Compilateur avec un décalage de −3.
# ATTENDU:
# Les 4 vérifications passent.
# la bouilloire est toujours interdite
# FIN
# Le code secret
def decaler(texte, k):
    """Décale chaque lettre minuscule de k places."""
    resultat = ""
    for c in texte:
        # À FAIRE : reviens de z à a, et laisse tout
        # ce qui n'est pas une lettre minuscule.
        resultat += chr(ord(c) + k)
    return resultat


assert decaler("abc", 1) == "bcd", "un mot connu"
assert decaler("xyz", 3) == "abc", "le tour complet"
# À FAIRE : deux assert de plus, puis affiche le message.
mot = "od erxloorluh hvw wrxmrxuv lqwhuglwh"
print(decaler(mot, -3))
