# Gratulationskort med standardvärden.
def kort(namn, avsandare="klubben", bredd=24):
    inuti = bredd - 2  # plats mellan strecken
    kant = "+" + "-" * inuti + "+"
    topp = "Grattis".center(inuti)
    mitten = (namn + "!").center(inuti)
    fran = "från " + avsandare
    botten = fran.center(inuti)
    print(kant)
    print("|" + topp + "|")
    print("|" + mitten + "|")
    print("|" + botten + "|")
    print(kant)


kort("Lina")
kort("Option", avsandare="Edgar")
kort("Pia", bredd=16)
