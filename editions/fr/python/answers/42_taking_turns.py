# Trois travaux se partagent un ZM-801,
# chacun son tour.
def tricoter(rangs):
    for rang in range(1, rangs + 1):
        yield f"Pia tricote le rang {rang}"


def dessiner(pixels):
    for pixel in range(1, pixels + 1):
        yield f"Edgar dessine le pixel {pixel}"


def encore(fois):
    for n in range(1, fois + 1):
        yield f"Lina dit encore {n}"


file = [tricoter(3), dessiner(2), encore(4)]
tours = 0
while len(file) > 0:
    travail = file.pop(0)  # à qui le tour ?
    try:
        print(next(travail))
        tours += 1
    except StopIteration:
        continue  # fini : il s'en va
    file.append(travail)  # au bout de la file
print(f"Tout est fini après {tours} tours")
