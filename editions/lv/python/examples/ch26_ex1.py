punkts = (80, 50)
x, y = punkts
print("x ir", x, "un y ir", y)
print(divmod(17, 5))

def aukstakais_siltakais(temperaturas):
    return min(temperaturas), max(temperaturas)

zems, augsts = aukstakais_siltakais([5, 3, 8])
print(zems, augsts)
