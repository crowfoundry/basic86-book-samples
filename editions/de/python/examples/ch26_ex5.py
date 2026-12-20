dienstag = {"03", "07", "11", "01"}
donnerstag = {"03", "11", "07", "05", "11"}
print(len(donnerstag), "Monate am Donnerstag")
print("Beide:", sorted(dienstag & donnerstag))
print("Alle:", sorted(dienstag | donnerstag))
print("Nur Di:", sorted(dienstag - donnerstag))
