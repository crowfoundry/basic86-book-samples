# DÉFI: Le conseiller en manteaux
# POINTS: 10
# LIVRE: 14
# BUT: Lis la température et s'il pleut (oui ou non). En dessous de 5 :
# manteau d'hiver ; en dessous de 13 : veste ; sinon T-shirt. S'il
# pleut, ajoute « et un parapluie ». Affiche la température, pluie ou
# sec, et le conseil.
# ENTRÉE:
# 12
# oui
# FIN
# ATTENDU:
# 12 degrés, pluie : veste et un parapluie.
# FIN
# Le conseiller en manteaux
temperature = int(input())
il_pleut = input() == "oui"

if temperature < 5:
    conseil = "manteau d'hiver"
else:
    conseil = "T-shirt"
# À FAIRE : une veste en dessous de 13, et un parapluie
# quand il pleut.

meteo = "pluie" if il_pleut else "sec"
print(f"{temperature} degrés, {meteo} :", conseil + ".")
