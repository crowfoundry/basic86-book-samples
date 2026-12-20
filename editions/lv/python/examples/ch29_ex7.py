def pievienot(lieta, soma=None):
    if soma is None:
        soma = []
    soma.append(lieta)
    return soma

print(pievienot("ābols"))
print(pievienot("bumbieris"))
