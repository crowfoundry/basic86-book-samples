avviso = "club il giovedì alle quattro"
parole = avviso.split()
print(parole, len(parole))
print("-".join(parole))
print(avviso.replace("quattro", "cinque"))
print(avviso.count("o"), avviso.find("gio"))
print(avviso.startswith("club"))
