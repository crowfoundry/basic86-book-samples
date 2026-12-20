# Vārdu detektīvs: vārdi, garākais vārds,
# vārdi, kas abos virzienos lasās vienādi,
# patskaņi.
teikums = ("Pie bibliotēkas ir aka un ala "
           + "kur Opcija sēdēs visu dienu")
vardi = teikums.split()
print("Vārdi:", len(vardi))

garakais = ""
for vards in vardi:
    if len(vards) > len(garakais):
        garakais = vards
print("Garākais:", garakais)

vienadi = []
for vards in vardi:
    # [::-1] lasa vārdu no otra gala
    if len(vards) > 1 and vards == vards[::-1]:
        vienadi.append(vards)
print("Abos virzienos:", " ".join(vienadi))

patskani = 0
for ch in teikums.lower():
    if ch in "aāeēiīouū":
        patskani = patskani + 1
print("Patskaņi:", patskani)
