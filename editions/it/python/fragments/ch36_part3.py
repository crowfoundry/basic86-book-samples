def media(voti):
    if len(voti) == 0:
        return None
    return sum(voti) / len(voti)
