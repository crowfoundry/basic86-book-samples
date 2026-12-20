def promedio(notas):
    if len(notas) == 0:
        return None
    return sum(notas) / len(notas)
