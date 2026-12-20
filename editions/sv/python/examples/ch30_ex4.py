def skapa_raknare():
    antal = 0
    def nasta_tal():
        nonlocal antal
        antal += 1
        return antal
    return nasta_tal

ansiktsmalning = skapa_raknare()
spel = skapa_raknare()
print(ansiktsmalning(), ansiktsmalning())
print(spel(), ansiktsmalning())
