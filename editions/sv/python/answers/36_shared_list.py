# Två listor, inte två lappar på en lista.
pias_lista = ["garn", "stickor"]
# .copy() gör en ny lista: Edgars egen
edgars_lista = pias_lista.copy()
edgars_lista.append("rutpapper")

print("Pia:", ", ".join(pias_lista))
print("Edgar:", ", ".join(edgars_lista))
samma = edgars_lista is pias_lista
print("Samma lista?", samma)
