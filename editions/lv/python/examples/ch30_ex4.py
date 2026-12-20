def izveidot_skaititaju():
    skaits = 0
    def nakamais():
        nonlocal skaits
        skaits += 1
        return skaits
    return nakamais

sejas_apgleznosana = izveidot_skaititaju()
spele = izveidot_skaititaju()
print(sejas_apgleznosana(),
      sejas_apgleznosana())
print(spele(), sejas_apgleznosana())
