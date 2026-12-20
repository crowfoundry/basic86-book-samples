# Gli anni bisestili dal 1984 al 2028.
def e_bisestile(anno):
    if anno % 400 == 0:
        return True
    return anno % 4 == 0 and anno % 100 != 0


numero = 0
for anno in range(1984, 2029):
    if e_bisestile(anno):
        print(anno, end=" ")
        numero = numero + 1
print()
print(numero, "anni bisestili")
