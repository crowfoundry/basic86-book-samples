anslag = "klubb på torsdag klockan fyra"
orden = anslag.split()
print(orden, len(orden))
print("-".join(orden))
print(anslag.replace("fyra", "fem"))
print(anslag.count("o"), anslag.find("tor"))
print(anslag.startswith("klubb"))
