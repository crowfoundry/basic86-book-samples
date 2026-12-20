class ForVarmt(Exception):
    pass

def koka(grader):
    if grader > 100:
        varfor = f"{grader} grader i sal 14"
        raise ForVarmt(varfor)
    print("Vattenkokaren:", grader, "grader")

for grader in [80, 120]:
    try:
        koka(grader)
    except ForVarmt:
        print("Av! Säg till Kompilatorn.")
        raise
