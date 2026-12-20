def skapa_raknare():
    antal = 0
    def nasta_tal():
        antal = antal + 1
        return antal
    return nasta_tal

automat = skapa_raknare()
print(automat())
