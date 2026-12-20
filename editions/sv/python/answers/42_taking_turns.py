# Tre jobb delar på en ZM-801 och turas om.
def sticka(varv):
    for v in range(1, varv + 1):
        yield f"Pia stickar varv {v}"


def rita(pixlar):
    for p in range(1, pixlar + 1):
        yield f"Edgar ritar pixel {p}"


def igen(ganger):
    for n in range(1, ganger + 1):
        yield f"Lina säger igen {n}"


ko = [sticka(3), rita(2), igen(4)]
turer = 0
while len(ko) > 0:
    jobb = ko.pop(0)  # vems tur är det?
    try:
        print(next(jobb))
        turer += 1
    except StopIteration:
        continue  # klart: det lämnar kön
    ko.append(jobb)  # sist i kön
print(f"Allt klart efter {turer} turer")
