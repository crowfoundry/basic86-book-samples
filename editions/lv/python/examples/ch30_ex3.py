def izveidot_skaititaju():
    skaits = 0
    def nakamais():
        skaits = skaits + 1
        return skaits
    return nakamais

aparats = izveidot_skaititaju()
print(aparats())
