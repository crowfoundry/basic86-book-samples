# DÉFI: La machine à journal
# POINTS: 20
# LIVRE: 39
# BUT: Traduis du Balisage du club en HTML. Une ligne qui commence par « # »
# donne <h1>, « ## » donne <h2>, les lignes « - » font une <ul> avec des
# éléments <li>, et les autres lignes sont rassemblées dans un <p>
# jusqu'à une ligne vide. *mot* devient <b>mot</b>, et & < > deviennent
# &amp; &lt; &gt;. Lis jusqu'à la fin de l'entrée.
# ENTRÉE:
# # Nouvelles du club
#
# Le ZM-801 sait *dessiner* maintenant.
# Venez jeudi.
#
# ## À apporter
# - laine
# - papier quadrillé
# - des biscuits pour Option
#
# Thé & biscuits <après> le club.
# FIN
# ATTENDU:
# <h1>Nouvelles du club</h1>
# <p>Le ZM-801 sait <b>dessiner</b> maintenant. Venez jeudi.</p>
# <h2>À apporter</h2>
# <ul>
#   <li>laine</li>
#   <li>papier quadrillé</li>
#   <li>des biscuits pour Option</li>
# </ul>
# <p>Thé &amp; biscuits &lt;après&gt; le club.</p>
# FIN
# La machine à journal
while True:
    try:
        ligne = input()
    except EOFError:
        break
    if ligne.startswith("# "):
        print(f"<h1>{ligne[2:]}</h1>")
    # À FAIRE : les titres ##, les listes, les paragraphes
    # rassemblés jusqu'à une ligne vide, le *gras*, et & < >.
