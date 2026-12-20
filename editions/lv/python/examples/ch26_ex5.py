otrdiena = {"03", "07", "11", "01"}
ceturtdiena = {"03", "11", "07", "05", "11"}
print(len(ceturtdiena), "mēneši ceturtdienā")
print("Abās:", sorted(otrdiena & ceturtdiena))
print("Kaut vienā:",
      sorted(otrdiena | ceturtdiena))
print("Tikai otrdienā:",
      sorted(otrdiena - ceturtdiena))
