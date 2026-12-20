def promedio(notas):
    return sum(notas) / len(notas)

def probar_promedio():
    assert promedio([4, 6]) == 5
    assert promedio([1, 2]) == 1.5
    assert promedio([7]) == 7
    assert promedio([]) is None
    print("promedio: todas las pruebas bien")

probar_promedio()
