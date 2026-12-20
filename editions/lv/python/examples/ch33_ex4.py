class ParakKarsts(Exception):
    pass

def sildit(gradi):
    if gradi > 100:
        kapec = f"{gradi} grādi 14. kabinetā"
        raise ParakKarsts(kapec)
    print("Tējkannā", gradi, "grādi")

for gradi in [80, 120]:
    try:
        sildit(gradi)
    except ParakKarsts:
        print("Izslēdz! Saki Kompilatoram.")
        raise
