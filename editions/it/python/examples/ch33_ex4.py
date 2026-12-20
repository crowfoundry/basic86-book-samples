class TroppoCaldo(Exception):
    pass

def scalda(gradi):
    if gradi > 100:
        perche = f"{gradi} gradi nell'aula 14"
        raise TroppoCaldo(perche)
    print("Bollitore a", gradi, "gradi")

for gradi in [80, 120]:
    try:
        scalda(gradi)
    except TroppoCaldo:
        print("Spento! Chiama il Compilatore.")
        raise
