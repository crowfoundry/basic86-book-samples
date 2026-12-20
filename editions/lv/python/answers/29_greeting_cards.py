# Apsveikuma kartītes ar noklusējuma vērtībām.
def kartite(vards, sutitajs="pulciņš",
            platums=24):
    iekša = platums - 2  # vieta starp |
    mala = "+" + "-" * iekša + "+"
    augsa = "Daudz laimes".center(iekša)
    vidus = (vards + "!").center(iekša)
    apaksa = "sveic " + sutitajs
    apaksa = apaksa.center(iekša)
    print(mala)
    print("|" + augsa + "|")
    print("|" + vidus + "|")
    print("|" + apaksa + "|")
    print(mala)


kartite("Līna")
kartite("Opcija", sutitajs="Edgars")
kartite("Pija", platums=16)
