tisdag = {"03", "07", "11", "01"}
torsdag = {"03", "11", "07", "05", "11"}
print(len(torsdag), "månader på torsdag")
print("Båda:", sorted(tisdag & torsdag))
print("Någon:", sorted(tisdag | torsdag))
print("Bara tis:", sorted(tisdag - torsdag))
