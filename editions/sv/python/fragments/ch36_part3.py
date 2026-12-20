def medel(betyg):
    if len(betyg) == 0:
        return None
    return sum(betyg) / len(betyg)
