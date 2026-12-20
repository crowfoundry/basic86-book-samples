# Les billets du musée, vérifiés en partant
# des plus jeunes : le premier chemin vrai
# est celui qui est pris.
age = int(input())

if age < 7:
    sorte = "gratuit"
    prix = 0
elif age < 16:
    sorte = "enfant"
    prix = 150
elif age < 65:
    sorte = "adulte"
    prix = 300
else:
    sorte = "senior"
    prix = 150

print(f"Âge {age} : {sorte}, {prix} c")
