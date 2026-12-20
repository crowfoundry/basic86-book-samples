# DÉFI: Les étiquettes de prix
# POINTS: 10
# LIVRE: 11
# BUT: Affiche la liste des prix de la kermesse, avec les noms à gauche et
# les prix à droite, avec deux décimales. Garde les prix en centimes et
# ne divise par 100 qu'au moment d'afficher.
# ATTENDU:
# Limonade          0.85
# Biscuit           0.30
# Écharpe tricotée 12.00
# ----------------------
# Total            13.15
# FIN
# La liste des prix de la kermesse, en centimes
limonade = 85
biscuit = 30
echarpe = 1200
total = limonade + biscuit + echarpe

print(f"{'Limonade':<16}{limonade / 100}")
# À FAIRE : mets chaque prix à droite avec deux
# décimales, ajoute les autres lignes et le total.
