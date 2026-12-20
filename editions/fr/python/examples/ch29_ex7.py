def ajouter(article, sac=None):
    if sac is None:
        sac = []
    sac.append(article)
    return sac

print(ajouter("pomme"))
print(ajouter("poire"))
