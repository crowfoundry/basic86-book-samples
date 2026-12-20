martes = {"03", "07", "11", "01"}
jueves = {"03", "11", "07", "05", "11"}
print(len(jueves), "meses el jueves")
print("En los dos:", sorted(martes & jueves))
print("En alguno:", sorted(martes | jueves))
print("Solo martes:", sorted(martes - jueves))
