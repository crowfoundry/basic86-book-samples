def durchschnitt(noten):
    if len(noten) == 0:
        return None
    return sum(noten) / len(noten)
