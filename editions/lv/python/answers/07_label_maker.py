# Opcijas etiķete: katra vērtība un tās veids.
vards = "Opcija"
vecums = 4
svars = 7.5
labs_suns = True

print("Vārds:", vards,
      "(" + type(vards).__name__ + ")")
print("Vecums:", vecums,
      "(" + type(vecums).__name__ + ")")
print("Svars:", svars,
      "(" + type(svars).__name__ + ")")
print("Labs suns:", labs_suns,
      "(" + type(labs_suns).__name__ + ")")

# ierakstīts kā teksts: pārvērt skaitlī
vecums_teksta = "4"
print("Vecums nākamgad:",
      int(vecums_teksta) + 1)
