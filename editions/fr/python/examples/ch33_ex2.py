def age_de_chien(texte):
    try:
        age = int(texte)
    except ValueError as e:
        print("Pas un nombre :", e)
    else:
        print(age * 7, "ans de chien")
    finally:
        print("(demandé :", repr(texte) + ")")

age_de_chien("4")
age_de_chien("quatre")
