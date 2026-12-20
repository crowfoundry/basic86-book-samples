# Le conseiller en manteaux : d'abord les
# vêtements, puis une question à part pour
# la pluie.
temperature = int(input())
il_pleut = input() == "oui"

if temperature < 5:
    conseil = "manteau d'hiver"
elif temperature < 13:
    conseil = "veste"
else:
    conseil = "T-shirt"

if il_pleut:
    conseil = conseil + " et un parapluie"

meteo = "pluie" if il_pleut else "sec"
print(f"{temperature} degrés, {meteo} :",
      conseil + ".")
