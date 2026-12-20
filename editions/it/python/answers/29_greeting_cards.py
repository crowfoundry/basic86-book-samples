# Biglietti di auguri con i valori predefiniti.
def scheda(nome, mittente="il club",
           larghezza=24):
    dentro = larghezza - 2  # spazio fra le |
    bordo = "+" + "-" * dentro + "+"
    sopra = "Tanti auguri".center(dentro)
    mezzo = (nome + "!").center(dentro)
    firma = "Firma: " + mittente
    sotto = firma.center(dentro)
    print(bordo)
    print("|" + sopra + "|")
    print("|" + mezzo + "|")
    print("|" + sotto + "|")
    print(bordo)


scheda("Lina")
scheda("Option", mittente="Edgar")
scheda("Pia", larghezza=16)
