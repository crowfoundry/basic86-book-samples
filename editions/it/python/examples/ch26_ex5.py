martedi = {"03", "07", "11", "01"}
giovedi = {"03", "11", "07", "05", "11"}
print(len(giovedi), "mesi il giovedì")
print("Tutti e 2:", sorted(martedi & giovedi))
print("Almeno uno:", sorted(martedi | giovedi))
print("Solo mar:", sorted(martedi - giovedi))
